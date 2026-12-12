import 'package:flutter/material.dart';

import '../skins.dart';

/// Từ độ rộng này (laptop, cửa sổ lớn) app dùng bố cục rộng: thanh điều
/// hướng bên trái, trang chủ chia hai cột, các trang con nằm giữa màn hình.
const double kWideBreakpoint = 840;

bool isWide(BuildContext context) =>
    MediaQuery.sizeOf(context).width >= kWideBreakpoint;

/// Giữ nội dung trong khung rộng tối đa [maxWidth] ở giữa khi màn hình rộng.
class WideFrame extends StatelessWidget {
  final double maxWidth;
  final bool shade;
  final Widget child;

  const WideFrame({
    super.key,
    this.maxWidth = 1000,
    this.shade = false,
    required this.child,
  });

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, c) {
        if (c.maxWidth < kWideBreakpoint || c.maxWidth <= maxWidth) {
          return child;
        }
        final framed = Center(
          child: ConstrainedBox(
            constraints: BoxConstraints(maxWidth: maxWidth),
            child: child,
          ),
        );
        if (!shade) return framed;
        final p = SkinPalette.current;
        return ColoredBox(
          color: Color.lerp(p.background, Colors.black, 0.3)!,
          child: framed,
        );
      },
    );
  }
}

/// Chuyển trang như mặc định, nhưng trên màn hình rộng các trang con
/// (bài học, tổng hợp, flashcard…) nằm trong khung giữa thay vì kéo giãn.
class WidePageTransitionsBuilder extends PageTransitionsBuilder {
  const WidePageTransitionsBuilder();

  static const _base = PageTransitionsTheme();

  @override
  Widget buildTransitions<T>(
    PageRoute<T> route,
    BuildContext context,
    Animation<double> animation,
    Animation<double> secondaryAnimation,
    Widget child,
  ) {
    final framed = route.isFirst
        ? child
        : WideFrame(maxWidth: 1000, shade: true, child: child);
    return _base.buildTransitions(
      route,
      context,
      animation,
      secondaryAnimation,
      framed,
    );
  }
}
