"""Manim 3D-neon reel (>= 3 min): Continuity, Uniform Continuity & Lipschitz Continuity.
Lesson: 00-01-01 Continuity and Uniform Continuity (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    STAGE_FILL, GRID_COL, make_starfield, gradient_serif, view_caption,
    make_projection_stage,
)

# ── Verified mathematics from lesson 00-01-01 ────────────────────────────────
L_ON_0_3 = 6.0
assert abs(3.0**2 - 2.5**2) <= L_ON_0_3 * abs(3.0 - 2.5)
for _n in (1, 5, 20, 100):
    _xn, _yn = float(_n), float(_n) + 1.0 / _n
    assert abs(abs(_yn - _xn) - 1.0 / _n) < 1e-12
    assert abs(_yn**2 - _xn**2 - (2.0 + 1.0 / (_n**2))) < 1e-9
    assert (_yn**2 - _xn**2) > 2.0


def badge_box(lines, y=-5.15, w=8.1, h=2.35, accent=CYAN):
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


class OptContinuity(Scene):
    def construct(self):
        stars = make_starfield(90, seed=101)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~32s): Opening Hook & Inclusion Hierarchy
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · GIẢI TÍCH NỀN TẢNG CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Liên tục, Liên tục đều", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("& Liên tục Lipschitz", size=48, colors=(GOLD, CORAL, PINK), y=4.95)
        sub = view_caption("Bậc thang kiểm soát độ dốc trong mọi định lý hội tụ", color=SKY, size=27, y=4.05)

        self.play(FadeIn(tag, shift=DOWN * 0.2), FadeIn(title), FadeIn(title2), run_time=1.8)
        self.play(FadeIn(sub, shift=UP * 0.15), run_time=1.2)
        self.wait(3.0)

        # Nested Venn-style luminous rings at center
        r_cont = Circle(radius=2.65, color=SKY, stroke_width=3.5, fill_color=SKY, fill_opacity=0.07).move_to([0, 0.35, 0])
        r_unif = Circle(radius=1.85, color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.10).move_to([0, 0.15, 0])
        r_lip  = Circle(radius=1.08, color=GOLD, stroke_width=4.0, fill_color=GOLD, fill_opacity=0.14).move_to([0, -0.05, 0])

        l_cont = Text("Liên tục tại điểm  (x² trên ℝ)", font=SANS, font_size=22, color=SKY).move_to([0, 2.45, 0])
        l_unif = Text("Liên tục đều  (√x trên [0,∞))", font=SANS, font_size=21, color=TEAL).move_to([0, 1.48, 0])
        l_lip  = Text("L-Lipschitz\n|f(x)−f(y)| ≤ L|x−y|", font=SANS, font_size=20, color=GOLD).move_to([0, -0.05, 0])

        card1 = badge_box([
            ("Câu hỏi cốt lõi trong Tối ưu hóa:", GOLD, 24),
            ("• Liên tục điểm: chỉ an toàn cục bộ quanh x₀.", WHITE, 22),
            ("• Liên tục đều: 1 bán kính δ chung cho mọi điểm.", TEAL, 22),
            ("• Lipschitz: khóa trần độ dốc L → tính được số bước lặp!", MINT, 22),
        ], y=-4.65, h=2.7, accent=CYAN)

        self.play(Create(r_cont), FadeIn(l_cont), run_time=1.8)
        self.wait(2.2)
        self.play(Create(r_unif), FadeIn(l_unif), run_time=1.8)
        self.wait(2.2)
        self.play(Create(r_lip), FadeIn(l_lip), run_time=1.8)
        self.play(FadeIn(card1, shift=UP * 0.2), run_time=1.5)
        self.wait(9.5)

        act1_objs = Group(r_cont, r_unif, r_lip, l_cont, l_unif, l_lip, card1, sub)
        self.play(FadeOut(act1_objs), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Live ε–δ Window on f(x) = x² over [0, 3] (L = 6)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Khung ε–δ động trên f(x) = x² (đoạn [0, 3])", color=CYAN, size=27, y=4.05)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(cap2), FadeIn(stage), run_time=1.4)

        # Coordinate mapping inside stage [-2.6, 2.6] x [-2.35, 2.95] -> x in [0, 3.2], y in [0, 10]
        def pt(x, y):
            sx = -2.45 + (x / 3.2) * 4.95
            sy = -2.15 + (y / 10.0) * 4.95
            return np.array([sx, sy, 0.0])

        ax_x = Arrow(pt(-0.08, 0), pt(3.25, 0), buff=0, color=WHITE, stroke_width=2.2, max_tip_length_to_length_ratio=0.04)
        ax_y = Arrow(pt(0, -0.2), pt(0, 10.2), buff=0, color=WHITE, stroke_width=2.2, max_tip_length_to_length_ratio=0.04)
        lbl_x = Text("x ∈ [0, 3]", font=SANS, font_size=20, color=WHITE).move_to(pt(2.85, -0.75))
        lbl_y = Text("f(x) = x²", font=SANS, font_size=20, color=CYAN).move_to(pt(0.75, 9.8))

        xs = np.linspace(0.0, 3.05, 100)
        curve_pts = [pt(x, x * x) for x in xs]
        curve_glow = VMobject(color=CYAN, stroke_width=10, stroke_opacity=0.22).set_points_smoothly(curve_pts)
        curve = VMobject(color=WHITE, stroke_width=3.6).set_points_smoothly(curve_pts)
        self.play(Create(ax_x), Create(ax_y), FadeIn(lbl_x), FadeIn(lbl_y), Create(curve_glow), Create(curve), run_time=2.0)

        x0_tr = ValueTracker(0.55)
        eps = 0.85

        def make_ed_window():
            x0 = x0_tr.get_value()
            y0 = x0 * x0
            # Exact safe delta on right side: (x0 + d)^2 - x0^2 = eps => d = sqrt(y0 + eps) - x0
            delta = math.sqrt(y0 + eps) - x0
            slope = 2.0 * x0
            p0 = pt(x0, y0)
            p_yl = pt(0.0, max(0.0, y0 - eps))
            p_yh = pt(0.0, min(10.0, y0 + eps))
            p_xl = pt(max(0.0, x0 - delta), 0.0)
            p_xh = pt(min(3.15, x0 + delta), 0.0)

            y_band = Rectangle(
                width=4.95, height=max(0.05, p_yh[1] - p_yl[1]),
                fill_color=GOLD, fill_opacity=0.15, stroke_color=GOLD, stroke_width=1.4,
            ).move_to([pt(1.6, 0)[0], 0.5 * (p_yl[1] + p_yh[1]), 0])

            x_band = Rectangle(
                width=max(0.05, p_xh[0] - p_xl[0]), height=4.95,
                fill_color=TEAL, fill_opacity=0.18, stroke_color=TEAL, stroke_width=1.6,
            ).move_to([0.5 * (p_xl[0] + p_xh[0]), pt(0, 5.0)[1], 0])

            # Tangent segment
            dx = 0.42
            t_a = pt(max(0.0, x0 - dx), max(0.0, y0 - slope * dx))
            t_b = pt(min(3.1, x0 + dx), min(9.8, y0 + slope * dx))
            tang = Line(t_a, t_b, color=PINK, stroke_width=3.2)
            dot = Dot(p0, radius=0.11, color=GOLD)
            ring = Dot(p0, radius=0.20, color=GOLD).set_opacity(0.28)

            info = Text(
                f"x₀ = {x0:.2f}   |   f'(x₀) = {slope:.2f}   |   δ(x₀) = {delta:.3f}",
                font=SANS, font_size=22, color=GOLD,
            ).move_to([0, -2.92, 0])
            return VGroup(y_band, x_band, tang, ring, dot, info)

        ed_dyn = always_redraw(make_ed_window)
        card2 = badge_box([
            ("Giữ cố định dải sai số đầu ra ε = 0.85:", GOLD, 23),
            ("• Khi x₀ tăng từ 0.55 → 2.80, độ dốc 2x₀ tăng mạnh.", WHITE, 21),
            ("• Bán kính an toàn δ(x₀) buộc phải co hẹp dần!", CORAL, 21),
            ("• Trên [0, 3]: |x²−y²| = |x+y|·|x−y| ≤ 6|x−y| ⇒ L = 6.", MINT, 21),
        ], y=-4.85, h=2.65, accent=TEAL)

        self.add(ed_dyn)
        self.play(FadeIn(card2, shift=UP * 0.15), run_time=1.3)
        self.wait(2.5)
        self.play(x0_tr.animate.set_value(1.50), run_time=7.5, rate_func=smooth)
        self.wait(3.0)
        self.play(x0_tr.animate.set_value(2.80), run_time=9.0, rate_func=smooth)
        self.wait(4.5)
        self.play(x0_tr.animate.set_value(0.70), run_time=5.5, rate_func=smooth)
        self.wait(5.0)

        self.remove(ed_dyn)
        self.play(
            FadeOut(Group(cap2, stage, ax_x, ax_y, lbl_x, lbl_y, curve_glow, curve, card2)),
            run_time=1.2,
        )

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Counter-example on ℝ: x_n = n, y_n = n + 1/n
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Phản ví dụ trên ℝ: x² KHÔNG liên tục đều!", color=CORAL, size=27, y=4.05)
        stage3 = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(cap3), FadeIn(stage3), run_time=1.3)

        # Dual gauge bars inside stage3 showing |y_n - x_n| -> 0 vs |f(y_n) - f(x_n)| > 2
        n_tr = ValueTracker(1.0)

        def make_counter_panel():
            nv = n_tr.get_value()
            dx_in = 1.0 / nv
            dy_out = 2.0 + 1.0 / (nv * nv)

            hdr = Text(f"Chọn cặp điểm:  x_n = {nv:.1f}   và   y_n = x_n + 1/n", font=SANS, font_size=23, color=SKY).move_to([0, 2.55, 0])
            # Input bar
            lbl_in = Text(f"Khoảng cách đầu vào  |y_n − x_n| = 1/n = {dx_in:.4f}", font=SANS, font_size=21, color=TEAL).move_to([0, 1.55, 0])
            bg_in = RoundedRectangle(width=4.9, height=0.48, corner_radius=0.12, fill_color="#0c2830", fill_opacity=1.0, stroke_color=TEAL, stroke_width=1.6).move_to([0, 0.92, 0])
            w_in = max(0.08, 4.7 * min(1.0, dx_in))
            bar_in = RoundedRectangle(width=w_in, height=0.34, corner_radius=0.09, fill_color=TEAL, fill_opacity=0.92, stroke_width=0)
            bar_in.move_to(bg_in.get_center()).align_to(bg_in, LEFT).shift(RIGHT * 0.1)

            # Output bar
            lbl_out = Text(f"Độ lệch đầu ra  |y_n² − x_n²| = 2 + 1/n² = {dy_out:.4f}", font=SANS, font_size=21, color=CORAL).move_to([0, -0.22, 0])
            bg_out = RoundedRectangle(width=4.9, height=0.48, corner_radius=0.12, fill_color="#2a1017", fill_opacity=1.0, stroke_color=CORAL, stroke_width=1.6).move_to([0, -0.85, 0])
            w_out = max(0.08, 4.7 * min(1.0, dy_out / 3.2))
            bar_out = RoundedRectangle(width=w_out, height=0.34, corner_radius=0.09, fill_color=CORAL, fill_opacity=0.92, stroke_width=0)
            bar_out.move_to(bg_out.get_center()).align_to(bg_out, LEFT).shift(RIGHT * 0.1)

            # Threshold line at 2.0
            x_thr = bg_out.get_left()[0] + 0.1 + 4.7 * (2.0 / 3.2)
            thr_line = DashedLine([x_thr, -1.25, 0], [x_thr, -0.45, 0], color=GOLD, stroke_width=2.6)
            thr_lbl = Text("Ngưỡng > 2.0", font=SANS, font_size=18, color=GOLD).move_to([x_thr, -1.52, 0])

            verdict = Text(
                "Đầu vào → 0, nhưng đầu ra KHÔNG BAO GIỜ < 2!",
                font=SANS, font_size=21, color=GOLD,
            ).move_to([0, -2.18, 0])

            return VGroup(hdr, lbl_in, bg_in, bar_in, lbl_out, bg_out, bar_out, thr_line, thr_lbl, verdict)

        counter_dyn = always_redraw(make_counter_panel)
        card3 = badge_box([
            ("Kiểm chứng số học trực tiếp từ bài học:", CORAL, 23),
            ("• Tại n = 10:   |y−x| = 0.100   nhưng |f(y)−f(x)| = 2.01", WHITE, 21),
            ("• Tại n = 100: |y−x| = 0.010   nhưng |f(y)−f(x)| = 2.0001", WHITE, 21),
            ("• Với ε = 1, mọi δ > 0 đều thất bại ⇒ mất liên tục đều!", GOLD, 21),
        ], y=-4.85, h=2.65, accent=CORAL)

        self.add(counter_dyn)
        self.play(FadeIn(card3, shift=UP * 0.15), run_time=1.3)
        self.wait(3.0)
        self.play(n_tr.animate.set_value(10.0), run_time=9.0, rate_func=smooth)
        self.wait(4.0)
        self.play(n_tr.animate.set_value(100.0), run_time=11.0, rate_func=smooth)
        self.wait(10.5)

        self.remove(counter_dyn)
        self.play(FadeOut(Group(cap3, stage3, card3)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~42s): Lipschitz Double Cone & Gradient Descent Step η = 1/L
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Nón Lipschitz & Bước học an toàn η = 1/L", color=GOLD, size=27, y=4.05)
        stage4 = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(cap4), FadeIn(stage4), run_time=1.3)

        # Draw sin(x) with sliding Lipschitz cone slope L = 1
        def pt4(x, y):
            return np.array([x * 0.72, 0.35 + y * 1.15, 0.0])

        xs4 = np.linspace(-3.4, 3.4, 140)
        sin_pts = [pt4(x, math.sin(x)) for x in xs4]
        sin_glow = VMobject(color=MINT, stroke_width=10, stroke_opacity=0.20).set_points_smoothly(sin_pts)
        sin_cur = VMobject(color=WHITE, stroke_width=3.6).set_points_smoothly(sin_pts)
        ax4 = Line(pt4(-3.5, 0), pt4(3.5, 0), color=WHITE, stroke_width=1.4, stroke_opacity=0.35)
        lbl4 = Text("f(x) = sin(x)  ·  1-Lipschitz (|cos x| ≤ 1)", font=SANS, font_size=21, color=MINT).move_to([0, 2.78, 0])
        self.play(Create(ax4), Create(sin_glow), Create(sin_cur), FadeIn(lbl4), run_time=1.8)

        xc_tr = ValueTracker(-2.4)

        def make_cone():
            xc = xc_tr.get_value()
            yc = math.sin(xc)
            p0 = pt4(xc, yc)
            dx = 1.15
            p_ur = pt4(xc + dx, yc + dx)
            p_dr = pt4(xc + dx, yc - dx)
            p_ul = pt4(xc - dx, yc + dx)
            p_dl = pt4(xc - dx, yc - dx)
            cone_r = Polygon(p0, p_ur, p_dr, fill_color=GOLD, fill_opacity=0.18, stroke_color=GOLD, stroke_width=2.0)
            cone_l = Polygon(p0, p_ul, p_dl, fill_color=GOLD, fill_opacity=0.18, stroke_color=GOLD, stroke_width=2.0)
            dot = Dot(p0, radius=0.11, color=GOLD)
            tag_c = Text(f"x = {xc:+.2f}  |  |f'(x)| = {abs(math.cos(xc)):.2f} ≤ L = 1", font=SANS, font_size=21, color=GOLD).move_to([0, -2.18, 0])
            return VGroup(cone_r, cone_l, dot, tag_c)

        cone_dyn = always_redraw(make_cone)
        card4 = badge_box([
            ("Ý nghĩa hình học của L-Lipschitz:", GOLD, 23),
            ("• Mọi đồ thị L-Lipschitz luôn nằm lọt trong nón độ dốc ±L.", WHITE, 21),
            ("• Với δ = ε / L, ta có ngay công thức liên tục đều tường minh.", TEAL, 21),
            ("• Trong Gradient Descent: ∇f là L-Lipschitz ⇒ chọn η ≤ 1/L!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.add(cone_dyn)
        self.play(FadeIn(card4, shift=UP * 0.15), run_time=1.3)
        self.wait(2.5)
        self.play(xc_tr.animate.set_value(2.4), run_time=14.0, rate_func=smooth)
        self.wait(3.5)
        self.play(xc_tr.animate.set_value(0.0), run_time=8.0, rate_func=smooth)
        self.wait(9.0)

        self.remove(cone_dyn)
        self.play(FadeOut(Group(cap4, stage4, ax4, sin_glow, sin_cur, lbl4, card4)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Closing Formula & Takeaway Summary
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tổng kết · Ghi nhớ cho toàn khóa Tối ưu hóa", color=MINT, size=29, y=3.85)
        summary = badge_box([
            ("1. Liên tục tại c:  |x−c| < δ(ε, c) ⇒ |f(x)−f(c)| < ε", SKY, 22),
            ("2. Liên tục đều:    |x−y| < δ(ε)    ⇒ |f(x)−f(y)| < ε", TEAL, 22),
            ("3. L-Lipschitz:     |f(x)−f(y)| ≤ L · |x−y|   (δ = ε/L)", GOLD, 22),
            ("4. Chuỗi bao hàm:   Lipschitz ⊂ Liên tục đều ⊂ Liên tục", MINT, 22),
            ("5. Heine–Cantor:    Liên tục trên tập compact ⇒ Liên tục đều", LAVENDER, 22),
            ("6. Ứng dụng ML:     Hàm L-smooth giúp chọn bước học η = 1/L", PINK, 22),
        ], y=-0.35, w=8.2, h=5.8, accent=MINT)

        footer = Text("Tự học Tối ưu hóa cho Khoa học Dữ liệu · Chương 0", font=SERIF, font_size=24, color=CYAN).move_to([0, -5.25, 0])

        self.play(FadeIn(cap5), FadeIn(summary, shift=UP * 0.2), FadeIn(footer), run_time=2.0)
        self.wait(26.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary, footer)), run_time=1.5)
