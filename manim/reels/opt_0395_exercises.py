"""Manim 3D-neon reel (>= 3 min): Practical Exercises — Subdifferential Fan & Jensen AM-GM.
Lesson: 03-10 Bai Tap Thuc Hanh - Ham Convex (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-10 ───────────────────────────────────
# Worked example: f(x) = |x - 2| + x^2
# x < 2: x^2 - x + 2, f'(x) = 2x - 1 -> left derivative at 2 is 3
# x > 2: x^2 + x - 2, f'(x) = 2x + 1 -> right derivative at 2 is 5
# Subdifferential at kink x=2: partial f(2) = [3, 5] (0 not in [3, 5] -> NOT min!)
# Global minimum: 2x - 1 = 0 => x* = 0.5 < 2, f(0.5) = |0.5 - 2| + 0.25 = 1.75 < f(2) = 4
f_kink = lambda x: abs(x - 2.0) + x * x
assert abs(f_kink(2.0) - 4.0) < 1e-9
assert abs(f_kink(0.5) - 1.75) < 1e-9
assert (2 * 2 - 1) == 3 and (2 * 2 + 1) == 5


def badge_box(lines, y=-4.95, w=8.1, h=2.70, accent=CYAN):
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


class OptCh03Exercises(Scene):
    def construct(self):
        stars = make_starfield(90, seed=395)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · BÀI TẬP THỰC HÀNH HÀM LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Dưới Vi Phân & Tối Ưu Không Trơn", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Quạt ∂f(x) · 0 ∈ ∂f(x*) · Jensen", size=37, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Subdifferential Fan at Kink x = 2 of f(x) = |x-2| + x^2
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học: Quạt dưới vi phân ∂f(2) = [3, 5] của |x − 2| + x²", color=CYAN, size=21, y=4.05)
        card1 = badge_box([
            ("Hàm không khả vi tại x = 2:  f(x) = |x − 2| + x²:", GOLD, 22),
            ("• Nhánh trái (x < 2): f'(x) = 2x − 1 → tiến tới độ dốc 3 tại x = 2⁻.", CYAN, 20),
            ("• Nhánh phải (x > 2): f'(x) = 2x + 1 → tiến tới độ dốc 5 tại x = 2⁺.", PINK, 20),
            ("• Quạt ∂f(2) = [3, 5]: mọi tiếp tuyến dốc g ∈ [3, 5] nằm dưới đồ thị ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CYAN)

        def pt1(x, y):
            return O + np.array([(x - 1.2) * 1.45, (y - 3.6) * 0.62, 0.0])

        ax_x1 = Arrow(pt1(-0.5, 0), pt1(3.0, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y1 = Arrow(pt1(0, -0.3), pt1(0, 7.6), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs_l = np.linspace(-0.4, 2.0, 55)
        xs_r = np.linspace(2.0, 2.55, 35)
        crv_l = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly([pt1(x, f_kink(x)) for x in xs_l])
        crv_r = VMobject(color=PINK, stroke_width=4.0).set_points_smoothly([pt1(x, f_kink(x)) for x in xs_r])
        dk = Dot(pt1(2.0, 4.0), radius=0.10, color=GOLD)
        lk = Text("Gấp khúc (2, 4)", font=SANS, font_size=17, color=GOLD).next_to(dk, UL, buff=0.12)
        g1_base = VGroup(ax_x1, ax_y1, crv_l, crv_r, dk, lk)
        self.play(FadeIn(cap1), FadeIn(card1), FadeIn(g1_base), run_time=1.8)

        slope_tr = ValueTracker(3.0)

        def make_fan_line():
            g_sl = slope_tr.get_value()
            # Line y = 4 + g_sl * (x - 2) clamped to x in [1.1, 2.65]
            xa, xb = 1.15, 2.65
            ya = max(-0.2, min(7.5, 4.0 + g_sl * (xa - 2.0)))
            yb = max(-0.2, min(7.5, 4.0 + g_sl * (xb - 2.0)))
            # Recompute exact endpoints on y bounds if needed
            t_ln = Line(pt1(xa, 4.0 + g_sl * (xa - 2.0)), pt1(xb, 4.0 + g_sl * (xb - 2.0)), color=MINT, stroke_width=3.8)
            read = Text(f"Độ dốc g = {g_sl:.2f} ∈ ∂f(2) = [3, 5]  |  Nằm hoàn toàn dưới đồ thị ✓", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(t_ln, read)

        fan_obj = always_redraw(make_fan_line)
        self.add(fan_obj)
        self.play(slope_tr.animate.set_value(5.0), run_time=14.0, rate_func=smooth)
        self.wait(3.0)
        self.play(slope_tr.animate.set_value(3.0), run_time=10.5, rate_func=smooth)
        self.play(slope_tr.animate.set_value(4.0), run_time=5.5, rate_func=smooth)
        self.wait(2.0)
        self.remove(fan_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=0.8)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Nonsmooth Optimality Condition 0 ∈ ∂f(x*)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Tìm cực tiểu toàn cục: Kiểm tra 0 ∈ ∂f(x*) → x* = 0.5, f(0.5) = 1.75!", color=GOLD, size=21, y=4.05)
        card2 = badge_box([
            ("Điều kiện tối ưu không trơn 0 ∈ ∂f(x*) trên |x − 2| + x²:", GOLD, 21),
            ("• Tại điểm gấp khúc x = 2: 0 ∉ [3, 5] ⇒ x = 2 KHÔNG phải cực tiểu!", CORAL, 20),
            ("• Trên nhánh x < 2: 2x − 1 = 0 ⇒ x* = 0.5 < 2 (thỏa mãn!).", MINT, 20),
            ("• Giá trị tối ưu: f(0.5) = |0.5 − 2| + 0.5² = 1.75  (nhỏ hơn hẳn f(2) = 4 ✓!).", WHITE, 19),
        ], y=-4.95, h=2.70, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        x_opt_tr = ValueTracker(2.45)

        def make_opt_sweep():
            xv = x_opt_tr.get_value()
            yv = f_kink(xv)
            sl = (2.0 * xv + 1.0) if xv > 2.0 else (2.0 * xv - 1.0)
            hit_opt = abs(xv - 0.5) < 0.06
            col = GOLD if hit_opt else (CORAL if abs(xv - 2.0) < 0.08 else CYAN)
            xa, xb = xv - 0.55, xv + 0.55
            tan = Line(pt1(xa, yv + sl * (xa - xv)), pt1(xb, yv + sl * (xb - xv)), color=col, stroke_width=3.6)
            dot = Dot(pt1(xv, yv), radius=0.10, color=col)
            st = "0 ∈ ∂f(0.5) ⇒ CỰC TIỂU TOÀN CỤC ✓!" if hit_opt else (f"0 ∉ [3,5] ✗" if abs(xv - 2.0) < 0.08 else f"g = {sl:+.2f} ≠ 0")
            read = Text(f"x={xv:.2f} | f(x)={yv:.2f} | {st}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(tan, dot, read)

        opt_obj = always_redraw(make_opt_sweep)
        self.add(opt_obj)
        self.play(x_opt_tr.animate.set_value(2.00), run_time=6.0, rate_func=smooth)
        self.wait(3.5)
        self.play(x_opt_tr.animate.set_value(0.50), run_time=13.5, rate_func=smooth)
        min_lbl = Text("x* = 0.5, f* = 1.75 ✓", font=SANS, font_size=18, color=GOLD).next_to(pt1(0.5, 1.75), DOWN, buff=0.16)
        self.play(FadeIn(min_lbl), run_time=0.8)
        self.wait(6.0)
        self.play(x_opt_tr.animate.set_value(-0.25), run_time=4.0, rate_func=smooth)
        self.play(x_opt_tr.animate.set_value(0.50), run_time=4.0, rate_func=smooth)
        self.remove(opt_obj)
        self.play(FadeOut(Group(cap2, card2, g1_base, min_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Exercise 4 — Subdifferential of |x| and ReLU max(0, x)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bài tập 4: Dưới vi phân tại 0 của |x| là [−1, 1] và ReLU là [0, 1]", color=LAVENDER, size=21, y=4.05)
        card3 = badge_box([
            ("So sánh hai hàm không trơn phổ biến nhất trong Học máy:", GOLD, 21),
            ("• |x| (Lasso): ∂|0| = [−1, 1] chứa 0 ⇒ x* = 0 là cực tiểu toàn cục ✓!", CYAN, 20),
            ("• ReLU max(0, x): ∂ReLU(0) = [0, 1] (mọi x ≤ 0 đều đạt min = 0).", LAVENDER, 20),
            ("• Bài tập 3: Liên hợp của |x| chính là hàm chỉ thị trên [−1, 1]!", MINT, 20),
        ], y=-4.95, h=2.70, accent=LAVENDER)

        def pt3(x, y):
            return O + np.array([x * 1.15, (y - 1.0) * 1.25, 0.0])

        ax_x3 = Arrow(pt3(-2.1, 0), pt3(2.1, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y3 = Arrow(pt3(0, -0.5), pt3(0, 2.8), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs3 = np.linspace(-1.95, 1.95, 95)
        abs_c = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt3(x, abs(x)) for x in xs3])
        relu_c = VMobject(color=LAVENDER, stroke_width=3.8).set_points_smoothly([pt3(x, max(0.0, x)) for x in xs3])
        l_abs = Text("|x| (∂=[−1,1])", font=SANS, font_size=17, color=CYAN).move_to(pt3(-1.35, 1.95))
        l_rel = Text("ReLU (∂=[0,1])", font=SANS, font_size=17, color=LAVENDER).move_to(pt3(1.45, 0.45))
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(ax_x3), FadeIn(ax_y3), FadeIn(abs_c), FadeIn(relu_c), FadeIn(l_abs), FadeIn(l_rel), run_time=1.8)

        g3_tr = ValueTracker(-1.0)

        def make_abs_fan():
            g = g3_tr.get_value()
            in_relu = g >= -1e-4
            col = GOLD if abs(g) < 0.06 else (LAVENDER if in_relu else CYAN)
            ln = Line(pt3(-1.8, -1.8 * g), pt3(1.8, 1.8 * g), color=col, stroke_width=3.6)
            d0 = Dot(pt3(0, 0), radius=0.095, color=GOLD)
            st = "0 ∈ cả hai ⇒ cực tiểu ✓" if abs(g) < 0.06 else ("Thuộc ∂|0| & ∂ReLU(0)" if in_relu else "Chỉ thuộc ∂|0| = [−1,1]")
            read = Text(f"Độ dốc g = {g:+.2f}  |  {st}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(ln, d0, read)

        f3_obj = always_redraw(make_abs_fan)
        self.add(f3_obj)
        self.play(g3_tr.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.wait(3.0)
        self.play(g3_tr.animate.set_value(0.0), run_time=10.5, rate_func=smooth)
        self.wait(5.0)
        self.remove(f3_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x3, ax_y3, abs_c, relu_c, l_abs, l_rel)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Exercise 5 — Jensen Inequality on -ln(x) -> AM-GM!
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bài tập 5: Bất đẳng thức Jensen trên −ln(x) sinh ra AM ≥ GM!", color=MINT, size=21, y=4.05)
        card4 = badge_box([
            ("Chứng minh AM–GM chỉ trong 2 dòng bằng Jensen (f(x) = −ln x lồi):", GOLD, 20),
            ("• −ln((x₁+x₂)/2)  ≤  ½(−ln x₁) + ½(−ln x₂) = −ln √(x₁x₂).", CYAN, 20),
            ("• Đổi dấu và lấy hàm mũ:  (x₁ + x₂)/2  ≥  √(x₁ x₂)  ✓!", MINT, 20),
            ("• Tương tự, Jensen sinh ra Hölder, Young và phân kỳ KL ≥ 0!", PINK, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        def pt4(x, y):
            return O + np.array([(x - 2.35) * 1.15, (y + 0.15) * 1.35, 0.0])

        ax_x4 = Arrow(pt4(0.0, 0), pt4(4.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y4 = Arrow(pt4(0.0, -1.7), pt4(0.0, 1.8), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs4 = np.linspace(0.22, 4.45, 100)
        nln_c = VMobject(color=MINT, stroke_width=4.2).set_points_smoothly([pt4(x, -math.log(x)) for x in xs4])
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(ax_x4), FadeIn(ax_y4), FadeIn(nln_c), run_time=1.8)

        x4_tr = ValueTracker(0.45)

        def make_amgm_probe():
            x1 = x4_tr.get_value()
            x2 = 4.20
            am = 0.5 * (x1 + x2)
            gm = math.sqrt(x1 * x2)
            y1, y2 = -math.log(x1), -math.log(x2)
            ym_crv = -math.log(am)
            ym_chd = 0.5 * (y1 + y2)  # = -ln(gm)
            chd = Line(pt4(x1, y1), pt4(x2, y2), color=GOLD, stroke_width=3.0)
            vbar = Line(pt4(am, ym_crv), pt4(am, ym_chd), color=PINK, stroke_width=4.5)
            d1 = Dot(pt4(x1, y1), radius=0.085, color=CYAN)
            d2 = Dot(pt4(x2, y2), radius=0.085, color=CYAN)
            dm = Dot(pt4(am, ym_crv), radius=0.095, color=MINT)
            dc = Dot(pt4(am, ym_chd), radius=0.095, color=GOLD)
            read = Text(f"x₁={x1:.2f}, x₂={x2:.2f}  |  AM={am:.2f} ≥ GM={gm:.2f}  (Jensen ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(chd, vbar, d1, d2, dm, dc, read)

        am_obj = always_redraw(make_amgm_probe)
        self.add(am_obj)
        self.play(x4_tr.animate.set_value(3.95), run_time=16.0, rate_func=smooth)
        self.play(x4_tr.animate.set_value(0.55), run_time=13.5, rate_func=smooth)
        self.wait(5.0)
        self.remove(am_obj)
        self.play(FadeOut(Group(cap4, card4, ax_x4, ax_y4, nln_c)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): 5 Pillars of Chapter 03 Practical Exercises
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tổng kết · 5 Trụ cột Thực hành Chương 03", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("1. Kiểm tra lồi:  Định nghĩa · Hessian ⪰ 0 · Quy tắc hợp thành DCP.", CYAN, 20),
            ("2. Hàm liên hợp:  f*(y) = sup_x (yᵀx − f(x))  &  f** = f.", GOLD, 20),
            ("3. Dưới vi phân:  ∂f(x) thay gradient tại điểm gấp khúc (Lasso, SVM).", LAVENDER, 20),
            ("4. Điều kiện tối ưu:  x* là cực tiểu toàn cục ⇔ 0 ∈ ∂f(x*)!", MINT, 20),
            ("5. Jensen & Phối cảnh:  AM–GM, Hölder, KL ≥ 0, Huber & −log det(X)!", PINK, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
