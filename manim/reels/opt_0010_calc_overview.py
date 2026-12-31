"""Manim 3D-neon reel (>= 3 min): Calculus Overview — Gradient Descent, Lipschitz Step & Taylor.
Lesson: 00-01 Calculus (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-01 Calculus ──────────────────────────
def f_calc(x):
    return x ** 2 - 4.0 * x + 5.0


def df_calc(x):
    return 2.0 * x - 4.0


L_CONST = 2.0
ETA_STD = 0.25
ETA_OPT = 1.0 / L_CONST  # 0.5 -> 1-step jump to x*=2!
assert abs(f_calc(0.0) - 5.0) < 1e-12
assert abs(df_calc(0.0) - (-4.0)) < 1e-12
x1 = 0.0 - ETA_STD * df_calc(0.0)
x2 = x1 - ETA_STD * df_calc(x1)
assert abs(x1 - 1.0) < 1e-12 and abs(f_calc(x1) - 2.0) < 1e-12
assert abs(x2 - 1.5) < 1e-12 and abs(f_calc(x2) - 1.25) < 1e-12
assert abs((0.0 - ETA_OPT * df_calc(0.0)) - 2.0) < 1e-12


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


class OptCalcOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=101)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): Local Slope & Curvature (Tangent vs Taylor Quadratic)
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · 00-01 TỔNG QUAN GIẢI TÍCH", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Giải Tích Đa Biến", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Độ Dốc, Độ Cong & Bước Nhảy", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Đọc độ dốc cục bộ trong sương mù bằng Taylor bậc 1 & 2", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Giải tích biến thông tin cục bộ thành bước đi tối ưu:", GOLD, 23),
            ("• Tiếp tuyến (Taylor bậc 1): nền tảng Gradient Descent.", CYAN, 21),
            ("• Parabol tiếp xúc (Taylor bậc 2): nền tảng Newton.", PINK, 21),
            ("• Hằng số Lipschitz L kiểm soát độ cong tối đa của ∇f.", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=1.8)

        def f_wave(x):
            return 0.28 * (x ** 2) + 0.55 * math.sin(1.4 * x) + 1.2

        def df_wave(x):
            return 0.56 * x + 0.77 * math.cos(1.4 * x)

        def d2f_wave(x):
            return 0.56 - 1.078 * math.sin(1.4 * x)

        def pt1(x, y):
            return np.array([x * 0.85, -1.65 + y * 0.95, 0.0])

        xs1 = np.linspace(-2.7, 2.7, 110)
        wave_curve = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt1(x, f_wave(x)) for x in xs1])
        ax1 = Line(pt1(-2.8, 0), pt1(2.8, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.5)
        self.play(Create(ax1), Create(wave_curve), run_time=2.0)

        x0_tr = ValueTracker(-2.0)

        def make_taylor_probe():
            x0 = x0_tr.get_value()
            y0, g0, h0 = f_wave(x0), df_wave(x0), d2f_wave(x0)
            p0 = pt1(x0, y0)
            # 1st-order tangent line
            t1_pts = [pt1(x0 + d, y0 + g0 * d) for d in (-0.9, 0.9)]
            tan_l = Line(t1_pts[0], t1_pts[1], color=GOLD, stroke_width=3.2)
            # 2nd-order Taylor parabola
            ds = np.linspace(-0.95, 0.95, 35)
            t2_pts = [pt1(x0 + d, y0 + g0 * d + 0.5 * h0 * d * d) for d in ds]
            quad_c = VMobject(color=PINK, stroke_width=3.2).set_points_smoothly(t2_pts)
            dot = Dot(p0, radius=0.11, color=WHITE)
            fog = Circle(radius=0.85, color=SKY, fill_color=SKY, fill_opacity=0.08, stroke_width=1.6, stroke_opacity=0.45).move_to(p0)
            lbl = Text(f"x = {x0:+.2f}  ·  f'(x) = {g0:+.2f}  ·  f''(x) = {h0:+.2f}", font=SANS, font_size=20, color=GOLD).move_to([0, 3.00, 0])
            return VGroup(fog, quad_c, tan_l, dot, lbl)

        tp_dyn = always_redraw(make_taylor_probe)
        self.add(tp_dyn)
        self.play(x0_tr.animate.set_value(2.0), run_time=15.0, rate_func=smooth)
        self.play(x0_tr.animate.set_value(-0.55), run_time=12.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(tp_dyn)
        self.play(FadeOut(Group(cap1, card1, ax1, wave_curve)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~45s): Worked Example — GD on f(x) = x² − 4x + 5, η = 0.25
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Hạ dốc trên f(x) = x² − 4x + 5 (η = 0.25)", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Ví dụ bài học: x₀ = 0, f(0) = 5, f'(0) = −4, η = 0.25", GOLD, 23),
            ("• Bước 1: x₁ = 0 − 0.25(−4) = 1.00  ⇒  f(1) = 2.00.", CYAN, 21),
            ("• Bước 2: x₂ = 1 − 0.25(−2) = 1.50  ⇒  f(1.5) = 1.25.", MINT, 21),
            ("• Đáy thật x* = 2, f(2) = 1: sai số giảm 4 lần mỗi bước!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x, y):
            # x in [-0.6, 4.6] -> [-2.4, 2.4]; y in [0, 6.2] -> [-2.0, 2.35]
            px = -2.4 + (x + 0.6) / 5.2 * 4.8
            py = -2.0 + (y / 6.2) * 4.35
            return np.array([px, py, 0.0])

        ax2_h = Line(pt2(-0.5, 0), pt2(4.5, 0), color=WHITE, stroke_opacity=0.28, stroke_width=1.6)
        ax2_v = Line(pt2(0, 0), pt2(0, 6.0), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ticks2 = VGroup()
        for xv in (0, 1, 2, 3, 4):
            p0 = pt2(xv, 0)
            ticks2.add(Line(p0 + DOWN * 0.06, p0 + UP * 0.06, color=WHITE, stroke_opacity=0.45))
            ticks2.add(Text(str(xv), font=SANS, font_size=17, color=WHITE).next_to(p0, DOWN, buff=0.09))
        xs2 = np.linspace(-0.25, 4.25, 90)
        parab = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt2(x, f_calc(x)) for x in xs2])
        min_dot = Dot(pt2(2.0, 1.0), radius=0.11, color=MINT)
        min_lbl = Text("Đáy x* = 2, f = 1", font=SANS, font_size=18, color=MINT).next_to(min_dot, DOWN, buff=0.14)
        self.play(Create(ax2_h), Create(ax2_v), FadeIn(ticks2), Create(parab), FadeIn(min_dot), FadeIn(min_lbl), run_time=2.2)

        gd_pts = [0.0, 1.0, 1.5, 1.75, 1.875, 1.9375, 2.0]
        trail = VGroup()
        cur_dot = Dot(pt2(0.0, 5.0), radius=0.12, color=GOLD)
        status2 = Text("x₀ = 0.00  ·  f(0) = 5.00  ·  f'(0) = −4.00", font=SANS, font_size=20, color=GOLD).move_to([0, 3.00, 0])
        self.play(FadeIn(cur_dot, scale=1.3), FadeIn(status2), run_time=1.5)
        self.wait(2.5)

        for idx in range(len(gd_pts) - 1):
            xa, xb = gd_pts[idx], gd_pts[idx + 1]
            pa, pb = pt2(xa, f_calc(xa)), pt2(xb, f_calc(xb))
            arc = CurvedArrow(pa, pb, angle=0.35, color=PINK, stroke_width=3.2)
            mark = Dot(pb, radius=0.09, color=MINT if idx >= 3 else GOLD)
            new_st = Text(
                f"Bước {idx+1}: x = {xb:.3f}  ·  f(x) = {f_calc(xb):.3f}  ·  f'(x) = {df_calc(xb):.2f}",
                font=SANS, font_size=20, color=MINT if idx >= 3 else GOLD,
            ).move_to([0, 3.00, 0])
            if new_st.width > 5.5:
                new_st.scale_to_fit_width(5.5)
            rt = 3.2 if idx < 3 else 2.2
            self.play(Create(arc), cur_dot.animate.move_to(pb), Transform(status2, new_st), FadeIn(mark), run_time=rt)
            trail.add(arc, mark)
            self.wait(3.0 if idx < 2 else 1.8)

        self.wait(3.5)
        self.play(FadeOut(Group(cap2, card2, cur_dot, status2, trail)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Lipschitz L = 2 Step-Size Regimes & Descent Lemma
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Hằng số Lipschitz L = 2 & Cận bước η ≤ 1/L", color=PINK, size=24, y=4.05)
        card3 = badge_box([
            ("Bổ đề giảm (Descent Lemma): chọn bước học η thế nào?", GOLD, 23),
            ("• η = 1/L = 0.5: nhảy thẳng từ x₀ = 0 → x₁ = 2 trong 1 bước!", MINT, 21),
            ("• 0 < η < 2/L = 1: hội tụ dần về x* = 2.", CYAN, 21),
            ("• η = 1.08 > 2/L: vượt đáy và phân kỳ nổ tung!", CORAL, 21),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Case A: Optimal 1-step jump η = 1/L = 0.5
        st3 = Text("Trường hợp 1: η = 1/L = 0.5  →  Nhảy trúng đáy sau 1 bước!", font=SANS, font_size=20, color=MINT).move_to([0, 3.00, 0])
        if st3.width > 5.5:
            st3.scale_to_fit_width(5.5)
        # Draw quadratic upper bound (Descent Lemma) at x=0: f(0) + f'(0)y + (L/2)y^2 = 5 - 4y + y^2 = f(y)
        dot_opt = Dot(pt2(0.0, 5.0), radius=0.13, color=MINT)
        jump_opt = CurvedArrow(pt2(0.0, 5.0), pt2(2.0, 1.0), angle=0.35, color=MINT, stroke_width=4.5)
        self.play(FadeIn(st3), FadeIn(dot_opt), run_time=1.5)
        self.wait(2.5)
        self.play(Create(jump_opt), dot_opt.animate.move_to(pt2(2.0, 1.0)), run_time=4.0)
        hit3 = Circle(radius=0.25, color=MINT, stroke_width=3.5).move_to(pt2(2.0, 1.0))
        self.play(Create(hit3), run_time=1.2)
        self.wait(5.5)

        # Case B: Too large η = 1.08 > 2/L = 1.0 -> divergence!
        self.play(FadeOut(Group(dot_opt, jump_opt, hit3)), run_time=0.8)
        st3b = Text("Trường hợp 2: η = 1.08 > 2/L  →  Dao động phân kỳ!", font=SANS, font_size=20, color=CORAL).move_to([0, 3.00, 0])
        if st3b.width > 5.5:
            st3b.scale_to_fit_width(5.5)
        self.play(Transform(st3, st3b), run_time=1.0)

        div_xs = [0.6]
        for _ in range(4):
            div_xs.append(div_xs[-1] - 1.08 * df_calc(div_xs[-1]))
        div_dot = Dot(pt2(div_xs[0], f_calc(div_xs[0])), radius=0.12, color=CORAL)
        div_lines = VGroup()
        self.play(FadeIn(div_dot), run_time=1.0)
        for i in range(len(div_xs) - 1):
            xa, xb = div_xs[i], div_xs[i + 1]
            pa = pt2(xa, min(5.9, f_calc(xa)))
            pb = pt2(np.clip(xb, -0.45, 4.45), min(5.9, f_calc(np.clip(xb, -0.45, 4.45))))
            seg = Arrow(pa, pb, buff=0.05, color=CORAL, stroke_width=3.6)
            self.play(Create(seg), div_dot.animate.move_to(pb), run_time=3.2)
            div_lines.add(seg)
            self.wait(1.8)
        self.wait(4.5)

        self.play(FadeOut(Group(cap3, card3, ax2_h, ax2_v, ticks2, parab, min_dot, min_lbl, st3, div_dot, div_lines)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 2D Contour Lines, Gradient ⊥ Level Sets & Directional Deriv
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Gradient ∇f trực giao đường mức & Đạo hàm hướng", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Trong không gian nhiều biến f(x₁, x₂):", GOLD, 23),
            ("• Đạo hàm theo hướng u:  D_u f(x) = ∇f(x)ᵀu = ‖∇f‖ cos θ.", CYAN, 21),
            ("• θ = 0° (cùng ∇f): tăng nhanh nhất; θ = 90°: dọc đường mức.", MINT, 21),
            ("• θ = 180° (hướng −∇f): hướng giảm nhanh nhất của GD!", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        c4 = np.array([0.0, 0.25, 0.0])
        contours = VGroup()
        for r in (0.6, 1.15, 1.7, 2.25):
            contours.add(Ellipse(width=r * 2.1, height=r * 1.45, color=TEAL, stroke_width=2.0, stroke_opacity=0.55).move_to(c4))
        p_pt = c4 + np.array([1.15, 0.65, 0.0])
        grad_dir = np.array([1.15 / (2.1 ** 2), 0.65 / (1.45 ** 2), 0.0])
        grad_dir = grad_dir / np.linalg.norm(grad_dir)
        grad_arr = Arrow(p_pt, p_pt + grad_dir * 1.15, buff=0, color=GOLD, stroke_width=5.2)
        grad_lbl = Text("∇f", font=SANS, font_size=22, color=GOLD).next_to(p_pt + grad_dir * 1.15, UP + RIGHT, buff=0.06)
        neg_arr = Arrow(p_pt, p_pt - grad_dir * 1.15, buff=0, color=PINK, stroke_width=4.6)
        neg_lbl = Text("−∇f", font=SANS, font_size=21, color=PINK).next_to(p_pt - grad_dir * 1.15, DOWN + LEFT, buff=0.06)
        self.play(Create(contours), GrowArrow(grad_arr), FadeIn(grad_lbl), GrowArrow(neg_arr), FadeIn(neg_lbl), run_time=2.5)

        th_tr = ValueTracker(0.0)
        g_ang = math.atan2(grad_dir[1], grad_dir[0])

        def make_dir_probe():
            th = th_tr.get_value()
            ang = g_ang + th
            u_vec = np.array([math.cos(ang), math.sin(ang), 0.0])
            cos_v = math.cos(th)
            col_u = MINT if cos_v > 0.2 else (PINK if cos_v < -0.2 else SKY)
            u_arr = Arrow(p_pt, p_pt + u_vec * 1.05, buff=0, color=col_u, stroke_width=5.0)
            deg = int(round(math.degrees(th))) % 360
            msg = f"Góc θ = {deg}°  ·  D_u f / ‖∇f‖ = cos θ = {cos_v:+.2f}"
            lbl = Text(msg, font=SANS, font_size=21, color=col_u).move_to([0, 3.00, 0])
            return VGroup(u_arr, lbl)

        dir_dyn = always_redraw(make_dir_probe)
        self.add(dir_dyn)
        self.play(th_tr.animate.set_value(math.pi / 2), run_time=6.5, rate_func=smooth)
        self.wait(3.5)
        self.play(th_tr.animate.set_value(math.pi), run_time=6.5, rate_func=smooth)
        self.wait(5.0)
        self.play(th_tr.animate.set_value(2 * math.pi), run_time=8.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(dir_dyn)
        self.play(FadeOut(Group(cap4, card4, contours, grad_arr, grad_lbl, neg_arr, neg_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 00-01 Giải tích cho Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Liên tục & Lipschitz L đảm bảo hàm mượt, không nhảy vọt.", CYAN, 22),
            ("2. Bổ đề giảm cho cận bước an toàn η ≤ 1/L (η = 0.5 về đáy 1 bước).", GOLD, 22),
            ("3. Gradient ∇f luôn vuông góc đường mức; −∇f giảm nhanh nhất.", MINT, 22),
            ("4. Taylor bậc 1 sinh Gradient Descent; bậc 2 sinh phương pháp Newton.", PINK, 21),
            ("• Bài học 00-01 Giải tích · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
