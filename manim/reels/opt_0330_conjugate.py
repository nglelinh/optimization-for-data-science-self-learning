"""Manim 3D-neon reel (>= 3 min): Fenchel Conjugate f*(y), 2x^2 -> y^2/8, Fenchel-Young & |x| -> I_{[-1,1]}.
Lesson: 03-03 The Conjugate Function (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-03 ───────────────────────────────────
def f_quad2(x):
    return 2.0 * x * x

def f_conj2(y):
    return (y * y) / 8.0

assert abs(f_conj2(4.0) - 2.0) < 1e-9
assert f_quad2(3.0) + f_conj2(4.0) == 20.0 and 20.0 > 3.0 * 4.0
assert f_quad2(1.0) + f_conj2(4.0) == 4.0 and 4.0 == 1.0 * 4.0


def badge_box(lines, y=-4.85, w=8.1, h=2.65, accent=CYAN):
    bg = RoundedRectangle(
        width=w, height=h, corner_radius=0.22,
        fill_color="#08161d", fill_opacity=0.92,
        stroke_color=accent, stroke_width=2.0,
    ).move_to([0, y, 0])
    grp = VGroup()
    for txt, col, sz in lines:
        t = Text(txt, font=SANS, font_size=sz, color=col)
        if t.width > w - 0.55:
            t.scale_to_fit_width(w - 0.55)
        grp.add(t)
    grp.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    grp.move_to(bg.get_center())
    return VGroup(bg, grp)


class OptConjugate(Scene):
    def construct(self):
        stars = make_starfield(90, seed=330)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-03 HÀM LIÊN HỢP FENCHEL", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hàm Liên Hợp Fenchel f*(y)", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Độ Chênh Cực Đại · Fenchel–Young · Đối Ngẫu", size=32, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt1(x, y):
            return np.array([-0.55 + x * 1.15, -1.25 + y * 0.42, 0.0])

        ax1_x = Arrow(pt1(-1.7, 0), pt1(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -2.5), pt1(0, 9.8), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs1 = np.linspace(-1.6, 2.2, 120)
        c_f = VMobject(color=CYAN, stroke_width=4.6).set_points_smoothly([pt1(x, min(9.8, 2 * x * x)) for x in xs1])
        g_f = VMobject(color=CYAN, stroke_width=11.0, stroke_opacity=0.15).set_points_smoothly([pt1(x, min(9.8, 2 * x * x)) for x in xs1])
        line_4x = Line(pt1(-0.5, -2.0), pt1(2.4, 9.6), color=GOLD, stroke_width=3.6)
        tang_4x = DashedLine(pt1(-0.1, -2.4), pt1(2.4, 7.6), color=MINT, stroke_width=3.0)
        lf = Text("f(x)=2x²", font=SANS, font_size=18, color=CYAN).move_to(pt1(-1.15, 7.2))
        l4 = Text("y·x = 4x", font=SANS, font_size=18, color=GOLD).move_to(pt1(1.85, 8.8))
        base1 = VGroup(ax1_x, ax1_y, g_f, c_f, line_4x, tang_4x, lf, l4)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~46s): Geometric Max Gap sup_x (4x - 2x^2) = 2 at x* = 1
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ý nghĩa hình học · f*(4) = maxₓ (4x − 2x²) đạt cực đại tại x* = 1", color=GOLD, size=21, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · Tính f*(y) cho f(x) = 2x² tại độ dốc y = 4:", GOLD, 21),
            ("• Quét x: đo khoảng cách thẳng đứng 4x − 2x² từ f(x) lên đường 4x.", WHITE, 20),
            ("• Đạo hàm 4 − 4x = 0 ⇒ cực đại tại x* = 1, khoảng cách f*(4) = 2!", MINT, 20),
            ("• Kéo đường 4x xuống 2 đơn vị → tiếp tuyến 4x − 2 chạm sát f(x)!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        x_tr = ValueTracker(-0.2)

        def make_gap_probe():
            x = x_tr.get_value()
            fx = 2.0 * x * x
            lx = 4.0 * x
            gap = lx - fx
            hit = abs(x - 1.0) < 0.06
            col = MINT if hit else (GOLD if gap >= 0 else CORAL)
            pf = pt1(x, min(9.8, fx))
            pl = pt1(x, min(9.8, max(-2.5, lx)))
            seg = Line(pf, pl, color=col, stroke_width=5.0)
            df = Dot(pf, radius=0.09, color=CYAN)
            dl = Dot(pl, radius=0.09, color=GOLD)
            read = Text(
                f"x={x:+.2f}  ·  4x − 2x² = {gap:+.2f}   {'★ CỰC ĐẠI f*(4) = 2!' if hit else ''}",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(seg, df, dl, read)

        gap_obj = always_redraw(make_gap_probe)
        self.add(gap_obj)
        self.play(x_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        star_lbl = Text("x*=1: f*(4)=2 ✓", font=SANS, font_size=18, color=MINT).next_to(pt1(1.0, 3.0), RIGHT, buff=0.16)
        self.play(FadeIn(star_lbl), run_time=0.9)
        self.wait(4.5)
        self.play(x_tr.animate.set_value(2.1), run_time=10.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(0.0), run_time=8.5, rate_func=smooth)
        self.play(x_tr.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(gap_obj)
        self.play(FadeOut(Group(cap1, card1, base1, star_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Sweeping Slope y -> Dual Parabola f*(y) = y^2 / 8
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Quét mọi độ dốc y ∈ [−4, 4] · Sinh parabol liên hợp f*(y) = y²/8", color=CYAN, size=21, y=4.08)
        card2 = badge_box([
            ("Công thức đóng:  f(x) = 2x²  ⟷  f*(y) = y² / 8:", GOLD, 22),
            ("• Điểm chạm tối ưu: x*(y) = y/4  ⇒  f*(y) = y(y/4) − 2(y/4)² = y²/8.", WHITE, 20),
            ("• Độ cong bị nghịch đảo: f(x)=½(4)x² (hẹp) → f*(y)=½(¼)y² (rộng)!", CYAN, 20),
            ("• Bao trên các hàm affine theo y ⇒ f*(y) LUÔN là hàm lồi!", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt2(u, v):
            return np.array([u * 0.58, -1.35 + v * 0.65, 0.0])

        ax2_x = Arrow(pt2(-4.4, 0), pt2(4.4, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -1.5), pt2(0, 6.2), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        us_f = np.linspace(-1.75, 1.75, 90)
        us_s = np.linspace(-4.2, 4.2, 120)
        cf2 = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt2(u, 2 * u * u) for u in us_f])
        cs2 = VMobject(color=PINK, stroke_width=4.6).set_points_smoothly([pt2(u, u * u / 8.0) for u in us_s])
        lf2 = Text("f(x)=2x² (hẹp)", font=SANS, font_size=17, color=CYAN).move_to(pt2(-2.2, 5.2))
        ls2 = Text("f*(y)=y²/8 (rộng)", font=SANS, font_size=17, color=PINK).move_to(pt2(2.7, 2.5))
        base2 = VGroup(ax2_x, ax2_y, cf2, cs2, lf2, ls2)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base2), run_time=1.6)

        y_tr = ValueTracker(-4.0)

        def make_dual_sweep():
            y = y_tr.get_value()
            xs = y / 4.0
            fxs = 2.0 * xs * xs
            fs = y * y / 8.0
            # Tangent line to f(x)=2x^2 with slope y: z(u) = y*u - fs
            u1 = max(-2.5, xs - 1.2)
            u2 = min(2.5, xs + 1.2)
            tl = Line(pt2(u1, y * u1 - fs), pt2(u2, y * u2 - fs), color=GOLD, stroke_width=3.2)
            dp = Dot(pt2(xs, fxs), radius=0.09, color=CYAN)
            ds = Dot(pt2(y, fs), radius=0.105, color=PINK)
            ring = Circle(radius=0.20, color=PINK, stroke_width=2.6).move_to(pt2(y, fs))
            read = Text(f"y={y:+.2f}  ·  x*={xs:+.2f}  ·  f*(y) = y²/8 = {fs:.2f}", font=SANS, font_size=19, color=PINK).scale_to_fit_width(5.15).move_to([0, -2.25, 0])
            return VGroup(tl, dp, ds, ring, read)

        dual_obj = always_redraw(make_dual_sweep)
        self.add(dual_obj)
        self.play(y_tr.animate.set_value(4.0), run_time=18.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(-4.0), run_time=15.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(4.0), run_time=7.0, rate_func=smooth)
        self.wait(2.4)

        self.remove(dual_obj)
        self.play(FadeOut(Group(cap2, card2, base2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Fenchel-Young Inequality f(x) + f*(y) >= xy
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bất đẳng thức Fenchel–Young · f(x) + f*(y) ≥ xy (với y = 4)", color=MINT, size=21, y=4.08)
        card3 = badge_box([
            ("Kiểm chứng số trực tiếp (cố định y = 4, f*(4) = 2):", GOLD, 22),
            ("• Tại x = 3:  f(3) + f*(4) = 18 + 2 = 20  >  3·4 = 12 (dấu chặt).", CYAN, 20),
            ("• Tại x = 1 = x*(4):  f(1) + f*(4) = 2 + 2 = 4  =  1·4 (DẤU BẰNG!).", MINT, 20),
            ("• Dấu bằng xảy ra đúng khi y ∈ ∂f(x) (chính là y = f'(x) = 4x).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        xfy = ValueTracker(3.0)
        fy_axis = Line([-2.3, -1.35, 0], [2.3, -1.35, 0], color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        lbl_l = Text("f(x) + f*(4)", font=SANS, font_size=21, color=CYAN).move_to([-1.15, -1.72, 0])
        lbl_r = Text("x · y (= 4x)", font=SANS, font_size=21, color=GOLD).move_to([1.15, -1.72, 0])
        fy_base = VGroup(fy_axis, lbl_l, lbl_r)
        self.play(FadeIn(fy_base), run_time=1.0)

        def make_fy_bars():
            x = xfy.get_value()
            lhs = 2.0 * x * x + 2.0
            rhs = 4.0 * x
            eq = abs(x - 1.0) < 0.05
            sc_h = 0.175
            hl = max(0.12, lhs * sc_h)
            hr = max(0.12, max(0.0, rhs) * sc_h)
            col_l = MINT if eq else CYAN
            col_r = MINT if eq else GOLD
            rl = RoundedRectangle(width=1.25, height=hl, corner_radius=0.10, fill_color=col_l, fill_opacity=0.72, stroke_color=col_l, stroke_width=2.5).move_to([-1.15, -1.35 + hl / 2.0, 0])
            rr = RoundedRectangle(width=1.25, height=hr, corner_radius=0.10, fill_color=col_r, fill_opacity=0.72, stroke_color=col_r, stroke_width=2.5).move_to([1.15, -1.35 + hr / 2.0, 0])
            vl = Text(f"{lhs:.2f}", font=SANS, font_size=22, color=WHITE).next_to(rl, UP, buff=0.10)
            vr = Text(f"{rhs:.2f}", font=SANS, font_size=22, color=WHITE).next_to(rr, UP, buff=0.10)
            sym = "=" if eq else ">"
            tag_s = "ĐẠT DẤU BẰNG! ★" if eq else f"hở +{lhs - rhs:.2f} ✓"
            read = Text(f"x={x:.2f}, y=4  ·  {lhs:.2f} {sym} {rhs:.2f}   [{tag_s}]", font=SANS, font_size=19, color=MINT if eq else GOLD).scale_to_fit_width(5.2).move_to([0, -2.28, 0])
            return VGroup(rl, rr, vl, vr, read)

        fy_obj = always_redraw(make_fy_bars)
        self.add(fy_obj)
        self.wait(3.5)
        self.play(xfy.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(xfy.animate.set_value(2.6), run_time=8.5, rate_func=smooth)
        self.play(xfy.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(1.5)

        self.remove(fy_obj)
        self.play(FadeOut(Group(cap3, card3, fy_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Example 3 — Conjugate of |x| is Indicator I_{[-1, 1]}(y)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Ví dụ kinh điển · Liên hợp của |x| là hàm chỉ thị I_{[−1, 1]}(y)", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("f(x) = |x|  ⇒  f*(y) = supₓ (yx − |x|):", GOLD, 22),
            ("• Khi |y| ≤ 1: đường yx nằm DƯỚI chữ V |x| ⇒ sup = 0 (tại x = 0).", MINT, 20),
            ("• Khi |y| > 1: đường yx vượt lên trên |x| ⇒ khoảng cách → +∞!", CORAL, 20),
            ("• Do đó f*(y) = I_{[−1,1]}(y) — liên hợp biến chuẩn thành hình cầu đối ngẫu!", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        def pt4(x, y):
            return np.array([x * 0.95, -0.65 + y * 0.95, 0.0])

        v_crv = VMobject(color=CYAN, stroke_width=4.6).set_points_as_corners([pt4(-2.4, 2.4), pt4(0, 0), pt4(2.4, 2.4)])
        ax4 = Arrow(pt4(-2.6, 0), pt4(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        lv = Text("f(x) = |x|", font=SANS, font_size=19, color=CYAN).move_to(pt4(1.75, 2.45))
        base4 = VGroup(ax4, v_crv, lv)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(base4), run_time=1.4)

        ya_tr = ValueTracker(-1.55)

        def make_abs_tilt():
            y = ya_tr.get_value()
            ok = abs(y) <= 1.001
            col = MINT if ok else CORAL
            ln = Line(pt4(-2.2, max(-1.2, min(2.6, -2.2 * y))), pt4(2.2, max(-1.2, min(2.6, 2.2 * y))), color=col, stroke_width=4.2)
            dot0 = Dot(pt4(0, 0), radius=0.095, color=GOLD)
            st = "f*(y) = 0  (|y| ≤ 1 ✓)" if ok else "f*(y) = +∞  (|y| > 1 ✗)"
            read = Text(f"độ dốc y = {y:+.2f}   ⇒   {st}", font=SANS, font_size=19, color=col).scale_to_fit_width(5.15).move_to([0, -2.22, 0])
            return VGroup(ln, dot0, read)

        abs_obj = always_redraw(make_abs_tilt)
        self.add(abs_obj)
        self.play(ya_tr.animate.set_value(1.55), run_time=15.0, rate_func=smooth)
        self.play(ya_tr.animate.set_value(-1.55), run_time=13.0, rate_func=smooth)
        self.wait(3.2)

        self.remove(abs_obj)
        self.play(FadeOut(Group(cap4, card4, base4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bốn tính chất kỳ diệu của f*(y)", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Định nghĩa:       f*(y) = supₓ (yᵀx − f(x))  (không gian độ dốc).", CYAN, 21),
            ("• Luôn lồi:         f* LUÔN là hàm lồi đóng, kể cả khi f không lồi!", MINT, 21),
            ("• Fenchel–Young:    f(x) + f*(y) ≥ xᵀy  (dấu '=' khi y ∈ ∂f(x)).", GOLD, 21),
            ("• Liên hợp kép:     f** = f khi f đóng & lồi (2x² ↔ y²/8; |x| ↔ I_{[−1,1]}).", LAVENDER, 20),
            ("• Bài học 03-03 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
