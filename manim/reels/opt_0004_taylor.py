"""Manim 3D-neon reel (>= 3 min): Taylor Series & Newton Steps.
Lesson: 00-01-04 Taylor Series (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-01-04 ────────────────────────────────
# f(x) = e^x - 2x, true minimum x* = ln(2)
X_STAR = math.log(2.0)
F_STAR = math.exp(X_STAR) - 2.0 * X_STAR
assert abs(X_STAR - 0.69314718) < 1e-6
assert abs(F_STAR - 0.61370564) < 1e-6

# Newton steps from x0 = 0
X0 = 0.0
F0 = math.exp(X0) - 2.0 * X0          # 1.0
X1 = X0 - (math.exp(X0) - 2.0) / math.exp(X0)  # 1.0
F1 = math.exp(X1) - 2.0 * X1          # e - 2 ~ 0.71828
X2 = X1 - (math.exp(X1) - 2.0) / math.exp(X1)  # 2/e ~ 0.73576
F2 = math.exp(X2) - 2.0 * X2          # ~ 0.61551
X3 = X2 - (math.exp(X2) - 2.0) / math.exp(X2)  # ~ 0.69404
F3 = math.exp(X3) - 2.0 * X3          # ~ 0.61371
assert abs(X1 - 1.0) < 1e-9
assert abs(X2 - 2.0 / math.e) < 1e-9
assert abs(F2 - F_STAR) < 0.002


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


class OptTaylor(Scene):
    def construct(self):
        stars = make_starfield(90, seed=104)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Opening Hook + Maclaurin Polynomials Wrapping sin(x)
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · GIẢI TÍCH NỀN TẢNG CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Chuỗi Taylor", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("& Động cơ Bước Newton", size=46, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Đa thức Taylor ôm sát hàm phức tạp quanh tâm a = 0", color=SKY, size=27, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        def pt1(x, y):
            return np.array([x * 0.72, 0.35 + y * 1.15, 0.0])

        xs1 = np.linspace(-3.6, 3.6, 150)
        sin_pts = [pt1(x, math.sin(x)) for x in xs1]
        sin_glow = VMobject(color=CYAN, stroke_width=10, stroke_opacity=0.20).set_points_smoothly(sin_pts)
        sin_cur = VMobject(color=WHITE, stroke_width=3.6).set_points_smoothly(sin_pts)
        ax1 = Line(pt1(-3.7, 0), pt1(3.7, 0), color=WHITE, stroke_width=1.4, stroke_opacity=0.35)
        self.play(Create(ax1), Create(sin_glow), Create(sin_cur), run_time=1.6)

        card1 = badge_box([
            ("Khai triển Maclaurin cho sin(x) quanh a = 0:", GOLD, 23),
            ("• Bậc 1:  T₁(x) = x  (tiếp tuyến, chỉ đúng rất gần 0)", CORAL, 21),
            ("• Bậc 3:  T₃(x) = x − x³/6  (bắt đầu uốn cong khớp sóng)", GOLD, 21),
            ("• Bậc 5–7: ôm khít cả chu kỳ [−π, π]!", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1, shift=UP * 0.15), run_time=1.3)

        def taylor_sin(x, deg):
            s = 0.0
            for k in range((deg - 1) // 2 + 1):
                p = 2 * k + 1
                s += ((-1)**k) * (x**p) / math.factorial(p)
            return s

        prev_poly = None
        prev_lbl = None
        for deg, col, txt in [
            (1, CORAL, "Bậc 1:  T₁(x) = x"),
            (3, GOLD,  "Bậc 3:  T₃(x) = x − x³/3!"),
            (5, TEAL,  "Bậc 5:  T₅(x) = x − x³/3! + x⁵/5!"),
            (7, MINT,  "Bậc 7:  T₇(x) ôm sát trên cả [−π, π]!"),
        ]:
            pts = [pt1(x, max(-2.2, min(2.2, taylor_sin(x, deg)))) for x in xs1]
            poly = VMobject(color=col, stroke_width=3.8).set_points_smoothly(pts)
            lbl = Text(txt, font=SANS, font_size=22, color=col).move_to([0, -2.92, 0])
            if prev_poly is None:
                self.play(Create(poly), FadeIn(lbl), run_time=2.5)
            else:
                self.play(Transform(prev_poly, poly), Transform(prev_lbl, lbl), run_time=2.8)
            if prev_poly is None:
                prev_poly, prev_lbl = poly, lbl
            self.wait(6.5)

        self.play(FadeOut(Group(cap1, ax1, sin_glow, sin_cur, prev_poly, prev_lbl, card1)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Lesson Example f(x) = e^x - 2x — Taylor 1 vs Taylor 2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Ví dụ bài học: f(x) = eˣ − 2x tại x₀ = 0", color=CYAN, size=27, y=4.05)
        self.play(FadeIn(cap2), run_time=1.0)

        # Map x in [-0.7, 1.7], y in [0.0, 2.2] into stage
        def pt2(x, y):
            sx = -2.4 + ((x + 0.7) / 2.4) * 4.8
            sy = -2.1 + (y / 2.2) * 4.6
            return np.array([sx, sy, 0.0])

        xs2 = np.linspace(-0.65, 1.58, 120)
        f_pts = [pt2(x, math.exp(x) - 2.0 * x) for x in xs2]
        f_glow = VMobject(color=CYAN, stroke_width=10, stroke_opacity=0.22).set_points_smoothly(f_pts)
        f_cur = VMobject(color=WHITE, stroke_width=3.8).set_points_smoothly(f_pts)
        ax2_x = Line(pt2(-0.7, 0), pt2(1.7, 0), color=WHITE, stroke_width=1.4, stroke_opacity=0.35)
        ax2_y = Line(pt2(0, 0), pt2(0, 2.15), color=WHITE, stroke_width=1.4, stroke_opacity=0.35)
        star_dot = Dot(pt2(X_STAR, F_STAR), radius=0.11, color=MINT)
        star_lbl = Text("x* = ln 2 ≈ 0.693", font=SANS, font_size=19, color=MINT).move_to(pt2(X_STAR + 0.05, F_STAR - 0.25))

        self.play(Create(ax2_x), Create(ax2_y), Create(f_glow), Create(f_cur), FadeIn(star_dot), FadeIn(star_lbl), run_time=2.0)

        # Tangent T1(x) = 1 - x at x0 = 0
        t1_pts = [pt2(x, max(0.0, min(2.15, 1.0 - x))) for x in xs2 if 0.0 <= 1.0 - x <= 2.15]
        t1_line = VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly(t1_pts)
        # Quadratic q0(x) = 1 - x + 0.5 x^2
        q0_pts = [pt2(x, 1.0 - x + 0.5 * x * x) for x in xs2]
        q0_cur = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(q0_pts)
        p0_dot = Dot(pt2(0.0, 1.0), radius=0.11, color=GOLD)

        card2 = badge_box([
            ("Tại x₀ = 0:  f(0) = 1,  f'(0) = −1,  f''(0) = 1", GOLD, 23),
            ("• Bậc 1 (đỏ):  T₁(x) = 1 − x  (rơi mãi xuống −∞!).", CORAL, 21),
            ("• Bậc 2 (vàng): q₀(x) = 1 − x + ½x²  (parabol có đáy!).", GOLD, 21),
            ("• Đáy của q₀(x):  q₀'(x) = −1 + x = 0 ⇒ x₁ = 1!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(FadeIn(p0_dot), Create(t1_line), FadeIn(card2, shift=UP * 0.15), run_time=2.0)
        self.wait(7.0)
        self.play(Create(q0_cur), run_time=2.5)
        self.wait(6.0)

        # Drop vertical line from q0 minimum (1, 0.5) up to f(1) = 0.7183
        min_q0 = Dot(pt2(1.0, 0.5), radius=0.10, color=GOLD)
        dash1 = DashedLine(pt2(1.0, 0.5), pt2(1.0, F1), color=GOLD, stroke_width=2.4)
        p1_dot = Dot(pt2(1.0, F1), radius=0.11, color=PINK)
        lbl_x1 = Text("Bước Newton 1: x₁ = 1.0 → f(x₁) = 0.7183", font=SANS, font_size=22, color=GOLD).move_to([0, -2.92, 0])

        self.play(FadeIn(min_q0), Create(dash1), FadeIn(p1_dot), FadeIn(lbl_x1), run_time=2.2)
        self.wait(14.5)

        self.play(FadeOut(Group(t1_line, q0_cur, min_q0, dash1, lbl_x1, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Newton Step 2 & Step 3 — Quadratic Convergence!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Bước Newton 2 & 3: Hội tụ bậc hai siêu tốc!", color=PINK, size=27, y=4.05)
        self.play(Transform(cap2, cap3), run_time=1.0)

        # q1(x) around x1 = 1
        fp1 = math.exp(1.0) - 2.0
        fpp1 = math.exp(1.0)
        q1_pts = [pt2(x, min(2.15, F1 + fp1 * (x - 1.0) + 0.5 * fpp1 * (x - 1.0)**2)) for x in xs2]
        q1_cur = VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(q1_pts)
        q1_min_y = F1 + fp1 * (X2 - 1.0) + 0.5 * fpp1 * (X2 - 1.0)**2
        dash2 = DashedLine(pt2(X2, q1_min_y), pt2(X2, F2), color=PINK, stroke_width=2.4)
        p2_dot = Dot(pt2(X2, F2), radius=0.11, color=CYAN)
        lbl_x2 = Text(f"x₂ = 2/e ≈ {X2:.4f}  |  f(x₂) ≈ {F2:.4f} (sai số < 0.002!)", font=SANS, font_size=21, color=PINK).move_to([0, -2.92, 0])

        card3 = badge_box([
            ("Tại x₁ = 1:  f'(1) = e−2 ≈ 0.7183,  f''(1) = e ≈ 2.7183", PINK, 22),
            ("• Bước 2:  x₂ = 1 − (e−2)/e = 2/e ≈ 0.7358", WHITE, 21),
            ("• Sai số mục tiêu:  f(x₂) − f(x*) ≈ 0.0018  (sau 2 bước!)", MINT, 21),
            ("• Bước 3:  x₃ ≈ 0.6940 → f(x₃) ≈ 0.613707 (khớp 5 chữ số!)", CYAN, 21),
        ], y=-4.85, h=2.65, accent=PINK)

        self.play(Create(q1_cur), FadeIn(card3, shift=UP * 0.15), run_time=2.5)
        self.wait(6.0)
        self.play(Create(dash2), FadeIn(p2_dot), FadeIn(lbl_x2), run_time=2.2)
        self.wait(9.0)

        p3_dot = Dot(pt2(X3, F3), radius=0.12, color=MINT)
        lbl_x3 = Text(f"Bước 3:  x₃ ≈ {X3:.4f}  ≈  x* = ln 2!", font=SANS, font_size=22, color=MINT).move_to([0, -2.92, 0])
        self.play(FadeIn(p3_dot), Transform(lbl_x2, lbl_x3), run_time=2.0)
        self.wait(14.5)

        self.play(
            FadeOut(Group(cap2, ax2_x, ax2_y, f_glow, f_cur, star_dot, star_lbl, p0_dot, p1_dot, p2_dot, p3_dot, q1_cur, dash2, lbl_x2, card3)),
            run_time=1.2,
        )

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~36s): L-Smooth Quadratic Upper Bound (GD vs Newton)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Parabol bao trên (L-smooth) & Gradient Descent", color=GOLD, size=26, y=4.05)
        self.play(FadeIn(cap4), run_time=1.0)

        # Animate L varying from 1.2 to 5.0 showing quadratic upper bound tightening/loosening
        L_tr = ValueTracker(4.5)

        def make_ub():
            Lv = L_tr.get_value()
            x0 = 0.0
            pts_f = [pt2(x, math.exp(x) - 2.0 * x) for x in xs2]
            pts_u = [pt2(x, min(2.15, 1.0 - x + 0.5 * Lv * x * x)) for x in xs2]
            cf = VMobject(color=WHITE, stroke_width=3.5).set_points_smoothly(pts_f)
            cu = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts_u)
            x_next = 1.0 / Lv
            y_min = 1.0 - x_next + 0.5 * Lv * x_next * x_next
            dot_min = Dot(pt2(x_next, y_min), radius=0.10, color=GOLD)
            dot_f = Dot(pt2(x_next, math.exp(x_next) - 2.0 * x_next), radius=0.10, color=MINT)
            lbl = Text(f"L = {Lv:.2f}  ⇒  η = 1/L = {1.0/Lv:.2f}  ⇒  x_mới = {x_next:.2f}", font=SANS, font_size=22, color=GOLD).move_to([0, -2.92, 0])
            return VGroup(cf, cu, dot_min, dot_f, lbl)

        ub_dyn = always_redraw(make_ub)
        card4 = badge_box([
            ("Liên kết Taylor bậc 1 + phạt bậc 2 = Gradient Descent!", GOLD, 22),
            ("• Bát bao trên:  Q_L(x) = f(x₀) + f'(x₀)d + (L/2)d² ≥ f(x).", WHITE, 21),
            ("• Cực tiểu hóa Q_L cho ngay bước GD:  d = −(1/L) f'(x₀).", TEAL, 21),
            ("• Thay L bằng Hessian f''(x₀) ⇒ thu ngay bước Newton!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.add(ub_dyn)
        self.play(FadeIn(card4, shift=UP * 0.15), run_time=1.3)
        self.wait(3.0)
        self.play(L_tr.animate.set_value(1.8), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(L_tr.animate.set_value(3.2), run_time=7.0, rate_func=smooth)
        self.wait(6.0)

        self.remove(ub_dyn)
        self.play(FadeOut(Group(cap4, stage, card4)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~26s): Closing Summary
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tổng kết · Chuỗi Taylor trong Tối ưu hóa", color=MINT, size=29, y=3.85)
        summary = badge_box([
            ("1. Taylor bậc 1:  f(x₀+d) ≈ f(x₀) + ∇f(x₀)ᵀ d", CORAL, 22),
            ("2. Thêm phạt (1/2η)‖d‖²  ⇒  Gradient Descent", GOLD, 22),
            ("3. Taylor bậc 2:  + ½ dᵀ ∇²f(x₀) d  ⇒  Phương pháp Newton", PINK, 22),
            ("4. Phần dư bị chặn bởi L  ⇒  Bát parabol bao trên L-smooth", TEAL, 22),
            ("5. Tại ∇f(x*) = 0:  Hessian ∇²f(x*) quyết định cực trị/yên ngựa", CYAN, 22),
        ], y=-0.35, w=8.2, h=5.4, accent=MINT)
        footer = Text("Tự học Tối ưu hóa cho Khoa học Dữ liệu · Chương 0", font=SERIF, font_size=24, color=CYAN).move_to([0, -5.25, 0])

        self.play(FadeIn(cap5), FadeIn(summary, shift=UP * 0.2), FadeIn(footer), run_time=2.0)
        self.wait(26.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary, footer)), run_time=1.5)
