import 'dart:convert';
import 'dart:math';

import 'package:flutter/services.dart';

import '../models/lesson.dart';
import '../models/n5.dart';

/// Số bài dùng cho giọng đọc phần N5 (file `assets/audio/5_<id>.mp3` nếu có).
const n5AudioLesson = 5;

/// Đọc phần tổng hợp của một trình độ trong `assets/<level>/` (n5, n3, n2).
/// Trình độ nào thiếu file (như forms.json, checks.json) thì phần đó để trống.
class N5Repository {
  final AssetBundle bundle;

  /// Thư mục dữ liệu: 'n5', 'n3', 'n2'.
  final String level;
  N5Data? _cache;

  N5Repository({AssetBundle? bundle, this.level = 'n5'})
    : bundle = bundle ?? rootBundle;

  /// Tên hiển thị: N5, N3…
  String get levelName => level.toUpperCase();

  /// Dữ liệu đã tải xong (null nếu chưa gọi [load]).
  N5Data? get cached => _cache;

  Future<Map<String, dynamic>> _json(String name) async {
    final String raw;
    try {
      raw = await bundle.loadString('assets/$level/$name.json');
    } catch (_) {
      // Trình độ này không có phần [name].
      return const {};
    }
    return jsonDecode(raw) as Map<String, dynamic>;
  }

  Future<N5Data> load() async {
    final cached = _cache;
    if (cached != null) return cached;
    final formsJson = await _json('forms');
    final forms = formsJson.isEmpty ? null : FormsData.fromJson(formsJson);
    final grammar = await _json('grammar');
    final vocab = await _json('vocab');
    final notes = await _json('notes');
    final tests = await _json('tests');
    final kanji = await _json('kanji');
    final checks = await _json('checks');
    final verbGroups = await _json('verb_groups');
    return _cache = N5Data(
      forms: forms,
      grammar: [
        for (final l in grammar['lessons'] as List? ?? const [])
          N5GrammarLesson.fromJson(l as Map<String, dynamic>),
      ],
      topics: [
        for (final t in vocab['topics'] as List? ?? const [])
          N5Topic.fromJson(t as Map<String, dynamic>),
      ],
      notes: [
        for (final n in notes['sections'] as List? ?? const [])
          NoteSection.fromJson(n as Map<String, dynamic>),
      ],
      tests: [
        for (final t in tests['tests'] as List? ?? const [])
          N5Test.fromJson(t as Map<String, dynamic>),
      ],
      kanji: [
        for (final k in kanji['kanji'] as List? ?? const [])
          N5Kanji.fromJson(k as Map<String, dynamic>),
      ],
      checks: [
        for (final c in checks['sets'] as List? ?? const [])
          N5CheckSet.fromJson(c as Map<String, dynamic>),
      ],
      verbGroups: [
        for (final g in verbGroups['groups'] as List? ?? const [])
          VerbGroupTable.fromJson(g as Map<String, dynamic>),
      ],
    );
  }
}

/// Tạo câu hỏi trắc nghiệm: đáp án đúng và tối đa 3 đáp án sai, xáo trộn.
Question _question(
  String prompt,
  String answer,
  Iterable<String> pool,
  Random rnd, {
  String? explanationVi,
  String? translationJa,
  String? translationVi,
}) {
  final wrong = pool.where((o) => o != answer).toSet().toList()..shuffle(rnd);
  final options = [answer, ...wrong.take(3)]..shuffle(rnd);
  return Question(
    prompt: prompt,
    options: options,
    answer: options.indexOf(answer),
    explanationVi: explanationVi,
    translationJa: translationJa,
    translationVi: translationVi,
  );
}

/// Luyện chia thể: hỏi thể X của một động từ, đáp án sai là các thể khác.
List<Question> conjugationQuiz(FormsData data, {int count = 10, Random? rnd}) {
  rnd ??= Random();
  final keys = data.formLabels.keys.where((k) => k != 'dict').toList();
  final verbs = [...data.verbs]..shuffle(rnd);
  return [
    for (final v in verbs.take(count))
      () {
        final key = keys[rnd!.nextInt(keys.length)];
        final meaning = v.meaningVi;
        return _question(
          'Thể「${data.formLabels[key]}」của ${v.dictionary} ($meaning) là?',
          v.forms[key]!,
          v.forms.entries.where((e) => e.key != 'dict').map((e) => e.value),
          rnd,
          explanationVi: 'Nhóm ${v.group}',
          translationJa: v.forms[key],
          translationVi: '${v.dictionary}: $meaning (${data.formLabels[key]})',
        );
      }(),
  ];
}

/// Luyện phân nhóm: hỏi động từ thuộc nhóm I, II hay III.
List<Question> verbGroupQuiz(
  List<VerbGroupTable> groups, {
  int count = 10,
  Random? rnd,
}) {
  rnd ??= Random();
  final names = [for (final g in groups) g.name];
  final verbs = [
    for (final g in groups)
      for (final r in g.rows)
        for (final v in r.verbs) (g, v),
  ]..shuffle(rnd);
  return [
    for (final (g, v) in verbs.take(count))
      _question(
        '${v.dictionary} (${v.meaningVi}) thuộc nhóm nào?',
        g.name,
        names,
        rnd,
        explanationVi: [
          '${g.name}: thể ます là ${v.masu}, thể て là ${v.te}.',
          if (v.noteVi.isNotEmpty) v.noteVi,
        ].join(' '),
        translationJa: v.dictionary,
        translationVi: v.meaningVi,
      ),
  ];
}

/// Luyện ngữ pháp một bài: hỏi nghĩa của từng mẫu câu.
List<Question> grammarQuiz(
  N5GrammarLesson lesson,
  List<N5GrammarLesson> all, {
  Random? rnd,
}) {
  rnd ??= Random();
  final pool = [
    for (final l in all)
      for (final p in l.points) p.meaningVi,
  ];
  return [
    for (final p in lesson.points)
      _question(
        '「${p.pattern}」nghĩa là gì?',
        p.meaningVi,
        pool,
        rnd,
        explanationVi: p.explanationVi,
        translationJa: p.examples.firstOrNull?.ja,
        translationVi: p.examples.firstOrNull?.vi,
      ),
  ]..shuffle(rnd);
}

/// Luyện từ vựng một chủ đề: hỏi nghĩa của từng từ.
List<Question> vocabQuiz(N5Topic topic, List<N5Topic> all, {Random? rnd}) {
  rnd ??= Random();
  // Đáp án sai lấy trong cùng chủ đề trước cho khó hơn, thiếu thì lấy chỗ khác.
  final pool = [
    for (final w in topic.words) w.meaningVi,
    for (final t in all)
      for (final w in t.words) w.meaningVi,
  ];
  return [
    for (final w in topic.words)
      _question(
        '「${w.word}」nghĩa là gì?',
        w.meaningVi,
        pool.take(topic.words.length + 20),
        rnd,
        translationJa: w.example.ja,
        translationVi: w.example.vi,
      ),
  ]..shuffle(rnd);
}
