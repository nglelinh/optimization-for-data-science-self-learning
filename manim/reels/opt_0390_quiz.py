"""Manim 3D-neon reel (>= 3 min): Chapter 03 Quiz — 4 Checkpoints & 3 Classic Trap Functions.
Lesson: 03-09 Bai tap trac nghiem - Ham loi (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-09 ───────────────────────────────────
# Trap 1: f(x) = -sqrt(x) on x > 0 -> f'(x) = -1/(2*sqrt(x)), f''(x) = +1/(4*x^(3/2)) > 0 (strictly convex!)
assert 1.0 / (4.0 * (1.0 ** 1.5)) == 0.25 > 0.0
# Trap 2: g(x1, x2) = x1 * x2 -> Hessian [[0, 1], [1, 0]], eigenvalues +1 and -1 (saddle!)
eig_g = np.linalg.eigvalsh(np.array([[0.0, 1.0], [1.0, 0.0]]))
assert np.allclose(eig_g, [-1.0, 1.0])
# Trap 3: h(x, y) = x^2 / y on y > 0 -> Hessian = (2/y^3) * [y, -x]^T [y, -x] >= 0 (convex!)
H_qol = lambda x, y: (2.0 / (y ** 3)) * np.array([[y * y, -x * y], [-x * y, x * x]])
assert np.all(np.linalg.eigvalsh(H_qol(1.5, 2.0)) >= -1e-12)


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


class OptCh03Quiz(Scene):
    def construct(self):
        stars = make_starfield(90, seed=390)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · ÔN TẬP TRẮC NGHIỆM HÀM LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Giải Mã 3 Hàm Bẫy Kinh Điển", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("−√x · x₁x₂ · x²/y & 4 Chốt Quiz", size=37, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Checkpoint 1 — Convexity Hierarchy (4 Nested Classes)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Chốt 1: Lồi mạnh ⇒ Lồi chặt ⇒ Lồi ⇒ Giả lồi (chiều ngược SAI!)", color=CYAN, size=21, y=4.05)
        card1 = badge_box([
            ("Phân cấp 4 tầng hàm lồi (đừng nhầm chiều ngược lại!):", GOLD, 21),
            ("• x²: Lồi mạnh (f'' = 2 ≥ m > 0) — bát cong đều.", MINT, 20),
            ("• eˣ: Lồi chặt (f'' = eˣ > 0) nhưng KHÔNG lồi mạnh (f'' → 0 khi x → −∞).", CYAN, 19),
            ("• |x|: Lồi (nhưng có đoạn thẳng); x³: Giả lồi (nhưng KHÔNG lồi!).", PINK, 20),
        ], y=-4.95, h=2.70, accent=CYAN)

        def pt1(x, y):
            return O + np.array([x * 1.15, (y - 1.1) * 1.05, 0.0])

        ax_x1 = Arrow(pt1(-2.2, 0), pt1(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y1 = Arrow(pt1(0, -1.5), pt1(0, 3.4), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(cap1), FadeIn(card1), FadeIn(ax_x1), FadeIn(ax_y1), run_time=1.6)

        # Smoothly morph through 4 representative curves: t in [0, 3]
        # 0: x^2 (strongly), 1: exp(0.8x) (strictly), 2: |x| (convex), 3: 0.6 x^3 (quasiconvex)
        h_tr = ValueTracker(0.0)
        xs1 = np.linspace(-1.75, 1.75, 95)

        def eval_tier(k, x):
            if k == 0:
                return x * x
            if k == 1:
                return math.exp(0.75 * x) - 0.3
            if k == 2:
                return abs(x) * 1.25
            return 0.55 * (x ** 3) + 0.6

        tier_cols = [MINT, CYAN, GOLD, PINK]
        tier_names = [
            "Tầng 1: x² — LỒI MẠNH (f'' = 2 > 0)",
            "Tầng 2: eˣ — LỒI CHẶT (không lồi mạnh!)",
            "Tầng 3: |x| — LỒI (không lồi chặt!)",
            "Tầng 4: x³ — GIẢ LỒI (không lồi!)",
        ]

        def make_tier_curve():
            tv = h_tr.get_value()
            i0 = min(2, int(math.floor(tv)))
            i1 = i0 + 1
            frac = tv - i0
            col = interpolate_color(ManimColor(tier_cols[i0]), ManimColor(tier_cols[i1]), frac)
            pts = [pt1(x, max(-1.5, min(3.3, (1.0 - frac) * eval_tier(i0, x) + frac * eval_tier(i1, x)))) for x in xs1]
            crv = VMobject(color=col, stroke_width=4.4).set_points_smoothly(pts)
            idx_lbl = min(3, int(round(tv)))
            read = Text(tier_names[idx_lbl], font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, read)

        t1_obj = always_redraw(make_tier_curve)
        self.add(t1_obj)
        self.wait(3.5)
        self.play(h_tr.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.wait(3.0)
        self.play(h_tr.animate.set_value(2.0), run_time=7.5, rate_func=smooth)
        self.wait(3.0)
        self.play(h_tr.animate.set_value(3.0), run_time=7.5, rate_func=smooth)
        self.wait(3.5)
        self.remove(t1_obj)
        self.play(FadeOut(Group(cap1, card1, ax_x1, ax_y1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Trap Function #1: f(x) = -sqrt(x) on x > 0
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Hàm bẫy #1: f(x) = −√x (x > 0) — Có dấu trừ nhưng LỒI CHẶT!", color=MINT, size=21, y=4.05)
        card2 = badge_box([
            ("Đừng bị dấu trừ đánh lừa trên f(x) = −√x (x > 0):", GOLD, 22),
            ("• f'(x) = −1/(2√x) < 0 (hàm giảm, nhưng độ dốc TĂNG dần!).", WHITE, 20),
            ("• f''(x) = +1/(4x^(3/2)) > 0 với mọi x > 0 ⇒ LỒI CHẶT ✓!", MINT, 20),
            ("• Hình học: tiếp tuyến luôn nằm DƯỚI, dây cung luôn nằm TRÊN đồ thị!", CYAN, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        def pt2(x, y):
            return O + np.array([(x - 2.1) * 1.18, (y + 1.15) * 1.55, 0.0])

        ax_x2 = Arrow(pt2(0.0, 0), pt2(4.4, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y2 = Arrow(pt2(0.0, -2.5), pt2(0.0, 0.4), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs2 = np.linspace(0.06, 4.15, 100)
        sq_crv = VMobject(color=MINT, stroke_width=4.2).set_points_smoothly([pt2(x, -math.sqrt(x)) for x in xs2])
        chd2 = Line(pt2(0.25, -0.5), pt2(4.0, -2.0), color=GOLD, stroke_width=2.8)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(ax_x2), FadeIn(ax_y2), FadeIn(sq_crv), FadeIn(chd2), run_time=1.8)

        x2_tr = ValueTracker(0.30)

        def make_sqrt_probe():
            xv = x2_tr.get_value()
            yv = -math.sqrt(xv)
            sl = -0.5 / math.sqrt(xv)
            d2 = 0.25 / (xv ** 1.5)
            p = pt2(xv, yv)
            # Tangent segment clamped within stage
            xa, xb = max(0.05, xv - 0.9), min(4.2, xv + 0.9)
            tan = Line(pt2(xa, yv + sl * (xa - xv)), pt2(xb, yv + sl * (xb - xv)), color=CYAN, stroke_width=3.2)
            dot = Dot(p, radius=0.095, color=GOLD)
            read = Text(f"x={xv:.2f} | f'(x)={sl:+.2f} | f''(x)=+{d2:.2f} > 0  ⇒ LỒI CHẶT ✓", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(tan, dot, read)

        sq_obj = always_redraw(make_sqrt_probe)
        self.add(sq_obj)
        self.play(x2_tr.animate.set_value(3.85), run_time=16.0, rate_func=smooth)
        self.play(x2_tr.animate.set_value(1.00), run_time=11.0, rate_func=smooth)
        self.wait(6.5)
        self.remove(sq_obj)
        self.play(FadeOut(Group(cap2, card2, ax_x2, ax_y2, sq_crv, chd2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Trap Function #2: g(x1, x2) = x1 * x2 (Saddle Slice!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Hàm bẫy #2: g(x₁, x₂) = x₁x₂ — Mặt yên ngựa (λ₁=+1, λ₂=−1)!", color=CORAL, size=21, y=4.05)
        card3 = badge_box([
            ("Phân tích lát cắt 1D của g(x₁, x₂) = x₁x₂ theo góc θ:", GOLD, 21),
            ("• Đặt (x₁, x₂) = (t cos θ, t sin θ) ⇒ g(t) = ½ t² sin(2θ).", WHITE, 20),
            ("• Góc θ = 45°: g(t) = +½t² (cong lên, λ₁ = +1).", MINT, 20),
            ("• Góc θ = 135°: g(t) = −½t² (cong xuống, λ₂ = −1) ⇒ KHÔNG lồi/lõm ✗!", CORAL, 20),
        ], y=-4.95, h=2.70, accent=CORAL)

        def pt3(t, y):
            return O + np.array([t * 1.15, y * 1.15, 0.0])

        ax_x3 = Arrow(pt3(-2.1, 0), pt3(2.1, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y3 = Arrow(pt3(0, -2.0), pt3(0, 2.0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(ax_x3), FadeIn(ax_y3), run_time=1.6)

        th3 = ValueTracker(math.pi / 4)
        ts3 = np.linspace(-1.85, 1.85, 90)

        def make_saddle_slice():
            th = th3.get_value()
            s2 = math.sin(2.0 * th)
            col = interpolate_color(ManimColor(CORAL), ManimColor(MINT), (s2 + 1.0) / 2.0)
            pts = [pt3(t, 0.5 * s2 * t * t) for t in ts3]
            crv = VMobject(color=col, stroke_width=4.6).set_points_smoothly(pts)
            st = "CONG LÊN (+λ)" if s2 > 0.1 else ("CONG XUỐNG (−λ)" if s2 < -0.1 else "PHẲNG (0)")
            read = Text(f"Góc θ={math.degrees(th)%180:05.1f}°  |  g''(t) = sin(2θ) = {s2:+.2f}  ({st})", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, read)

        sd_obj = always_redraw(make_saddle_slice)
        self.add(sd_obj)
        self.wait(3.0)
        self.play(th3.animate.set_value(3 * math.pi / 4), run_time=12.0, rate_func=smooth)
        self.wait(4.0)
        self.play(th3.animate.set_value(5 * math.pi / 4), run_time=10.5, rate_func=smooth)
        self.wait(4.5)
        self.remove(sd_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x3, ax_y3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Trap Function #3: h(x, y) = x^2 / y on y > 0 (Convex!)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hàm bẫy #3: h(x, y) = x²/y (y > 0) — Phối cảnh luôn LỒI!", color=LAVENDER, size=21, y=4.05)
        card4 = badge_box([
            ("Hàm Quadratic-over-Linear h(x, y) = x²/y trên nửa mặt phẳng y > 0:", GOLD, 20),
            ("• ∇²h(x, y) = (2/y³)[y, −x]ᵀ[y, −x] (ma trận hạng 1 bán xác định dương!).", CYAN, 19),
            ("• Với mọi v: vᵀ∇²h v = (2/y³)(y v₁ − x v₂)² ≥ 0 ⇒ LUÔN LỒI ✓!", MINT, 20),
            ("• Mẹo nhanh: h(x, y) = y·(x/y)² chính là hàm phối cảnh của x²!", LAVENDER, 20),
        ], y=-4.95, h=2.70, accent=LAVENDER)

        def pt4(x, y):
            return O + np.array([x * 1.15, (y - 1.55) * 1.05, 0.0])

        ax_x4 = Arrow(pt4(-2.1, 0), pt4(2.1, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y4 = Arrow(pt4(0, -0.3), pt4(0, 3.8), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(ax_x4), FadeIn(ax_y4), run_time=1.6)

        y4_tr = ValueTracker(0.45)
        xs4 = np.linspace(-1.90, 1.90, 95)

        def make_qol_sweep():
            yv = y4_tr.get_value()
            col = interpolate_color(ManimColor(PINK), ManimColor(CYAN), (yv - 0.45) / 2.05)
            pts = [pt4(x, min(3.7, (x * x) / yv)) for x in xs4]
            crv = VMobject(color=col, stroke_width=4.4).set_points_smoothly(pts)
            read = Text(f"y = {yv:.2f} > 0  |  h(x, y) = x²/{yv:.2f}  |  ∇²h ⪰ 0 (LỒI ✓)", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, read)

        qol_obj = always_redraw(make_qol_sweep)
        self.add(qol_obj)
        self.play(y4_tr.animate.set_value(2.50), run_time=16.0, rate_func=smooth)
        self.wait(3.5)
        self.play(y4_tr.animate.set_value(0.55), run_time=13.5, rate_func=smooth)
        self.wait(3.5)
        self.remove(qol_obj)
        self.play(FadeOut(Group(cap4, card4, ax_x4, ax_y4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): 4 Quick Checkpoints Before Taking the 25-Question Quiz
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("4 Chốt kiểm tra nhanh trước khi làm 25 câu Quiz Chương 03", color=MINT, size=22, y=3.65)
        summary = badge_box([
            ("• Chốt 1: Lồi mạnh ⇒ Lồi chặt ⇒ Lồi ⇒ Giả lồi (chiều ngược SAI!).", CYAN, 20),
            ("• Chốt 2: Hợp thành h(g): h lồi không giảm + g lồi ⇒ lồi.", GOLD, 20),
            ("• Chốt 3: Liên hợp f*(y) LUÔN lồi; (½xᵀQx)* = ½yᵀQ⁻¹y; ‖x‖* = I_{‖y‖*≤1}.", MINT, 20),
            ("• Chốt 4: Log-lồi ⇒ Lồi; nhưng Log-lõm CHƯA CHẮC lõm (Gauss, x²)!", PINK, 20),
            ("• Sẵn sàng chinh phục trọn vẹn 25/25 câu trắc nghiệm Chương 03!", LAVENDER, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
