"""Manim 3D-neon reel (>= 3 min): Lesson 06-01-05 — Why Step Size Matters (Hessian Approximation).
Lesson: 06-01-05 (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-01-05 ────────────────────────────────
# f(y) = 2*y^2, f'(y) = 4*y, f''(y) = 4. At x = 1: f(1)=2, f'(1)=4.
# q_t(y) = 2 + 4*(y - 1) + (1/(2*t))*(y - 1)^2, min at x+ = 1 - 4*t
def f_true(y):
    return 2.0 * y * y


def q_model(y, t):
    return 2.0 + 4.0 * (y - 1.0) + 0.5 / t * (y - 1.0) ** 2


assert abs(q_model(0.0, 0.25) - f_true(0.0)) < 1e-12
assert abs((1.0 - 4.0 * 0.25) - 0.0) < 1e-12
assert abs((1.0 - 4.0 * 0.1) - 0.6) < 1e-12
assert abs(f_true(0.6) - 0.72) < 1e-12
assert abs((1.0 - 4.0 * 0.6) - (-1.4)) < 1e-12
assert abs(f_true(-1.4) - 3.92) < 1e-12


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


class OptHessianApprox(Scene):
    def construct(self):
        stars = make_starfield(90, seed=615)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-01-05 · XẤP XỈ HESSIAN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tại Sao Kích Thước Bước Quan Trọng?", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nghịch đảo 1/t chính là độ cong giả định", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # 1D coordinate helper: y in [-2.1, 2.1], val in [-1.5, 6.5]
        def pt1(y, val):
            px = y * 1.15
            py = -1.25 + val * 0.52
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt1(-2.15, 0), pt1(2.15, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -1.2), pt1(0, 6.2), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ly_ax = Text("y", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        lf_ax = Text("f(y)", font=SANS, font_size=18, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)

        ys = np.linspace(-1.75, 1.75, 55)
        f_pts = [pt1(y, f_true(y)) for y in ys]
        f_glow = VMobject(color=CYAN, stroke_width=9.0, stroke_opacity=0.18).set_points_smoothly(f_pts)
        f_main = VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(f_pts)
        d_cur = Dot(pt1(1.0, 2.0), radius=0.095, color=GOLD)
        l_cur = Text("x=1", font=SANS, font_size=16, color=GOLD).next_to(d_cur, RIGHT, buff=0.08)
        base_1d = VGroup(ax_x, ax_y, ly_ax, lf_ax, f_glow, f_main, d_cur, l_cur)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Mô hình xấp xỉ q_t(y) với t=0.1 (an toàn) và t=0.25 (khớp 100%)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Parabol xấp xỉ q_t(y) tại x=1 · f(y) = 2y² (f'' = 4)", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Thay Hessian f''=4 bằng 1/t:  q_t(y) = 2 + 4(y−1) + (1/2t)(y−1)²:", GOLD, 20),
            ("• t = 0.10 (1/t = 10 > 4): q(y) ≥ f(y) an toàn; x⁺ = 0.6, f = 0.72.", MINT, 20),
            ("• t = 0.25 (1/t = 4 = f''): khớp khít 100% với f(y)!", CYAN, 20),
            ("• Đáy mô hình rơi trúng x* = 0 chỉ sau 1 bước duy nhất!", GOLD, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_1d), FadeIn(card1), run_time=2.2,
        )

        t_tr = ValueTracker(0.08)
        ys_q = np.linspace(-1.65, 1.85, 50)

        def make_q_1d():
            tv = t_tr.get_value()
            q_pts = [pt1(y, max(-1.2, min(6.2, q_model(y, tv)))) for y in ys_q]
            exact = abs(tv - 0.25) < 0.02
            safe = tv <= 0.25 + 0.02
            col = GOLD if exact else (MINT if safe else CORAL)
            qc = VMobject(color=col, stroke_width=3.6).set_points_smoothly(q_pts)
            qg = VMobject(color=col, stroke_width=9.0, stroke_opacity=0.16).set_points_smoothly(q_pts)
            x_next = 1.0 - 4.0 * tv
            x_cl = max(-1.9, min(1.9, x_next))
            q_min = q_model(x_next, tv)
            f_next = f_true(x_next)
            d_qmin = Dot(pt1(x_cl, max(-1.1, min(6.0, q_min))), radius=0.09, color=col)
            d_fnext = Dot(pt1(x_cl, min(6.0, f_next)), radius=0.095, color=PINK)
            tag_st = "KHỚP 100% ✓" if exact else ("AN TOÀN ✓" if safe else "VƯỢT ĐÀ ✗")
            read = fit_readout(f"t={tv:.2f} (1/t={1/tv:.1f}) · x⁺={x_next:.2f} · f(x⁺)={f_next:.2f} [{tag_st}]", col)
            return VGroup(qg, qc, d_qmin, d_fnext, read)

        q_obj = always_redraw(make_q_1d)
        self.add(q_obj)
        self.play(t_tr.animate.set_value(0.10), run_time=4.0, rate_func=smooth)
        self.wait(3.0)
        self.play(t_tr.animate.set_value(0.25), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(t_tr.animate.set_value(0.12), run_time=7.5, rate_func=smooth)
        self.play(t_tr.animate.set_value(0.25), run_time=7.5, rate_func=smooth)
        self.wait(1.3)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Quá phẳng t = 0.6 -> Tụt dưới f(y) -> Phân kỳ!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Nguy hiểm · t = 0.60 (1/t = 1.67 < 4) → Parabol tụt dưới f(y)!", color=CORAL, size=22, y=4.08)
        card2 = badge_box([
            ("Khi ước lượng độ cong quá phẳng (1/t < f'' = 4):", GOLD, 21),
            ("• t = 0.60 ⇒ q(y) nằm DƯỚI f(y), đánh lừa thuật toán nhảy xa.", CORAL, 20),
            ("• x⁺ = 1 − 4(0.6) = −1.40  ⇒  f(−1.4) = 3.92 > 2 (tăng vọt!).", CORAL, 20),
            ("• Quy tắc vàng: cần (1/t)I ≽ ∇²f(x), tức t ≤ 1/λ_max.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeOut(cap1), FadeOut(card1), FadeIn(cap2), FadeIn(card2), run_time=1.4)

        self.play(t_tr.animate.set_value(0.60), run_time=14.0, rate_func=smooth)
        self.wait(4.5)
        self.play(t_tr.animate.set_value(0.45), run_time=8.0, rate_func=smooth)
        self.play(t_tr.animate.set_value(0.60), run_time=9.0, rate_func=smooth)
        self.wait(4.0)
        self.remove(q_obj)
        self.play(FadeOut(Group(cap2, card2, base_1d)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): 2D Đẳng hướng vs Dị hướng — Tại sao 1/t I bị chậm?
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Không gian 2D · Hình tròn (1/t)I kẹt trong thung lũng hẹp", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("So sánh 2 mặt bậc hai trong bài học:", GOLD, 21),
            ("• Đẳng hướng: f₁ = ½(x₁² + x₂²) → t = 1 chạm đáy ngay.", CYAN, 20),
            ("• Dị hướng: f₂ = ½(100x₁² + x₂²) → phải ép t ≤ 0.01 theo trục x₁.", CORAL, 20),
            ("• Hình tròn 1/t quá bảo thủ theo x₂ ⇒ bò rất chậm dọc thung lũng!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt2(x1, x2):
            return np.array([x1 * 0.65, 0.35 + x2 * 0.65, 0.0])

        # Elongated contours of 0.5*(25*x1^2 + x2^2) = c (visual proxy for 100:1 valley)
        val_contours = VGroup()
        for c, col in zip([1.0, 2.5, 4.5], [MINT, TEAL, CYAN]):
            rx = math.sqrt(2.0 * c / 16.0) * 0.65
            ry = math.sqrt(2.0 * c) * 0.65
            val_contours.add(Ellipse(width=2 * rx, height=2 * ry, color=col, stroke_width=2.2, stroke_opacity=0.65).move_to(pt2(0, 0)))
        d0 = Dot(pt2(0, 0), radius=0.08, color=GOLD)
        self.play(FadeIn(val_contours), FadeIn(d0), run_time=1.2)

        # Sweep circle radius around x=(0.75, 2.2) showing isotropic bowl shrinking to fit curvature
        rad_tr = ValueTracker(2.2)

        def make_iso_disk():
            r = rad_tr.get_value()
            # Curvature proxy 1/t ~ 1/r^2
            safe = r <= 0.65
            col = MINT if safe else CORAL
            c1 = Circle(radius=r * 0.65, color=col, stroke_width=3.4).move_to(pt2(0.75, 1.8))
            c2 = Circle(radius=r * 0.42, color=col, stroke_width=2.0, stroke_opacity=0.5).move_to(pt2(0.75, 1.8))
            dp = Dot(pt2(0.75, 1.8), radius=0.085, color=GOLD)
            st = "VỪA KHÍT HƯỚNG DỐC ✓" if safe else "QUÁ RỘNG → DAO ĐỘNG x₁ ✗"
            read = fit_readout(f"Bán kính bước ~ t  ·  [{st}]", col)
            return VGroup(c1, c2, dp, read)

        iso_obj = always_redraw(make_iso_disk)
        self.add(iso_obj)
        self.play(rad_tr.animate.set_value(0.55), run_time=14.0, rate_func=smooth)
        self.wait(4.0)
        self.play(rad_tr.animate.set_value(1.65), run_time=9.0, rate_func=smooth)
        self.play(rad_tr.animate.set_value(0.55), run_time=9.0, rate_func=smooth)
        self.wait(2.4)
        self.remove(iso_obj)
        self.play(FadeOut(Group(cap3, card3, val_contours, d0)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon — Bát cầu (1/t)I úp lên thung lũng dị hướng
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Mặt cầu (1/t)I (vàng) chặn trên mặt cong thật (lam)", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Bản chất hình học của kích thước bước t:", GOLD, 21),
            ("• GD giải: min_y { ∇f(x)ᵀ(y−x) + (1/2t)‖y−x‖₂² }.", CYAN, 20),
            ("• Thực hành: thử t = 0.1; dao động → giảm t; chậm → tăng t.", MINT, 20),
            ("• Biết độ cong [m, L]: chọn t* ≈ 2 / (L + m).", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        true_rings = [
            np.column_stack([0.6 * r * np.cos(th_c), r * np.sin(th_c), np.full_like(th_c, 0.42 * r * r - 1.0)])
            for r in (0.65, 1.25, 1.85)
        ]
        iso_rings = [
            np.column_stack([0.6 * r * np.cos(th_c), 0.6 * r * np.sin(th_c), np.full_like(th_c, 0.55 * r * r - 1.0)])
            for r in (0.65, 1.25, 1.85)
        ]

        def make_3d_compare():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(true_rings, (TEAL, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=2.8, stroke_opacity=0.75).set_points_smoothly(pts2))
            for pts3 in iso_rings:
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=GOLD, stroke_width=2.4, stroke_opacity=0.80).set_points_smoothly(pts2))
            return g

        cmp_3d = always_redraw(make_3d_compare)
        self.add(cmp_3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(2.6)
        self.remove(cmp_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Công thức cốt lõi · Xấp xỉ Hessian bằng (1/t)I", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• x⁺ = argmin_y { f(x) + ∇f(x)ᵀ(y−x) + (1/2t)‖y−x‖₂² } = x − t∇f(x).", GOLD, 19),
            ("• Nghịch đảo 1/t = độ cong giả định của mô hình bậc hai.", CYAN, 20),
            ("• Ví dụ f(y)=2y²: t=0.25 khớp 100%; t=0.10 an toàn; t=0.60 phân kỳ.", MINT, 19),
            ("• Thung lũng hẹp (100x₁² + x₂²): phải lấy t ≤ 1/λ_max = 0.01.", LAVENDER, 19),
            ("• Bài học 06-01-05 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
