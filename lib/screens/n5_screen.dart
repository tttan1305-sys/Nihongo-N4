import 'dart:math';

import 'package:flutter/material.dart';

import '../data/n5_repository.dart';
import '../data/progress_store.dart';
import '../models/lesson.dart';
import '../models/n5.dart';
import '../services/speaker.dart';
import '../theme.dart';
import '../widgets/content_scale.dart';
import '../widgets/example_analysis.dart';
import '../widgets/listen_button.dart';
import '../widgets/ruby_text.dart';
import 'n5_check_screen.dart';
import 'n5_test_screen.dart';
import 'quiz_screen.dart';

/// Tổng hợp N5 (Minna bài 1–25): kiến thức cần nhớ, các thể, ngữ pháp,
/// từ vựng, kiểm tra các thể và ngữ pháp, đề test. Mở tự do, không khóa theo thứ tự như lộ trình N4.
class N5Screen extends StatelessWidget {
  final N5Repository repository;
  final ProgressStore progress;
  final Speaker speaker;

  /// Phần mở sẵn khi vào màn hình (bỏ qua nếu trình độ này không có phần đó).
  final N5Section initialSection;

  const N5Screen({
    super.key,
    required this.repository,
    required this.progress,
    required this.speaker,
    this.initialSection = N5Section.notes,
  });

  /// Các phần có dữ liệu ở trình độ này, theo thứ tự tab.
  static List<N5Section> sectionsOf(N5Data data) => [
    if (data.notes.isNotEmpty) N5Section.notes,
    if (data.forms != null) N5Section.forms,
    if (data.verbGroups.isNotEmpty) N5Section.verbGroups,
    if (data.grammar.isNotEmpty) N5Section.grammar,
    if (data.topics.isNotEmpty) N5Section.vocab,
    if (data.tests.isNotEmpty) N5Section.tests,
    if (data.checks.isNotEmpty) N5Section.checks,
  ];

  Widget _body(N5Section section, N5Data data) => switch (section) {
    N5Section.notes => _NotesTab(sections: data.notes, speaker: speaker),
    N5Section.forms => _FormsTab(data: data.forms!, speaker: speaker),
    N5Section.verbGroups => _VerbGroupsTab(
      groups: data.verbGroups,
      speaker: speaker,
    ),
    N5Section.grammar => _GrammarTab(lessons: data.grammar, speaker: speaker),
    N5Section.vocab => _VocabTab(topics: data.topics, speaker: speaker),
    N5Section.tests => _TestsTab(
      tests: data.tests,
      progress: progress,
      level: repository.levelName,
    ),
    N5Section.checks => _ChecksTab(
      sets: data.checks,
      progress: progress,
      speaker: speaker,
    ),
  };

  @override
  Widget build(BuildContext context) {
    final title = Text('Tổng hợp ${repository.levelName}');
    return FutureBuilder<N5Data>(
      future: repository.load(),
      builder: (context, snapshot) {
        final data = snapshot.data;
        if (data == null) {
          return Scaffold(
            appBar: AppBar(title: title),
            body: Center(
              child: snapshot.hasError
                  ? Text('Lỗi đọc dữ liệu: ${snapshot.error}')
                  : const CircularProgressIndicator(),
            ),
          );
        }
        final sections = sectionsOf(data);
        return DefaultTabController(
          length: sections.length,
          initialIndex: max(0, sections.indexOf(initialSection)),
          child: Scaffold(
            appBar: AppBar(
              title: title,
              bottom: TabBar(
                isScrollable: true,
                tabAlignment: TabAlignment.start,
                tabs: [
                  for (final s in sections)
                    Tab(key: ValueKey('n5-tab-${s.key}'), text: s.label),
                ],
              ),
            ),
            body: ContentScale(
              child: TabBarView(
                children: [for (final s in sections) _body(s, data)],
              ),
            ),
          ),
        );
      },
    );
  }
}

/// Các phần của màn hình tổng hợp một trình độ.
enum N5Section {
  notes('notes', 'Cần nhớ'),
  forms('forms', 'Các thể'),
  verbGroups('verb-groups', 'Nhóm động từ'),
  grammar('grammar', 'Ngữ pháp'),
  vocab('vocab', 'Từ vựng'),
  tests('tests', 'Đề test'),
  checks('checks', 'Kiểm tra thể & NP');

  final String key;
  final String label;
  const N5Section(this.key, this.label);
}

void _openQuiz(BuildContext context, String title, List<Question> questions) {
  Navigator.of(context).push(
    MaterialPageRoute<double>(
      builder: (_) => QuizScreen(
        title: title,
        questions: questions,
        passMark: ProgressStore.passMark,
        passMessage: 'Giỏi lắm! Bạn đã nắm được phần này.',
      ),
    ),
  );
}

/// Câu ví dụ: tiếng Nhật có furigana, nghĩa, nút nghe.
class _Example extends StatelessWidget {
  final Sentence sentence;
  final Speaker speaker;

  const _Example(this.sentence, this.speaker);

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  RubyText(sentence.ja, style: const TextStyle(fontSize: 17)),
                  Text(
                    sentence.vi,
                    style: Theme.of(context).textTheme.bodySmall,
                  ),
                ],
              ),
            ),
            ListenButton(
              speaker: speaker,
              lesson: n5AudioLesson,
              audioId: sentence.id,
              text: plainText(sentence.ja),
            ),
          ],
        ),
        if (sentence.analysis != null)
          ExampleAnalysis(
            analysis: sentence.analysis!,
            id: sentence.id,
            vi: sentence.vi,
          ),
      ],
    );
  }
}

class _FormsTab extends StatelessWidget {
  final FormsData data;
  final Speaker speaker;

  const _FormsTab({required this.data, required this.speaker});

  @override
  Widget build(BuildContext context) {
    final text = Theme.of(context).textTheme;
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        FilledButton.icon(
          key: const ValueKey('n5-conjugation-quiz'),
          icon: const Icon(Icons.quiz),
          label: const Text('Luyện chia thể (10 câu)'),
          onPressed: () =>
              _openQuiz(context, 'Luyện chia thể', conjugationQuiz(data)),
        ),
        const SizedBox(height: 16),
        Text('3 nhóm động từ', style: text.titleMedium),
        for (final g in data.groups)
          ListTile(
            contentPadding: EdgeInsets.zero,
            title: Text(g.name),
            subtitle: RubyText(g.descVi),
          ),
        const Divider(),
        for (final f in data.forms)
          ExpansionTile(
            key: ValueKey('n5-form-${f.id}'),
            tilePadding: EdgeInsets.zero,
            title: RubyText('${f.name}　${f.nameJa}'),
            subtitle: Text(f.lesson),
            childrenPadding: const EdgeInsets.only(bottom: 12),
            expandedCrossAxisAlignment: CrossAxisAlignment.start,
            children: [
              RubyText(f.usesVi),
              const SizedBox(height: 8),
              for (final r in f.rules)
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 4),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      RubyText('${r.group}: ${r.ruleVi}'),
                      RubyText(
                        r.example,
                        style: TextStyle(
                          color: Theme.of(context).colorScheme.primary,
                        ),
                      ),
                    ],
                  ),
                ),
              const SizedBox(height: 8),
              _VerbTable(data: data, columns: ['dict', ...f.table]),
              const SizedBox(height: 8),
              for (final e in f.examples) _Example(e, speaker),
            ],
          ),
        ExpansionTile(
          key: const ValueKey('n5-form-plain'),
          tilePadding: EdgeInsets.zero,
          title: RubyText('${data.plain.name}　${data.plain.nameJa}'),
          subtitle: Text(data.plain.lesson),
          expandedCrossAxisAlignment: CrossAxisAlignment.start,
          children: [
            RubyText(data.plain.usesVi),
            const SizedBox(height: 8),
            SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              child: DataTable(
                columnSpacing: 16,
                dataRowMaxHeight: 64,
                columns: [
                  const DataColumn(label: Text('')),
                  for (final c in data.plain.columns)
                    DataColumn(label: Text(c)),
                ],
                rows: [
                  for (final r in data.plain.rows)
                    DataRow(
                      cells: [
                        DataCell(Text(r.label)),
                        for (final c in r.cells) DataCell(RubyText(c)),
                      ],
                    ),
                ],
              ),
            ),
            const SizedBox(height: 8),
            for (final e in data.plain.examples) _Example(e, speaker),
          ],
        ),
        ExpansionTile(
          key: const ValueKey('n5-verb-table'),
          tilePadding: EdgeInsets.zero,
          title: const Text('Bảng chia đầy đủ 17 động từ mẫu'),
          children: [
            _VerbTable(data: data, columns: data.formLabels.keys.toList()),
          ],
        ),
      ],
    );
  }
}

/// Bảng chia động từ mẫu theo các cột [columns], cuộn ngang được.
class _VerbTable extends StatelessWidget {
  final FormsData data;
  final List<String> columns;

  const _VerbTable({required this.data, required this.columns});

  @override
  Widget build(BuildContext context) {
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      child: DataTable(
        columnSpacing: 16,
        dataRowMaxHeight: 64,
        columns: [
          const DataColumn(label: Text('Nhóm')),
          for (final c in columns)
            DataColumn(label: Text(data.formLabels[c] ?? c)),
          const DataColumn(label: Text('Nghĩa')),
        ],
        rows: [
          for (final v in data.verbs)
            DataRow(
              cells: [
                DataCell(Text('${v.group}')),
                for (final c in columns) DataCell(RubyText(v.forms[c] ?? '')),
                DataCell(Text(v.meaningVi)),
              ],
            ),
        ],
      ),
    );
  }
}

/// Bảng động từ nhóm I, II, III, mỗi nhóm chia theo đuôi thể từ điển.
class _VerbGroupsTab extends StatelessWidget {
  final List<VerbGroupTable> groups;
  final Speaker speaker;

  const _VerbGroupsTab({required this.groups, required this.speaker});

  @override
  Widget build(BuildContext context) {
    final text = Theme.of(context).textTheme;
    final total = groups.fold(0, (n, g) => n + g.verbCount);
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text(
          '$total động từ N5 chia theo 3 nhóm, kèm âm Hán Việt, nghĩa, thể '
          'ます và thể て. Nhóm I xếp theo đuôi để dễ nhớ cách chia thể て.',
        ),
        const SizedBox(height: 12),
        FilledButton.icon(
          key: const ValueKey('n5-verb-group-quiz'),
          icon: const Icon(Icons.quiz),
          label: const Text('Luyện đoán nhóm (10 câu)'),
          onPressed: () =>
              _openQuiz(context, 'Đoán nhóm động từ', verbGroupQuiz(groups)),
        ),
        const SizedBox(height: 8),
        for (final g in groups)
          ExpansionTile(
            key: ValueKey('n5-verb-group-${g.group}'),
            initiallyExpanded: g.group == 1,
            tilePadding: EdgeInsets.zero,
            title: Text(
              '${g.name}　${g.nameJa}',
              style: text.titleMedium?.copyWith(fontWeight: FontWeight.bold),
            ),
            subtitle: Text('${g.verbCount} động từ'),
            childrenPadding: const EdgeInsets.only(bottom: 16),
            expandedCrossAxisAlignment: CrossAxisAlignment.start,
            children: [
              RubyText(g.descVi),
              const SizedBox(height: 8),
              Container(
                padding: const EdgeInsets.all(12),
                decoration: BoxDecoration(
                  color: AppColors.orange.withValues(alpha: 0.12),
                  borderRadius: BorderRadius.circular(12),
                ),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Icon(Icons.lightbulb, color: AppColors.orange),
                    const SizedBox(width: 8),
                    Expanded(child: RubyText(g.tipVi)),
                  ],
                ),
              ),
              for (final r in g.rows) ...[
                const SizedBox(height: 16),
                Text(
                  'Đuôi ${r.ending}',
                  style: text.titleSmall?.copyWith(
                    color: Theme.of(context).colorScheme.primary,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                RubyText('Thể て: ${r.teRuleVi}', style: text.bodySmall),
                _GroupedVerbTable(verbs: r.verbs, speaker: speaker),
              ],
            ],
          ),
      ],
    );
  }
}

class _GroupedVerbTable extends StatelessWidget {
  final List<GroupedVerb> verbs;
  final Speaker speaker;

  const _GroupedVerbTable({required this.verbs, required this.speaker});

  @override
  Widget build(BuildContext context) {
    final small = Theme.of(context).textTheme.bodySmall;
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      child: DataTable(
        columnSpacing: 16,
        horizontalMargin: 4,
        dataRowMaxHeight: double.infinity,
        columns: const [
          DataColumn(label: Text('Động từ · nghĩa')),
          DataColumn(label: Text('Thể ます')),
          DataColumn(label: Text('Thể て')),
        ],
        rows: [
          for (final v in verbs)
            DataRow(
              cells: [
                DataCell(
                  ConstrainedBox(
                    constraints: const BoxConstraints(maxWidth: 170),
                    child: Padding(
                      padding: const EdgeInsets.symmetric(vertical: 6),
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              RubyText(v.dictionary),
                              ListenButton(
                                speaker: speaker,
                                lesson: n5AudioLesson,
                                audioId: 'vg-${plainText(v.dictionary)}',
                                text: plainText(v.dictionary),
                              ),
                            ],
                          ),
                          Text(
                            [
                              if (v.hanViet.isNotEmpty) v.hanViet,
                              v.meaningVi,
                            ].join(' · '),
                            style: small,
                          ),
                          if (v.noteVi.isNotEmpty)
                            RubyText(
                              v.noteVi,
                              style: small?.copyWith(color: AppColors.orange),
                            ),
                        ],
                      ),
                    ),
                  ),
                ),
                DataCell(RubyText(v.masu)),
                DataCell(RubyText(v.te)),
              ],
            ),
        ],
      ),
    );
  }
}

class _GrammarTab extends StatelessWidget {
  final List<N5GrammarLesson> lessons;
  final Speaker speaker;

  const _GrammarTab({required this.lessons, required this.speaker});

  @override
  Widget build(BuildContext context) {
    final text = Theme.of(context).textTheme;
    return ListView(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      children: [
        for (final l in lessons)
          ExpansionTile(
            key: ValueKey('n5-grammar-${l.lesson}'),
            tilePadding: EdgeInsets.zero,
            leading: CircleAvatar(child: Text('${l.lesson}')),
            title: Text(l.titleVi),
            subtitle: Text('${l.points.length} mẫu câu'),
            expandedCrossAxisAlignment: CrossAxisAlignment.start,
            childrenPadding: const EdgeInsets.only(bottom: 12),
            children: [
              for (final p in l.points)
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 8),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      RubyText(
                        p.pattern,
                        style: text.titleMedium?.copyWith(
                          color: Theme.of(context).colorScheme.primary,
                        ),
                      ),
                      Text(p.meaningVi, style: text.titleSmall),
                      RubyText(p.explanationVi),
                      const SizedBox(height: 4),
                      for (final e in p.examples) _Example(e, speaker),
                    ],
                  ),
                ),
              OutlinedButton.icon(
                key: ValueKey('n5-grammar-quiz-${l.lesson}'),
                icon: const Icon(Icons.quiz),
                label: Text('Luyện ngữ pháp bài ${l.lesson}'),
                onPressed: () => _openQuiz(
                  context,
                  'Ngữ pháp bài ${l.lesson}',
                  grammarQuiz(l, lessons),
                ),
              ),
            ],
          ),
      ],
    );
  }
}

class _VocabTab extends StatelessWidget {
  final List<N5Topic> topics;
  final Speaker speaker;

  const _VocabTab({required this.topics, required this.speaker});

  @override
  Widget build(BuildContext context) {
    return ListView.separated(
      itemCount: topics.length,
      separatorBuilder: (_, _) => const Divider(height: 1),
      itemBuilder: (context, i) {
        final t = topics[i];
        return ListTile(
          key: ValueKey('n5-topic-${t.id}'),
          title: Text(t.titleVi),
          subtitle: Text('${t.words.length} từ'),
          trailing: const Icon(Icons.chevron_right),
          onTap: () => Navigator.of(context).push(
            MaterialPageRoute(
              builder: (_) =>
                  _TopicScreen(topic: t, topics: topics, speaker: speaker),
            ),
          ),
        );
      },
    );
  }
}

class _TopicScreen extends StatelessWidget {
  final N5Topic topic;
  final List<N5Topic> topics;
  final Speaker speaker;

  const _TopicScreen({
    required this.topic,
    required this.topics,
    required this.speaker,
  });

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(topic.titleVi)),
      floatingActionButton: FloatingActionButton.extended(
        key: const ValueKey('n5-vocab-quiz'),
        icon: const Icon(Icons.quiz),
        label: const Text('Luyện từ'),
        onPressed: () => _openQuiz(
          context,
          'Từ vựng: ${topic.titleVi}',
          vocabQuiz(topic, topics),
        ),
      ),
      body: ContentScale(
        child: ListView(
          padding: const EdgeInsets.fromLTRB(12, 8, 12, 96),
          children: [
            const _VocabRow(
              cells: ['Từ', 'Hán Việt', 'Cách đọc', 'Nghĩa'],
              header: true,
            ),
            for (final w in topic.words)
              _VocabRow(
                key: ValueKey('n5-word-${w.id}'),
                cells: [w.word, w.hanViet, w.kana, w.meaningVi],
                trailing: ListenButton(
                  speaker: speaker,
                  lesson: n5AudioLesson,
                  audioId: w.id,
                  text: w.kana,
                ),
                example: _Example(w.example, speaker),
              ),
          ],
        ),
      ),
    );
  }
}

/// Một dòng bảng từ vựng theo kiểu sổ tay từ vựng N5:
/// Từ | Hán Việt | Cách đọc | Nghĩa. Bấm vào dòng để xem câu ví dụ.
class _VocabRow extends StatefulWidget {
  final List<String> cells;
  final bool header;
  final Widget? trailing;
  final Widget? example;

  const _VocabRow({
    super.key,
    required this.cells,
    this.header = false,
    this.trailing,
    this.example,
  });

  @override
  State<_VocabRow> createState() => _VocabRowState();
}

class _VocabRowState extends State<_VocabRow> {
  bool _open = false;

  static const _flex = [5, 5, 5, 6];

  @override
  Widget build(BuildContext context) {
    final header = widget.header;
    final style = TextStyle(
      fontSize: header ? 13 : 15,
      fontWeight: header ? FontWeight.w700 : FontWeight.w400,
      color: header ? AppColors.onPrimary : AppColors.text,
    );
    final row = Row(
      children: [
        for (var i = 0; i < 4; i++)
          Expanded(
            flex: _flex[i],
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 4),
              child: i == 0 && !header
                  ? RubyText(
                      widget.cells[i],
                      showRuby: false,
                      style: style.copyWith(
                        fontSize: 18,
                        fontWeight: FontWeight.w600,
                      ),
                    )
                  : Text(widget.cells[i], style: style),
            ),
          ),
        SizedBox(width: 44, child: widget.trailing),
      ],
    );
    return Container(
      decoration: BoxDecoration(
        color: header
            ? AppColors.primaryDark
            : _open
            ? AppColors.surfaceHigh
            : AppColors.surface,
        border: Border(bottom: BorderSide(color: AppColors.border)),
        borderRadius: header
            ? const BorderRadius.vertical(top: Radius.circular(12))
            : null,
      ),
      padding: EdgeInsets.symmetric(vertical: header ? 10 : 6),
      child: header || widget.example == null
          ? row
          : InkWell(
              onTap: () => setState(() => _open = !_open),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  row,
                  if (_open)
                    Padding(
                      padding: const EdgeInsets.fromLTRB(4, 6, 0, 2),
                      child: widget.example,
                    ),
                ],
              ),
            ),
    );
  }
}

class _NotesTab extends StatelessWidget {
  final List<NoteSection> sections;
  final Speaker speaker;

  const _NotesTab({required this.sections, required this.speaker});

  @override
  Widget build(BuildContext context) {
    final text = Theme.of(context).textTheme;
    return ListView(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      children: [
        for (final s in sections)
          ExpansionTile(
            key: ValueKey('n5-note-${s.id}'),
            tilePadding: EdgeInsets.zero,
            title: Text(s.titleVi, style: text.titleMedium),
            subtitle: RubyText(s.introVi),
            expandedCrossAxisAlignment: CrossAxisAlignment.start,
            childrenPadding: const EdgeInsets.only(bottom: 12),
            children: [
              for (final item in s.items)
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 8),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      RubyText(
                        item.head,
                        style: text.titleMedium?.copyWith(
                          color: Theme.of(context).colorScheme.primary,
                        ),
                      ),
                      RubyText(item.bodyVi),
                      const SizedBox(height: 4),
                      _Example(item.example, speaker),
                    ],
                  ),
                ),
            ],
          ),
      ],
    );
  }
}

class _TestsTab extends StatelessWidget {
  final List<N5Test> tests;
  final ProgressStore progress;
  final String level;

  const _TestsTab({
    required this.tests,
    required this.progress,
    required this.level,
  });

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: progress,
      builder: (context, _) => ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(
            'Mỗi đề ${tests.first.questions.length} câu theo dạng đề JLPT '
            '$level: chữ Hán, từ vựng, ngữ pháp, đọc hiểu. Làm hết rồi nộp bài '
            'để xem đáp án và giải thích từng câu.',
          ),
          const SizedBox(height: 8),
          for (final t in tests)
            Card(
              child: ListTile(
                key: ValueKey('n5-test-${t.id}'),
                leading: const Icon(Icons.assignment, size: 32),
                title: Text(t.titleVi),
                subtitle: Text(switch (progress.n5TestScore(t.id)) {
                  null => '${t.questions.length} câu · chưa làm',
                  final best =>
                    '${t.questions.length} câu · điểm cao nhất '
                        '${(best * t.questions.length).round()}/${t.questions.length}',
                }),
                trailing: const Icon(Icons.chevron_right),
                onTap: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => N5TestScreen(test: t, progress: progress),
                  ),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

class _ChecksTab extends StatelessWidget {
  final List<N5CheckSet> sets;
  final ProgressStore progress;
  final Speaker speaker;

  const _ChecksTab({
    required this.sets,
    required this.progress,
    required this.speaker,
  });

  @override
  Widget build(BuildContext context) {
    final total = sets.fold(0, (n, s) => n + s.questions.length);
    return ListenableBuilder(
      listenable: progress,
      builder: (context, _) => ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(
            '$total câu: mỗi thể động từ N5 và N4 có một bài riêng, thêm bài '
            'tổng hợp các thể và các bài ngữ pháp bài 1–25. Chọn xong mỗi câu '
            'là xem ngay câu đúng, phân tích, vì sao các đáp án khác sai, mẹo '
            'nhớ và dịch nghĩa.',
          ),
          for (final (i, s) in sets.indexed) ...[
            if (i == 0 || sets[i - 1].groupVi != s.groupVi)
              Padding(
                key: ValueKey('n5-check-group-${s.groupVi}'),
                padding: const EdgeInsets.fromLTRB(4, 16, 4, 6),
                child: Text(
                  s.groupVi,
                  style: Theme.of(context).textTheme.titleMedium
                      ?.copyWith(fontWeight: FontWeight.bold),
                ),
              ),
            Card(
              child: ListTile(
                key: ValueKey('n5-check-${s.id}'),
                leading: Icon(
                  s.id.startsWith('form-') || s.id == 'check-forms'
                      ? Icons.transform
                      : Icons.fact_check,
                  size: 32,
                ),
                title: Text(s.titleVi),
                subtitle: Text(
                  '${s.subtitleVi}\n'
                  '${switch (progress.n5TestScore(s.id)) {
                    null => '${s.questions.length} câu · chưa làm',
                    final best => '${s.questions.length} câu · điểm cao nhất '
                        '${(best * s.questions.length).round()}/${s.questions.length}',
                  }}',
                ),
                isThreeLine: true,
                trailing: const Icon(Icons.chevron_right),
                onTap: () => Navigator.of(context).push(
                  MaterialPageRoute(
                    builder: (_) => N5CheckScreen(
                      set: s,
                      progress: progress,
                      speaker: speaker,
                    ),
                  ),
                ),
              ),
            ),
          ],
        ],
      ),
    );
  }
}
