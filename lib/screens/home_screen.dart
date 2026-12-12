import 'package:flutter/material.dart';

import '../data/flashcard_store.dart';
import '../data/lesson_repository.dart';
import '../data/n5_repository.dart';
import '../data/progress_store.dart';
import '../data/word_bank.dart';
import '../models/n5.dart';
import '../services/auth_service.dart';
import '../services/recognizer.dart';
import '../services/speaker.dart';
import '../services/sync_service.dart';
import '../theme.dart';
import '../widgets/goal_card.dart';
import '../widgets/hero_banner.dart';
import '../widgets/skin_widgets.dart';
import '../widgets/ui.dart';
import '../widgets/wide_layout.dart';
import 'flashcard_screen.dart';
import 'grammar_list_screen.dart';
import 'kanji_screen.dart';
import 'lesson_screen.dart';
import 'more_screen.dart';
import 'n5_screen.dart';
import 'practice_screen.dart';
import 'profile_screen.dart';
import 'vocab_list_screen.dart';
import 'word_study_screen.dart';

export 'more_screen.dart' show syncLabel;

/// Khung chính của ứng dụng: thanh điều hướng dưới với 5 mục
/// Trang chủ, Từ vựng, Luyện tập, Thống kê, Khác.
class HomeScreen extends StatefulWidget {
  final LessonRepository repository;
  final N5Repository n5;
  final ProgressStore progress;
  final FlashcardStore flashcards;
  final Speaker speaker;
  final Recognizer recognizer;
  final AuthService auth;
  final SyncService? sync;

  HomeScreen({
    super.key,
    required this.repository,
    N5Repository? n5,
    required this.progress,
    required this.flashcards,
    required this.speaker,
    required this.recognizer,
    required this.auth,
    this.sync,
  }) : n5 = n5 ?? N5Repository();

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int _tab = 0;
  final _visited = <int>{0};
  final _roadmapKey = GlobalKey();
  WordBank? _bank;
  N5Data? _n5;
  Object? _loadError;
  late final AppLifecycleListener _lifecycle;
  DateTime? _since = DateTime.now();

  @override
  void initState() {
    super.initState();
    _lifecycle = AppLifecycleListener(
      onResume: () => _since = DateTime.now(),
      onHide: _countStudyTime,
    );
    _load();
  }

  @override
  void dispose() {
    _lifecycle.dispose();
    super.dispose();
  }

  /// Cộng thời gian mở ứng dụng từ lần đếm trước. Mỗi lần cộng tối đa 30 phút
  /// để ứng dụng để quên trên màn hình không bị tính quá nhiều.
  void _countStudyTime() {
    final since = _since;
    final now = DateTime.now();
    _since = now;
    if (since == null) return;
    var d = now.difference(since);
    if (d > const Duration(minutes: 30)) d = const Duration(minutes: 30);
    widget.progress.addStudyTime(d);
  }

  Future<void> _load() async {
    try {
      final n5 = await widget.n5.load();
      final bank = await WordBank.load(widget.repository, widget.n5);
      if (mounted) {
        setState(() {
          _n5 = n5;
          _bank = bank;
        });
      }
    } catch (e) {
      if (mounted) setState(() => _loadError = e);
    }
  }

  void _select(int tab) {
    _countStudyTime();
    setState(() {
      _tab = tab;
      _visited.add(tab);
    });
  }

  void _showRoadmap() {
    _select(0);
    widget.progress.setStudyLevel('N4');
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final ctx = _roadmapKey.currentContext;
      if (ctx != null) {
        Scrollable.ensureVisible(
          ctx,
          duration: const Duration(milliseconds: 300),
        );
      }
    });
  }

  void _push(Widget screen) =>
      Navigator.of(context).push(MaterialPageRoute(builder: (_) => screen));

  /// Gọi [build] khi dữ liệu từ vựng, ngữ pháp N5 đã tải xong.
  Widget _withData(Widget Function(WordBank bank, N5Data n5) build) {
    final bank = _bank;
    final n5 = _n5;
    if (bank != null && n5 != null) return build(bank, n5);
    return Scaffold(
      body: Center(
        child: _loadError == null
            ? const CircularProgressIndicator()
            : Text('Không tải được dữ liệu: $_loadError'),
      ),
    );
  }

  void _whenLoaded(void Function(WordBank bank, N5Data n5) action) {
    final bank = _bank;
    final n5 = _n5;
    if (bank != null && n5 != null) {
      action(bank, n5);
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Đang tải dữ liệu, thử lại sau giây lát.'),
        ),
      );
    }
  }

  void _learnWords() => _whenLoaded((bank, _) {
    final open = unlockedWords(bank, widget.progress);
    var words = open
        .where((w) => !widget.progress.isWordLearned(w.key))
        .take(20)
        .toList();
    // Đã học hết thì ôn lại ngẫu nhiên.
    if (words.isEmpty) words = ([...open]..shuffle()).take(20).toList();
    _push(
      WordStudyScreen(
        words: words,
        progress: widget.progress,
        speaker: widget.speaker,
      ),
    );
  });

  void _grammar() => _whenLoaded(
    (bank, n5) => _push(
      GrammarListScreen(
        lessons: [
          for (final g in bank.groups)
            if (g.lesson != null) g.lesson!,
        ],
        n5: n5,
        progress: widget.progress,
        speaker: widget.speaker,
      ),
    ),
  );

  void _listening() => _whenLoaded(
    (bank, n5) => openListening(
      context,
      bank: bank,
      n5Data: n5,
      progress: widget.progress,
      speaker: widget.speaker,
    ),
  );

  void _kanji() => _whenLoaded(
    (_, n5) => _push(
      KanjiScreen(
        kanji: n5.kanji,
        progress: widget.progress,
        speaker: widget.speaker,
      ),
    ),
  );

  Widget _page(int i) => switch (i) {
    0 => _homeTab(context),
    1 => _withData(
      (bank, _) => VocabListScreen(
        bank: bank,
        progress: widget.progress,
        speaker: widget.speaker,
      ),
    ),
    2 => _withData(
      (bank, n5) => PracticeScreen(
        bank: bank,
        n5: widget.n5,
        n5Data: n5,
        progress: widget.progress,
        speaker: widget.speaker,
      ),
    ),
    3 => ProfileScreen(
      auth: widget.auth,
      sync: widget.sync,
      progress: widget.progress,
      flashcards: widget.flashcards,
      bank: _bank,
      n5: _n5,
    ),
    _ => MoreScreen(
      auth: widget.auth,
      sync: widget.sync,
      progress: widget.progress,
      flashcards: widget.flashcards,
      bank: _bank,
      n5: _n5,
      onRoadmap: _showRoadmap,
    ),
  };

  static const _navItems = [
    ('nav-home', Icons.home_outlined, Icons.home_rounded, 'Trang chủ'),
    ('nav-vocab', Icons.translate_outlined, Icons.translate_rounded, 'Từ vựng'),
    (
      'nav-practice',
      Icons.edit_note_outlined,
      Icons.edit_note_rounded,
      'Luyện tập',
    ),
    (
      'nav-stats',
      Icons.bar_chart_outlined,
      Icons.bar_chart_rounded,
      'Thống kê',
    ),
    ('nav-more', Icons.more_horiz_rounded, Icons.more_horiz_rounded, 'Khác'),
  ];

  Widget _pages({required bool wide}) => IndexedStack(
    index: _tab,
    children: [
      for (var i = 0; i < 5; i++)
        if (!_visited.contains(i))
          const SizedBox.shrink()
        else if (wide)
          WideFrame(maxWidth: i == 0 ? 1240 : 1000, child: _page(i))
        else
          _page(i),
    ],
  );

  @override
  Widget build(BuildContext context) {
    if (isWide(context)) return _wideShell(context);
    return Scaffold(
      body: _pages(wide: false),
      bottomNavigationBar: _navFrame(
        NavigationBar(
          selectedIndex: _tab,
          labelBehavior: SkinPalette.current.skin == AppSkin.anime
              ? NavigationDestinationLabelBehavior.onlyShowSelected
              : null,
          onDestinationSelected: _select,
          destinations: [
            for (final (key, icon, selected, label) in _navItems)
              NavigationDestination(
                key: ValueKey(key),
                icon: Icon(icon),
                selectedIcon: Icon(selected),
                label: label,
              ),
          ],
        ),
      ),
    );
  }

  /// Laptop: thanh điều hướng dọc bên trái, nội dung bên phải.
  Widget _wideShell(BuildContext context) {
    final p = SkinPalette.current;
    final extended = MediaQuery.sizeOf(context).width >= 1100;
    final labelStyle = TextStyle(
      fontSize: 14,
      fontWeight: FontWeight.w700,
      color: p.muted,
    );
    return Scaffold(
      body: Row(
        children: [
          NavigationRail(
            extended: extended,
            minExtendedWidth: 210,
            backgroundColor: p.surface,
            indicatorColor: p.primarySoft,
            selectedIndex: _tab,
            onDestinationSelected: _select,
            labelType: extended ? null : NavigationRailLabelType.all,
            selectedIconTheme: IconThemeData(color: p.primary),
            unselectedIconTheme: IconThemeData(color: p.muted),
            selectedLabelTextStyle: labelStyle.copyWith(color: p.primary),
            unselectedLabelTextStyle: labelStyle,
            leading: Padding(
              padding: const EdgeInsets.fromLTRB(8, 20, 8, 28),
              child: Row(
                mainAxisSize: MainAxisSize.min,
                children: [
                  ClipRRect(
                    borderRadius: BorderRadius.circular(10),
                    child: Image.asset(
                      'assets/images/app_icon.png',
                      width: 40,
                      height: 40,
                      errorBuilder: (_, _, _) => Icon(
                        Icons.translate_rounded,
                        color: p.primary,
                        size: 32,
                      ),
                    ),
                  ),
                  if (extended) ...[
                    const SizedBox(width: 12),
                    Text(
                      'Nihongo',
                      style: TextStyle(
                        fontSize: 22,
                        fontWeight: FontWeight.w900,
                        color: p.text,
                      ),
                    ),
                  ],
                ],
              ),
            ),
            destinations: [
              for (final (key, icon, selected, label) in _navItems)
                NavigationRailDestination(
                  icon: Icon(icon, key: ValueKey(key)),
                  selectedIcon: Icon(selected),
                  label: Text(label),
                  padding: const EdgeInsets.symmetric(vertical: 4),
                ),
            ],
          ),
          VerticalDivider(width: 1, thickness: 1, color: p.border),
          Expanded(child: _pages(wide: true)),
        ],
      ),
    );
  }

  /// Anime: thanh điều hướng dạng viên thuốc nổi viền mực.
  Widget _navFrame(Widget bar) {
    final p = SkinPalette.current;
    if (p.skin != AppSkin.anime) return bar;
    return SafeArea(
      child: Padding(
        padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
        child: Container(
          decoration: BoxDecoration(
            color: p.navBackground,
            borderRadius: BorderRadius.circular(34),
            border: Border.all(color: p.border, width: 2.5),
            boxShadow: [BoxShadow(color: p.shadow, offset: const Offset(4, 4))],
          ),
          child: ClipRRect(
            borderRadius: BorderRadius.circular(32),
            child: MediaQuery.removePadding(
              context: context,
              removeBottom: true,
              child: bar,
            ),
          ),
        ),
      ),
    );
  }

  /// Màn hình rộng: hai cột (học hôm nay | trình độ); hẹp: một cột.
  Widget _twoColumns({
    required List<Widget> left,
    required List<Widget> right,
  }) {
    return LayoutBuilder(
      builder: (context, c) {
        if (c.maxWidth < 860) {
          return Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [...left, ...right],
          );
        }
        return Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Expanded(
              flex: 11,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: left,
              ),
            ),
            const SizedBox(width: 24),
            Expanded(
              flex: 10,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: right,
              ),
            ),
          ],
        );
      },
    );
  }

  Widget _homeTab(BuildContext context) {
    final skin = SkinPalette.current.skin;
    if (skin == AppSkin.neon) return _neonHome(context);
    final mech = skin == AppSkin.mechanical;
    return SkinBackground(
      child: SingleChildScrollView(
        key: const ValueKey('home-scroll'),
        padding: const EdgeInsets.only(bottom: 24),
        child: SafeArea(
          bottom: false,
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 14, 16, 0),
            child: ListenableBuilder(
              listenable: widget.progress,
              builder: (context, _) => Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  _twoColumns(
                    left: [
                      mech ? _mechHeader() : _animeHeader(),
                      const SizedBox(height: 14),
                      if (mech) ...[
                        _sectionLabel('▌ BẢNG ĐIỀU KHIỂN · HÔM NAY'),
                        _mechDashboard(),
                        const SizedBox(height: 12),
                        _mechContinue(),
                        const SizedBox(height: 16),
                        _sectionLabel('▌ HỆ MÔ-ĐUN'),
                      ] else ...[
                        _animeBubble(),
                        const SizedBox(height: 16),
                        _animeEpisode(),
                        const SizedBox(height: 18),
                      ],
                      _modules(mech),
                      const SizedBox(height: 14),
                      _reviewCard(context),
                      const SizedBox(height: 14),
                    ],
                    right: [_levelSection(context, mech: mech)],
                  ),
                  const SizedBox(height: 24),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  /// Số từ đã thuộc và tổng số từ của ứng dụng.
  (int, int) _wordProgress() {
    final bank = _bank;
    if (bank == null) return (0, 0);
    return (
      widget.progress.learnedCount(bank.all.map((w) => w.key)),
      bank.total,
    );
  }

  /// Bài đang học: bài đầu tiên đã mở mà chưa hoàn thành.
  int _currentLesson() {
    for (var n = firstLesson; n <= lastLesson; n++) {
      if (!widget.progress.isLessonCompleted(n)) return n;
    }
    return lastLesson;
  }

  void _openSettings() => _push(
    SettingsScreen(
      auth: widget.auth,
      progress: widget.progress,
      sync: widget.sync,
    ),
  );

  List<Widget> _headerButtons() => [
    SkinModeToggle(progress: widget.progress),
    const SizedBox(width: 8),
    SkinIconButton(
      key: const ValueKey('settings'),
      icon: Icons.settings_rounded,
      tooltip: 'Cài đặt',
      onPressed: _openSettings,
    ),
    if (widget.auth.available)
      _AccountButton(
        auth: widget.auth,
        progress: widget.progress,
        sync: widget.sync,
      ),
  ];

  Widget _sectionLabel(String text, {double bottom = 8}) => Padding(
    padding: EdgeInsets.only(left: 2, bottom: bottom),
    child: Text(text, style: skinLabelStyle()),
  );

  Widget _mechHeader() => Row(
    children: [
      Expanded(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('SYS.NIHONGO // 稼働中', style: skinLabelStyle()),
            const SizedBox(height: 4),
            Text(
              greeting(),
              style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w700),
            ),
          ],
        ),
      ),
      ..._headerButtons(),
    ],
  );

  Widget _animeHeader() {
    final p = SkinPalette.current;
    return Row(
      children: [
        Container(
          width: 52,
          height: 52,
          decoration: BoxDecoration(
            color: p.primarySoft,
            shape: BoxShape.circle,
            border: Border.all(color: p.border, width: 2.5),
          ),
          alignment: Alignment.center,
          child: const KumoMascot(width: 38),
        ),
        const SizedBox(width: 10),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                '「おはよう〜！」',
                style: TextStyle(
                  fontSize: 13,
                  fontWeight: FontWeight.w800,
                  color: p.primaryText,
                ),
              ),
              Text(
                greeting(),
                style: const TextStyle(
                  fontSize: 20,
                  fontWeight: FontWeight.w900,
                ),
              ),
            ],
          ),
        ),
        ..._headerButtons(),
      ],
    );
  }

  Widget _mechDashboard() {
    final (learned, total) = _wordProgress();
    final ratio = total == 0 ? 0.0 : learned / total;
    final p = SkinPalette.current;
    return AppCard(
      key: const ValueKey('goal-card'),
      child: Row(
        children: [
          GaugeDial(value: ratio, label: 'TỪ ĐÃ THUỘC'),
          const SizedBox(width: 18),
          Expanded(
            child: Column(
              children: [
                GaugeStatRow(
                  label: 'CHUỖI NGÀY',
                  value: '${widget.progress.streak()} ngày',
                ),
                GaugeStatRow(label: 'TỪ VỰNG', value: '$learned / $total'),
                GaugeStatRow(
                  label: 'CẤP ĐỘ',
                  value: 'JLPT N4',
                  color: p.primaryText,
                  last: true,
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _mechContinue() {
    final p = SkinPalette.current;
    return Container(
      decoration: skinCardDecoration(color: p.surfaceHigh),
      clipBehavior: Clip.antiAlias,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          const HazardStripe(),
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 14, 16, 16),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                Row(
                  children: [
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'TIẾP TỤC · BÀI ${_currentLesson()}',
                            style: skinLabelStyle(
                              color: p.primaryText,
                              size: 10,
                            ),
                          ),
                          const SizedBox(height: 4),
                          const Text(
                            'Học từ vựng',
                            style: TextStyle(
                              fontSize: 18,
                              fontWeight: FontWeight.w700,
                            ),
                          ),
                          Text(
                            'Flashcard • Luyện tập',
                            style: TextStyle(color: p.muted, fontSize: 13),
                          ),
                        ],
                      ),
                    ),
                    Container(
                      width: 60,
                      height: 60,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        color: p.surface,
                        border: Border.all(color: p.border),
                        borderRadius: BorderRadius.circular(3),
                      ),
                      child: const Text(
                        '語',
                        style: TextStyle(
                          fontSize: 34,
                          fontWeight: FontWeight.w900,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                FilledButton.icon(
                  key: const ValueKey('learn-words'),
                  onPressed: _learnWords,
                  iconAlignment: IconAlignment.end,
                  icon: const Icon(Icons.chevron_right_rounded),
                  label: const Text('KHỞI ĐỘNG'),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _animeBubble() {
    final (learned, total) = _wordProgress();
    final p = SkinPalette.current;
    final streak = widget.progress.streak();
    return Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const Padding(
          padding: EdgeInsets.only(top: 6),
          child: KumoMascot(width: 64, wink: true),
        ),
        const SizedBox(width: 4),
        Expanded(
          child: SpeechBubble(
            key: const ValueKey('goal-card'),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  streak > 0
                      ? 'Chuỗi $streak ngày rồi đó! Học tiếp nhé~'
                      : 'Hôm nay mình học cùng nhau nhé~',
                  style: const TextStyle(
                    fontWeight: FontWeight.w800,
                    fontSize: 15,
                  ),
                ),
                const SizedBox(height: 4),
                Text(
                  'Đã thuộc $learned/$total từ N4',
                  style: TextStyle(
                    color: p.muted,
                    fontSize: 13,
                    fontWeight: FontWeight.w700,
                  ),
                ),
                const SizedBox(height: 10),
                StripedProgress(value: total == 0 ? 0 : learned / total),
              ],
            ),
          ),
        ),
      ],
    );
  }

  Widget _animeEpisode() {
    final p = SkinPalette.current;
    final n = _currentLesson();
    return AppCard(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Transform.rotate(
                angle: -0.1,
                child: Container(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 10,
                    vertical: 4,
                  ),
                  decoration: BoxDecoration(
                    color: p.orangeSoft,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: p.border, width: 2),
                  ),
                  child: Text(
                    '第$n話',
                    style: TextStyle(
                      fontWeight: FontWeight.w900,
                      color: p.text,
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Bài $n · Học từ vựng',
                      style: const TextStyle(
                        fontSize: 17,
                        fontWeight: FontWeight.w900,
                      ),
                    ),
                    Text(
                      'Flashcard • Luyện tập',
                      style: TextStyle(
                        color: p.muted,
                        fontWeight: FontWeight.w700,
                      ),
                    ),
                  ],
                ),
              ),
            ],
          ),
          const SizedBox(height: 14),
          FilledButton.icon(
            key: const ValueKey('learn-words'),
            onPressed: _learnWords,
            iconAlignment: IconAlignment.end,
            icon: const Icon(Icons.play_arrow_rounded),
            label: const Text('Học tiếp'),
          ),
        ],
      ),
    );
  }

  Widget _modules(bool mech) {
    final items = [
      (const ValueKey('tile-grammar'), 'M-01', '文', 'Ngữ pháp', _grammar),
      (const ValueKey('tile-listening'), 'M-02', '聴', 'Luyện nghe', _listening),
      (const ValueKey('tile-kanji'), 'M-03', '漢', 'Kanji', _kanji),
    ];
    final p = SkinPalette.current;
    return Row(
      children: [
        for (var i = 0; i < items.length; i++) ...[
          if (i > 0) const SizedBox(width: 10),
          Expanded(
            child: mech
                ? AppCard(
                    key: items[i].$1,
                    onTap: items[i].$5,
                    padding: const EdgeInsets.fromLTRB(12, 10, 12, 12),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(items[i].$2, style: skinLabelStyle(size: 10)),
                        const SizedBox(height: 6),
                        Text(
                          items[i].$3,
                          style: const TextStyle(
                            fontSize: 26,
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                        Text(
                          items[i].$4,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w600,
                          ),
                        ),
                      ],
                    ),
                  )
                : Transform.rotate(
                    angle: (i.isEven ? -1 : 1) * 0.025,
                    child: AppCard(
                      key: items[i].$1,
                      onTap: items[i].$5,
                      color: p.tints[i % p.tints.length],
                      padding: const EdgeInsets.fromLTRB(10, 12, 10, 12),
                      child: Column(
                        children: [
                          Text(
                            items[i].$3,
                            style: const TextStyle(
                              fontSize: 30,
                              fontWeight: FontWeight.w900,
                            ),
                          ),
                          Text(
                            items[i].$4,
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: const TextStyle(fontWeight: FontWeight.w900),
                          ),
                        ],
                      ),
                    ),
                  ),
          ),
        ],
      ],
    );
  }

  Widget _neonHome(BuildContext context) {
    final auth = widget.auth;
    return SingleChildScrollView(
      key: const ValueKey('home-scroll'),
      padding: const EdgeInsets.only(bottom: 24),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          HeroScenery(
            child: SafeArea(
              bottom: false,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(20, 12, 12, 0),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Expanded(child: _HeroTitle()),
                    _HeroButton(
                      key: const ValueKey('settings'),
                      icon: Icons.settings_rounded,
                      onPressed: () => _push(
                        SettingsScreen(
                          auth: auth,
                          progress: widget.progress,
                          sync: widget.sync,
                        ),
                      ),
                    ),
                    if (auth.available)
                      _AccountButton(
                        auth: auth,
                        progress: widget.progress,
                        sync: widget.sync,
                      ),
                  ],
                ),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                _twoColumns(
                  left: [
                    GoalCard(
                      bank: _bank,
                      progress: widget.progress,
                      title: 'JLPT N4',
                    ),
                    const SizedBox(height: 14),
                    _LearnButton(onTap: _learnWords),
                    const SizedBox(height: 14),
                    Row(
                      children: [
                        Expanded(
                          child: _FeatureTile(
                            key: const ValueKey('tile-grammar'),
                            color: AppColors.purple,
                            icon: Icons.menu_book_rounded,
                            title: 'Ngữ pháp',
                            subtitle: 'Giải thích\nVí dụ',
                            onTap: _grammar,
                          ),
                        ),
                        const SizedBox(width: 10),
                        Expanded(
                          child: _FeatureTile(
                            key: const ValueKey('tile-listening'),
                            color: AppColors.green,
                            icon: Icons.headphones_rounded,
                            title: 'Luyện nghe',
                            subtitle: 'Audio\nDictation',
                            onTap: _listening,
                          ),
                        ),
                        const SizedBox(width: 10),
                        Expanded(
                          child: _FeatureTile(
                            key: const ValueKey('tile-kanji'),
                            color: AppColors.orange,
                            icon: Icons.brush_rounded,
                            title: 'Kanji',
                            subtitle: 'Học chữ Hán\nViết tay',
                            onTap: _kanji,
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 14),
                    _reviewCard(context),
                    const SizedBox(height: 14),
                  ],
                  right: [_levelSection(context)],
                ),
                const SizedBox(height: 24),
              ],
            ),
          ),
        ],
      ),
    );
  }

  Widget _lessonList(BuildContext context) {
    return FutureBuilder<Set<int>>(
      future: widget.repository.availableLessons(),
      builder: (context, snapshot) {
        if (!snapshot.hasData) {
          return const Center(child: CircularProgressIndicator());
        }
        final available = snapshot.data!;
        return ListenableBuilder(
          listenable: widget.progress,
          builder: (context, _) => Column(
            children: [
              for (var n = firstLesson; n <= lastLesson; n++)
                _lessonTile(context, n, available.contains(n)),
            ],
          ),
        );
      },
    );
  }

  Widget _lessonTile(BuildContext context, int number, bool written) {
    final progress = widget.progress;
    final unlocked = progress.isLessonUnlocked(number, first: firstLesson);
    final completed = progress.isLessonCompleted(number);
    final ready = written && unlocked;
    final color = completed
        ? AppColors.green
        : ready
        ? AppColors.primary
        : AppColors.muted;
    return AppCard(
      key: ValueKey('lesson-$number'),
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
      onTap: ready
          ? () => _push(
              LessonScreen(
                repository: widget.repository,
                progress: progress,
                flashcards: widget.flashcards,
                speaker: widget.speaker,
                recognizer: widget.recognizer,
                number: number,
              ),
            )
          : null,
      child: Row(
        children: [
          Container(
            width: 40,
            height: 40,
            alignment: Alignment.center,
            decoration: BoxDecoration(
              color: color.withValues(alpha: 0.13),
              shape: BoxShape.circle,
            ),
            child: Text(
              '$number',
              style: TextStyle(color: color, fontWeight: FontWeight.w800),
            ),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Bài $number',
                  style: TextStyle(
                    fontWeight: FontWeight.w700,
                    color: ready ? AppColors.text : AppColors.muted,
                  ),
                ),
                Text(
                  !written
                      ? 'Đang soạn nội dung'
                      : completed
                      ? 'Đã hoàn thành'
                      : unlocked
                      ? 'Sẵn sàng'
                      : 'Hoàn thành bài trước để mở',
                  style: TextStyle(color: AppColors.muted, fontSize: 13),
                ),
              ],
            ),
          ),
          Icon(
            completed
                ? Icons.check_circle_rounded
                : ready
                ? Icons.chevron_right_rounded
                : Icons.lock_outline_rounded,
            color: color,
          ),
        ],
      ),
    );
  }

  /// Các trình độ, mỗi trình độ một tab: N5, N3, N2 mở phần tổng hợp;
  /// N4 là lộ trình bài học.
  static const _levels = ['N5', 'N4', 'N3', 'N2'];

  late final _levelRepos = {
    'N5': widget.n5,
    'N3': N5Repository(level: 'n3'),
    'N2': N5Repository(level: 'n2'),
  };

  Widget _levelSection(BuildContext context, {bool? mech}) {
    return ListenableBuilder(
      key: _roadmapKey,
      listenable: widget.progress,
      builder: (context, _) {
        final level = widget.progress.studyLevel;
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(4, 22, 4, 10),
              child: mech == true
                  ? _sectionLabel('▌ TRÌNH ĐỘ', bottom: 0)
                  : Text(
                      'Trình độ',
                      style: TextStyle(
                        fontSize: 18,
                        fontWeight: mech == null
                            ? FontWeight.w800
                            : FontWeight.w900,
                      ),
                    ),
            ),
            _LevelTabs(
              levels: _levels,
              selected: level,
              onSelect: widget.progress.setStudyLevel,
            ),
            const SizedBox(height: 12),
            if (level == 'N4') ...[
              Padding(
                padding: const EdgeInsets.fromLTRB(4, 0, 4, 10),
                child: Text(
                  'Lộ trình N4: học lần lượt từng bài, xong bài trước mới mở bài sau.',
                  style: TextStyle(color: AppColors.muted, fontSize: 13),
                ),
              ),
              _lessonList(context),
            ] else
              _levelCards(context, _levelRepos[level]!),
          ],
        );
      },
    );
  }

  /// Thẻ mở phần tổng hợp của một trình độ và lối tắt tới từng phần.
  Widget _levelCards(BuildContext context, N5Repository repo) {
    void open(N5Section section) => _push(
      N5Screen(
        repository: repo,
        progress: widget.progress,
        speaker: widget.speaker,
        initialSection: section,
      ),
    );
    return FutureBuilder<N5Data>(
      key: ValueKey('level-${repo.level}'),
      future: repo.load(),
      initialData: repo.cached,
      builder: (context, snapshot) {
        final data = snapshot.data;
        if (data == null) {
          return snapshot.hasError
              ? Text('Không tải được dữ liệu: ${snapshot.error}')
              : const Center(child: CircularProgressIndicator());
        }
        final sections = N5Screen.sectionsOf(data);
        final summary = [
          if (data.grammar.isNotEmpty) '${data.grammarCount} mẫu ngữ pháp',
          if (data.topics.isNotEmpty) '${data.wordCount} từ vựng',
          if (data.tests.isNotEmpty) '${data.tests.length} đề test',
        ].join(' · ');
        return Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            AppCard(
              key: ValueKey('open-${repo.level}'),
              onTap: () => open(sections.first),
              child: Row(
                children: [
                  IconTile(Icons.auto_stories_rounded, color: AppColors.pink),
                  const SizedBox(width: 14),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'Tổng hợp ${repo.levelName}',
                          style: const TextStyle(
                            fontWeight: FontWeight.w700,
                            fontSize: 16,
                          ),
                        ),
                        Text(
                          summary,
                          style: TextStyle(
                            color: AppColors.muted,
                            fontSize: 13,
                          ),
                        ),
                      ],
                    ),
                  ),
                  Icon(Icons.chevron_right_rounded, color: AppColors.muted),
                ],
              ),
            ),
            const SizedBox(height: 10),
            Row(
              children: [
                for (final (i, (section, icon, color, sub)) in [
                  (
                    N5Section.grammar,
                    Icons.menu_book_rounded,
                    AppColors.purple,
                    '${data.grammarCount} mẫu',
                  ),
                  (
                    N5Section.vocab,
                    Icons.translate_rounded,
                    AppColors.green,
                    '${data.wordCount} từ',
                  ),
                  (
                    N5Section.tests,
                    Icons.assignment_rounded,
                    AppColors.orange,
                    '${data.tests.length} đề',
                  ),
                ].indexed) ...[
                  if (i > 0) const SizedBox(width: 10),
                  Expanded(
                    child: _FeatureTile(
                      key: ValueKey('level-${repo.level}-${section.key}'),
                      color: color,
                      icon: icon,
                      title: section.label,
                      subtitle: sub,
                      onTap: () => open(section),
                    ),
                  ),
                ],
              ],
            ),
          ],
        );
      },
    );
  }

  Widget _reviewCard(BuildContext context) {
    final flashcards = widget.flashcards;
    return ListenableBuilder(
      listenable: flashcards,
      builder: (context, _) {
        final due = flashcards.dueCards().length;
        return AppCard(
          child: Row(
            children: [
              IconTile(Icons.style_rounded, color: AppColors.orange),
              const SizedBox(width: 14),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      flashcards.totalCount == 0
                          ? 'Chưa có flashcard'
                          : 'Hôm nay cần ôn $due thẻ',
                      key: const ValueKey('due-count'),
                      style: const TextStyle(
                        fontWeight: FontWeight.w700,
                        fontSize: 16,
                      ),
                    ),
                    Text(
                      flashcards.totalCount == 0
                          ? 'Học xong phần Từ vựng của một bài để thêm thẻ.'
                          : 'Tổng cộng ${flashcards.totalCount} thẻ',
                      style: TextStyle(color: AppColors.muted, fontSize: 13),
                    ),
                  ],
                ),
              ),
              FilledButton(
                key: const ValueKey('start-review'),
                style: FilledButton.styleFrom(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 18,
                    vertical: 10,
                  ),
                ),
                onPressed: due == 0
                    ? null
                    : () => _push(
                        FlashcardScreen(
                          repository: widget.repository,
                          flashcards: flashcards,
                          progress: widget.progress,
                          speaker: widget.speaker,
                        ),
                      ),
                child: const Text('Ôn'),
              ),
            ],
          ),
        );
      },
    );
  }
}

// Bóng chữ tối để chữ trắng đọc rõ trên nền trời sáng của ảnh.
const _textShadow = [Shadow(color: Color(0xCC000000), blurRadius: 10)];

class _HeroTitle extends StatelessWidget {
  const _HeroTitle();

  @override
  Widget build(BuildContext context) {
    return const Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        SizedBox(height: 10),
        Text(
          'がんばろう！',
          style: TextStyle(
            fontSize: 32,
            fontWeight: FontWeight.w900,
            color: Colors.white,
            shadows: _textShadow,
          ),
        ),
        Text(
          'Học tiếng Nhật',
          style: TextStyle(
            fontSize: 22,
            fontWeight: FontWeight.w800,
            color: Colors.white,
            shadows: _textShadow,
          ),
        ),
        SizedBox(height: 6),
        Text(
          'Từng bước nhỏ, tiến bộ lớn.',
          style: TextStyle(
            fontSize: 14,
            color: Colors.white,
            fontWeight: FontWeight.w600,
            shadows: _textShadow,
          ),
        ),
      ],
    );
  }
}

class _HeroButton extends StatelessWidget {
  final IconData icon;
  final VoidCallback onPressed;

  const _HeroButton({super.key, required this.icon, required this.onPressed});

  @override
  Widget build(BuildContext context) {
    return IconButton(
      onPressed: onPressed,
      style: IconButton.styleFrom(
        backgroundColor: Colors.white.withValues(alpha: 0.12),
      ),
      icon: Icon(icon, color: Colors.white),
    );
  }
}

class _LearnButton extends StatelessWidget {
  final VoidCallback onTap;

  const _LearnButton({required this.onTap});

  @override
  Widget build(BuildContext context) {
    final radius = BorderRadius.circular(22);
    return Container(
      decoration: BoxDecoration(
        borderRadius: radius,
        gradient: const LinearGradient(
          colors: [Color(0xFF5E8BFF), Color(0xFF7B5CFF)],
        ),
        border: Border.all(color: const Color(0xFF9DB8FF)),
        boxShadow: [
          BoxShadow(
            color: AppColors.primary.withValues(alpha: 0.55),
            blurRadius: 24,
          ),
        ],
      ),
      child: Material(
        color: Colors.transparent,
        child: InkWell(
          key: const ValueKey('learn-words'),
          borderRadius: radius,
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.all(18),
            child: Row(
              children: [
                Container(
                  width: 52,
                  height: 52,
                  decoration: BoxDecoration(
                    color: Colors.white.withValues(alpha: 0.2),
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: const Icon(
                    Icons.style_rounded,
                    color: Colors.white,
                    size: 30,
                  ),
                ),
                const SizedBox(width: 14),
                const Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Học từ vựng',
                        style: TextStyle(
                          color: Colors.white,
                          fontSize: 20,
                          fontWeight: FontWeight.w800,
                        ),
                      ),
                      Text(
                        'Flashcard • Luyện tập',
                        style: TextStyle(color: Colors.white70),
                      ),
                    ],
                  ),
                ),
                const Icon(Icons.arrow_forward_rounded, color: Colors.white),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _FeatureTile extends StatelessWidget {
  final Color color;
  final IconData icon;
  final String title;
  final String subtitle;
  final VoidCallback onTap;

  const _FeatureTile({
    super.key,
    required this.color,
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.onTap,
  });

  @override
  Widget build(BuildContext context) {
    return AppCard(
      onTap: onTap,
      borderColor: color,
      color: Color.alphaBlend(color.withValues(alpha: 0.1), AppColors.surface),
      padding: const EdgeInsets.fromLTRB(12, 14, 12, 14),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Container(
            width: 42,
            height: 42,
            decoration: BoxDecoration(
              color: color.withValues(alpha: 0.2),
              borderRadius: BorderRadius.circular(13),
              border: Border.all(color: color.withValues(alpha: 0.8)),
              boxShadow: [
                BoxShadow(color: color.withValues(alpha: 0.4), blurRadius: 10),
              ],
            ),
            child: Icon(icon, color: color),
          ),
          const SizedBox(height: 12),
          Text(
            title,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            style: TextStyle(
              fontSize: 15.5,
              fontWeight: FontWeight.w800,
              color: color,
            ),
          ),
          const SizedBox(height: 2),
          Text(
            subtitle,
            maxLines: 2,
            style: TextStyle(
              color: AppColors.muted,
              fontSize: 11.5,
              height: 1.25,
            ),
          ),
        ],
      ),
    );
  }
}

/// Hàng tab chọn trình độ N5, N4, N3, N2.
class _LevelTabs extends StatelessWidget {
  final List<String> levels;
  final String selected;
  final ValueChanged<String> onSelect;

  const _LevelTabs({
    required this.levels,
    required this.selected,
    required this.onSelect,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(4),
      decoration: BoxDecoration(
        color: AppColors.surface,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppColors.border),
      ),
      child: Row(
        children: [
          for (final l in levels)
            Expanded(
              child: GestureDetector(
                key: ValueKey('level-tab-$l'),
                onTap: () => onSelect(l),
                child: AnimatedContainer(
                  duration: const Duration(milliseconds: 200),
                  padding: const EdgeInsets.symmetric(vertical: 10),
                  alignment: Alignment.center,
                  decoration: BoxDecoration(
                    color: l == selected ? AppColors.primary : null,
                    borderRadius: BorderRadius.circular(10),
                  ),
                  child: Text(
                    l,
                    style: TextStyle(
                      fontWeight: FontWeight.w800,
                      fontSize: 16,
                      color: l == selected
                          ? AppColors.onPrimary
                          : AppColors.muted,
                    ),
                  ),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

/// Ảnh đại diện góc phải: xem tài khoản, đăng nhập hoặc đăng xuất.
class _AccountButton extends StatelessWidget {
  final AuthService auth;
  final ProgressStore progress;
  final SyncService? sync;

  const _AccountButton({required this.auth, required this.progress, this.sync});

  @override
  Widget build(BuildContext context) {
    final user = auth.user;
    final neon = SkinPalette.current.skin == AppSkin.neon;
    return PopupMenuButton<String>(
      key: const ValueKey('account'),
      tooltip: 'Tài khoản',
      icon: user?.photoUrl != null
          ? CircleAvatar(
              radius: 16,
              backgroundImage: NetworkImage(user!.photoUrl!),
            )
          : neon
          ? const CircleAvatar(
              radius: 18,
              backgroundColor: Color(0x33FFFFFF),
              child: Icon(Icons.person_rounded, color: Colors.white),
            )
          : CircleAvatar(
              radius: 18,
              backgroundColor: AppColors.surfaceHigh,
              child: Icon(Icons.person_rounded, color: AppColors.text),
            ),
      onSelected: (value) {
        if (value == 'sign-out') auth.signOut();
        // Bỏ chế độ học thử để quay lại màn hình đăng nhập.
        if (value == 'sign-in') progress.setGuest(false);
        if (value == 'sync') sync?.syncNow();
      },
      itemBuilder: (_) => [
        if (user != null) ...[
          PopupMenuItem(
            enabled: false,
            child: Text('${user.name ?? ''}\n${user.email ?? ''}'.trim()),
          ),
          if (sync != null)
            PopupMenuItem(
              key: const ValueKey('sync'),
              value: 'sync',
              child: Text(syncLabel(sync!)),
            ),
          const PopupMenuItem(value: 'sign-out', child: Text('Đăng xuất')),
        ] else
          const PopupMenuItem(
            value: 'sign-in',
            child: Text('Đăng nhập bằng Google'),
          ),
      ],
    );
  }
}
