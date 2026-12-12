import 'package:flutter_test/flutter_test.dart';
import 'package:nihongo_n4/data/n5_repository.dart';
import 'package:nihongo_n4/screens/n5_screen.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  for (final level in ['n3', 'n2']) {
    test('đọc đủ nội dung $level', () async {
      final data = await N5Repository(level: level).load();
      expect(data.forms, isNull);
      expect(data.grammar.length, greaterThanOrEqualTo(11));
      expect(data.grammarCount, greaterThanOrEqualTo(75));
      expect(data.wordCount, 300);
      expect(data.tests, hasLength(2));
      for (final t in data.tests) {
        expect(t.questions, hasLength(20));
        for (final q in t.questions) {
          expect(q.options.toSet(), hasLength(4), reason: q.id);
          expect(q.answer, inInclusiveRange(0, 3), reason: q.id);
        }
      }
      for (final l in data.grammar) {
        for (final p in l.points) {
          expect(p.examples, isNotEmpty, reason: p.id);
        }
      }
      expect(N5Screen.sectionsOf(data), [
        N5Section.grammar,
        N5Section.vocab,
        N5Section.tests,
      ]);
    });
  }
}
