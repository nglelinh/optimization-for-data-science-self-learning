"""Manim 3D-neon reel (>= 3 min): Lesson 06-03-01 — Quadratic Upper Bound of Convex Functions.
Lesson: 06-03-01 (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03-01 ────────────────────────────────
# Logistic loss: f(x) = log(1 + exp(x)), f'(x) = sigma(x), f''(x) = sigma(x)*(1-sigma(x)) <= 0.25 = L
def f_log(x):
    return math.log1p(math.exp(x))


def sig(x):
    return 1.0 / (1.0 + math.exp(-x))


# At x = 0, y = 2:
f0 = f_log(0.0)
g0 = sig(0.0)
lin_2 = f0 + g0 * 2.0
true_2 = f_log(2.0)
quad_2 = f0 + g0 * 2.0 + 0.5 * 0.25 * (2.0 ** 2)
assert abs(f0 - math.log(2.0)) < 1e-12
assert abs(g0 - 0.5) < 1e-12
assert abs(lin_2 - 1.69314718) < 1e-6
assert abs(true_2 - 2.12692801) < 1e-6
assert abs(quad_2 - 2.19314718) < 1e-6
assert lin_2 <= true_2 <= quad_2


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


def fit_readout(txt, color, y=-2.22, max_w=5.35, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptQuadUpperBound(Scene):
    def construct(self):
        stars = make_starfield(90, seed=631)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-03-01 · CẬN TRÊN BẬC HAI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Chiếc Trần Parabol Của Hàm Lồi", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("f(y) bị kẹp giữa tiếp tuyến dưới & parabol L-trơn", size=25, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coord helper: x in [-3.2, 3.8], val in [-1.0, 4.5]
        def pt1(x, val):
            px = -0.25 + x * 0.68
            py = -1.25 + val * 0.72
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt1(-3.2, 0), pt1(3.8, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -0.8), pt1(0, 4.4), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx = Text("y", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        lf = Text("f(y)=log(1+eʸ)", font=SANS, font_size=16, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)

        xs = np.linspace(-3.0, 3.4, 55)
        f_pts = [pt1(x, f_log(x)) for x in xs]
        lin_pts = [pt1(x, f0 + g0 * x) for x in xs]
        f_glow = VMobject(color=CYAN, stroke_width=9.0, stroke_opacity=0.18).set_points_smoothly(f_pts)
        f_main = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(f_pts)
        lin_line = DashedLine(lin_pts[0], lin_pts[-1], color=CORAL, stroke_width=2.8)
        d0 = Dot(pt1(0, f0), radius=0.09, color=GOLD)
        base_1d = VGroup(ax_x, ax_y, lx, lf, f_glow, f_main, lin_line, d0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Kẹp 2 phía tại x=0, y=2: 1.6931 ≤ 2.1269 ≤ 2.1931
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ Logistic · f(y) kẹp giữa cận dưới (cam) & cận trên (vàng)", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Kiểm chứng tại x = 0, y = 2 với f(x) = log(1 + eˣ), L = 0.25:", GOLD, 20),
            ("• Cận dưới tuyến tính: f(0) + f'(0)·2 = 0.6931 + 1 = 1.6931.", CORAL, 20),
            ("• Giá trị thật: f(2) = log(1 + e²) ≈ 2.1269.", CYAN, 20),
            ("• Cận trên bậc hai: 1.6931 + (0.25/2)·2² = 2.1931 (rất chặt!).", GOLD, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_1d), FadeIn(card1), run_time=2.2,
        )

        L_tr = ValueTracker(0.04)
        y_tr = ValueTracker(2.0)

        def make_sandwich():
            Lv = L_tr.get_value()
            yv = y_tr.get_value()
            q_pts = [pt1(x, min(4.3, f0 + g0 * x + 0.5 * Lv * x * x)) for x in xs]
            valid = Lv >= 0.25 - 0.005
            col = GOLD if valid else PINK
            qc = VMobject(color=col, stroke_width=3.6).set_points_smoothly(q_pts)
            l_v = f0 + g0 * yv
            t_v = f_log(yv)
            q_v = f0 + g0 * yv + 0.5 * Lv * yv * yv
            dl = Dot(pt1(yv, l_v), radius=0.085, color=CORAL)
            dt = Dot(pt1(yv, t_v), radius=0.095, color=CYAN)
            dq = Dot(pt1(yv, min(4.3, q_v)), radius=0.085, color=col)
            st = "CHẶN TRÊN ✓" if valid else "CHƯA ĐỦ L ✗"
            read = fit_readout(f"L={Lv:.2f} · y={yv:.1f} · {l_v:.2f} ≤ {t_v:.2f} vs {q_v:.2f} [{st}]", col)
            return VGroup(qc, dl, dt, dq, read)

        sw_obj = always_redraw(make_sandwich)
        self.add(sw_obj)
        self.play(L_tr.animate.set_value(0.25), run_time=13.0, rate_func=smooth)
        self.wait(4.5)
        self.play(y_tr.animate.set_value(-2.2), run_time=10.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        self.wait(4.3)
        self.remove(sw_obj)
        self.play(FadeOut(Group(cap1, card1, base_1d)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Tìm L = 0.25 từ đạo hàm bậc hai f''(x) = σ(x)(1-σ(x))
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Tìm hằng số L · f''(x) = σ(x)(1 − σ(x)) đạt đỉnh 0.25 tại x = 0", color=MINT, size=21, y=4.08)
        card2 = badge_box([
            ("Tại sao Logistic có L = 0.25 và bước an toàn t = 1/L = 4?", GOLD, 20),
            ("• f'(x) = σ(x) ⇒ f''(x) = σ(x)(1 − σ(x)) ≤ ¼ = 0.25 ∀x.", CYAN, 20),
            ("• Tổng quát cho f(x) = log(1 + eᵃᵀˣ): ∇²f(x) ≼ (‖a‖²/4) I.", MINT, 20),
            ("• Với t = 1/L, mỗi bước GD giảm ít nhất (1/2L)‖∇f(x)‖²!", GOLD, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt_d2(x, val):
            return np.array([x * 0.48, -1.25 + val * 13.0, 0.0])

        ax2_x = Arrow(pt_d2(-5.2, 0), pt_d2(5.2, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax2_y = Arrow(pt_d2(0, -0.02), pt_d2(0, 0.30), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        xs2 = np.linspace(-5.0, 5.0, 55)
        d2_pts = [pt_d2(x, sig(x) * (1.0 - sig(x))) for x in xs2]
        d2_curve = VMobject(color=MINT, stroke_width=3.6).set_points_smoothly(d2_pts)
        ceil_line = DashedLine(pt_d2(-5.0, 0.25), pt_d2(5.0, 0.25), color=GOLD, stroke_width=2.8)
        ceil_lbl = Text("L = 0.25 (t = 1/L = 4)", font=SANS, font_size=16, color=GOLD).next_to(ceil_line, UP, buff=0.08)
        self.play(FadeIn(ax2_x), FadeIn(ax2_y), Create(d2_curve), Create(ceil_line), FadeIn(ceil_lbl), run_time=1.8)

        x2_tr = ValueTracker(-4.5)

        def make_d2_probe():
            xv = x2_tr.get_value()
            sv = sig(xv)
            d2v = sv * (1.0 - sv)
            p = pt_d2(xv, d2v)
            dp = Dot(p, radius=0.105, color=GOLD if abs(xv) < 0.25 else CYAN)
            drop = DashedLine(p, pt_d2(xv, 0), color=CYAN, stroke_width=2.0)
            read = fit_readout(f"x = {xv:+.2f}  ·  σ(x) = {sv:.2f}  ·  f''(x) = {d2v:.4f} ≤ 0.25", MINT)
            return VGroup(drop, dp, read)

        d2_obj = always_redraw(make_d2_probe)
        self.add(d2_obj)
        self.play(x2_tr.animate.set_value(4.5), run_time=18.0, rate_func=smooth)
        self.play(x2_tr.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(4.8)
        self.remove(d2_obj)
        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, d2_curve, ceil_line, ceil_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Đặc trưng tương đương g(x) = (L/2)x² - f(x) là hàm lồi
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Hệ quả tương đương · g(x) = (L/2)x² − f(x) trở thành hàm lồi khi L ≥ 0.25", color=GOLD, size=20, y=4.08)
        card3 = badge_box([
            ("Góc nhìn khác của tính L-trơn:", GOLD, 21),
            ("• g(x) = (L/2)‖x‖₂² − f(x) có Hessian ∇²g(x) = LI − ∇²f(x).", CYAN, 20),
            ("• Khi L < 0.25: g(x) vẫn bị lõm xuống ở giữa (không lồi!).", CORAL, 20),
            ("• Khi L ≥ 0.25: ∇²g(x) ≽ 0 ⇒ g(x) lồi hoàn toàn!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(ax_x), FadeIn(ax_y), run_time=1.4)

        Lg_tr = ValueTracker(0.05)

        def make_g_convex():
            Lv = Lg_tr.get_value()
            g_pts = [pt1(x, min(4.2, max(-0.8, 0.5 * Lv * x * x - f_log(x) + 1.2))) for x in xs]
            is_cvx = Lv >= 0.25 - 0.005
            col = MINT if is_cvx else CORAL
            gc = VMobject(color=col, stroke_width=3.8).set_points_smoothly(g_pts)
            st = "LỒI (∇²g ≥ 0) ✓" if is_cvx else "CHƯA LỒI (∇²g < 0) ✗"
            read = fit_readout(f"L = {Lv:.2f}  ·  min g''(x) = {Lv - 0.25:+.2f}  [{st}]", col)
            return VGroup(gc, read)

        g_obj = always_redraw(make_g_convex)
        self.add(g_obj)
        self.play(Lg_tr.animate.set_value(0.55), run_time=15.0, rate_func=smooth)
        self.wait(4.0)
        self.play(Lg_tr.animate.set_value(0.08), run_time=10.0, rate_func=smooth)
        self.play(Lg_tr.animate.set_value(0.35), run_time=8.5, rate_func=smooth)
        self.remove(g_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x, ax_y)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~35s): 3D Neon — Trần Parabol L-trơn phía trên mặt cong
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Mặt parabol trần (vàng) luôn nằm trên mặt thật (lam)", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Ứng dụng trực tiếp của Cận trên Bậc hai:", GOLD, 21),
            ("• Bổ đề Descent: f(x⁺) ≤ f(x) − t(1 − Lt/2)‖∇f(x)‖².", CYAN, 20),
            ("• Proximal Gradient & FISTA dùng cận trên này để đạt O(1/k²).", MINT, 20),
            ("• Nếu chưa biết L: dùng Backtracking tự tăng ước lượng L.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        ceil_rings = [
            np.column_stack([r * np.cos(th_c), r * np.sin(th_c), np.full_like(th_c, 0.55 * r * r - 1.0)])
            for r in (0.65, 1.25, 1.85)
        ]
        surf_rings = [
            np.column_stack([r * np.cos(th_c), r * np.sin(th_c), np.full_like(th_c, 0.25 * r * r - 1.0)])
            for r in (0.65, 1.25, 1.85)
        ]

        def make_3d_ceil():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3 in surf_rings:
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=CYAN, stroke_width=2.8, stroke_opacity=0.75).set_points_smoothly(pts2))
            for pts3 in ceil_rings:
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=GOLD, stroke_width=2.6, stroke_opacity=0.82).set_points_smoothly(pts2))
            return g

        c3d = always_redraw(make_3d_ceil)
        self.add(c3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(2.6)
        self.remove(c3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Công thức cốt lõi · Cận trên Bậc hai 06-03-01", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Cận trên bậc hai: f(y) ≤ f(x) + ∇f(x)ᵀ(y−x) + (L/2)‖y−x‖₂².", GOLD, 19),
            ("• Tương đương: ∇²f(x) ≼ LI  ⇔  g(x) = (L/2)‖x‖₂² − f(x) lồi.", CYAN, 19),
            ("• Bổ đề Descent (t ≤ 1/L): f(x⁺) ≤ f(x) − (t/2)‖∇f(x)‖₂².", MINT, 19),
            ("• Ví dụ Logistic: L = 0.25, tại y=2: 1.6931 ≤ 2.1269 ≤ 2.1931.", LAVENDER, 19),
            ("• Bài học 06-03-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
