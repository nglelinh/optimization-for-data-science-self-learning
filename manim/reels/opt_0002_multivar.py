"""Manim 3D-neon reel (>= 3 min): Multivariable Calculus, Gradient, Hessian & Chain Rule.
Lesson: 00-01-02 Derivatives and Multivariable Calculus (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 00-01-02 ────────────────────────────────
# f(x1, x2) = x1^2 + 3*x1*x2 + 4*x2^2 at p = (1, -1)
P = np.array([1.0, -1.0])
F_P = P[0]**2 + 3.0 * P[0] * P[1] + 4.0 * P[1]**2
GRAD_P = np.array([2.0 * P[0] + 3.0 * P[1], 3.0 * P[0] + 8.0 * P[1]])
HESS = np.array([[2.0, 3.0], [3.0, 8.0]])
DET_H = float(np.linalg.det(HESS))
EIGS_H = np.linalg.eigvalsh(HESS)
assert abs(F_P - 2.0) < 1e-9
assert np.allclose(GRAD_P, [-1.0, -5.0])
assert abs(DET_H - 7.0) < 1e-9
assert np.all(EIGS_H > 0)

# Constrained example: min x^2 + y^2 s.t. x + y = 1 => h(x) = x^2 + (1-x)^2
X_OPT = 0.5
H_OPT = X_OPT**2 + (1.0 - X_OPT)**2
assert abs(H_OPT - 0.5) < 1e-9

# Eigen-parametrization of f(x1,x2) = 1/2 x^T H x = c
EIGVALS, EIGVECS = np.linalg.eigh(HESS)


def ellipse_pts_f(c, n=80):
    """Exact level curve f(x1,x2) = x1^2 + 3 x1 x2 + 4 x2^2 = c."""
    ths = np.linspace(0, 2 * math.pi, n)
    # 1/2 (Q^T x)^T diag(lam) (Q^T x) = c => y_i = sqrt(2c / lam_i) * trig
    y0 = np.sqrt(2.0 * c / EIGVALS[0]) * np.cos(ths)
    y1 = np.sqrt(2.0 * c / EIGVALS[1]) * np.sin(ths)
    Y = np.stack([y0, y1], axis=0)
    return (EIGVECS @ Y).T  # (n, 2)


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


class OptMultivar(Scene):
    def construct(self):
        stars = make_starfield(90, seed=102)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~34s): 3D-Neon Bowl f(x₁,x₂) = x₁² + 3x₁x₂ + 4x₂²
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · GIẢI TÍCH ĐA BIẾN CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Đạo hàm, Hessian", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("& Quy tắc Dây chuyền", size=46, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Địa hình 3D: f(x₁, x₂) = x₁² + 3x₁x₂ + 4x₂²", color=SKY, size=26, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        az_tr = ValueTracker(0.55)

        def make_bowl3d():
            R = rot_matrix(elev=1.06, azim=az_tr.get_value())
            g = VGroup()
            c_vals = [0.5, 1.2, 2.0, 3.6, 5.5]
            cols = [MINT, TEAL, GOLD, CYAN, LAVENDER]
            for cv, col in zip(c_vals, cols):
                xy = ellipse_pts_f(cv, n=70)
                z = np.full((len(xy), 1), (cv - 2.6) * 0.42)
                pts3 = np.hstack([xy, z])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.85, 0.35 + p[1] * 0.85, 0.0]) for p in rot]
                sw = 4.2 if abs(cv - 2.0) < 0.01 else 2.1
                g.add(VMobject(color=col, stroke_width=sw, stroke_opacity=0.88).set_points_smoothly(pts2))
            # Marked point p = (1, -1, f=2)
            p3 = np.array([[1.0, -1.0, (2.0 - 2.6) * 0.42]]) @ R.T
            p2 = np.array([p3[0, 0] * 0.85, 0.35 + p3[0, 1] * 0.85, 0.0])
            g.add(Dot(p2, radius=0.15, color=GOLD).set_opacity(0.32))
            g.add(Dot(p2, radius=0.09, color=WHITE))
            # Origin minimum (0, 0, f=0)
            o3 = np.array([[0.0, 0.0, (0.0 - 2.6) * 0.42]]) @ R.T
            o2 = np.array([o3[0, 0] * 0.85, 0.35 + o3[0, 1] * 0.85, 0.0])
            g.add(Dot(o2, radius=0.08, color=MINT))
            return g

        bowl_dyn = always_redraw(make_bowl3d)
        card1 = badge_box([
            ("Ví dụ bài học:  f(x₁, x₂) = x₁² + 3x₁x₂ + 4x₂²", GOLD, 23),
            ("• Tại điểm x = (1, −1)ᵀ:   f(1, −1) = 2  (đường mức vàng).", WHITE, 21),
            ("• Gradient (bậc 1) đọc độ dốc; Hessian (bậc 2) đọc độ cong.", CYAN, 21),
            ("• Điểm xanh ở đáy (0, 0) là cực tiểu toàn cục duy nhất.", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.add(bowl_dyn)
        self.play(FadeIn(card1, shift=UP * 0.15), run_time=1.4)
        self.play(az_tr.animate.set_value(0.55 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.wait(8.5)

        self.remove(bowl_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Partial Derivatives → Gradient & Steepest Descent
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Đạo hàm riêng ghép thành Gradient tại (1, −1)", color=CYAN, size=25, y=4.05)
        self.play(FadeIn(cap2), run_time=1.0)

        def pt2d(x1, x2):
            return np.array([x1 * 0.92, 0.35 + x2 * 0.92, 0.0])

        contours = VGroup()
        for cv, col, op in [(0.5, MINT, 0.45), (1.2, TEAL, 0.50), (2.0, GOLD, 0.95), (4.0, SKY, 0.45)]:
            xy = ellipse_pts_f(cv, n=80)
            pts = [pt2d(q[0], q[1]) for q in xy]
            contours.add(VMobject(color=col, stroke_width=3.2 if cv == 2.0 else 1.8, stroke_opacity=op).set_points_smoothly(pts))

        ax_x = Line(pt2d(-2.5, 0), pt2d(2.5, 0), color=WHITE, stroke_opacity=0.22, stroke_width=1.5)
        ax_y = Line(pt2d(0, -2.5), pt2d(0, 2.5), color=WHITE, stroke_opacity=0.22, stroke_width=1.5)
        lbl_x = Text("x₁", font=SANS, font_size=20, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.1)
        lbl_y = Text("x₂", font=SANS, font_size=20, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.1)

        p_pos = pt2d(1.0, -1.0)
        p_dot = Dot(p_pos, radius=0.10, color=WHITE)
        p_lbl = Text("p = (1, −1)", font=SANS, font_size=21, color=GOLD).next_to(p_dot, RIGHT, buff=0.14)

        card2 = badge_box([
            ("Tính đạo hàm riêng tại p = (1, −1):", GOLD, 23),
            ("• Giữ x₂ cố định:  ∂f/∂x₁ = 2x₁ + 3x₂ = 2(1) + 3(−1) = −1", CYAN, 21),
            ("• Giữ x₁ cố định:  ∂f/∂x₂ = 3x₁ + 8x₂ = 3(1) + 8(−1) = −5", PINK, 21),
            ("• Ghép lại:  ∇f = (−1, −5)ᵀ   ⇒   hướng giảm: −∇f = (1, 5)ᵀ", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(Create(ax_x), Create(ax_y), FadeIn(lbl_x), FadeIn(lbl_y), Create(contours), FadeIn(p_dot), FadeIn(p_lbl), FadeIn(card2), run_time=2.2)

        # Slice along x1 (horizontal)
        slice_x1 = DashedLine(pt2d(-2.2, -1.0), pt2d(2.2, -1.0), color=CYAN, stroke_width=2.2)
        arr_dx1 = Arrow(p_pos, pt2d(1.0 - 0.45, -1.0), buff=0, color=CYAN, stroke_width=5)
        lbl_dx1 = Text("∂f/∂x₁ = −1", font=SANS, font_size=20, color=CYAN).next_to(arr_dx1, UP, buff=0.12)
        self.play(Create(slice_x1), GrowArrow(arr_dx1), FadeIn(lbl_dx1), run_time=2.5)
        self.wait(4.5)

        # Slice along x2 (vertical)
        slice_x2 = DashedLine(pt2d(1.0, -2.5), pt2d(1.0, 2.2), color=PINK, stroke_width=2.2)
        arr_dx2 = Arrow(p_pos, pt2d(1.0, -1.0 - 1.35), buff=0, color=PINK, stroke_width=5)
        lbl_dx2 = Text("∂f/∂x₂ = −5", font=SANS, font_size=20, color=PINK).next_to(arr_dx2, RIGHT, buff=0.12)
        self.play(Create(slice_x2), GrowArrow(arr_dx2), FadeIn(lbl_dx2), run_time=2.5)
        self.wait(4.5)

        # Resultant gradient and negative gradient (steepest descent)
        g_scale = 0.27
        arr_g = Arrow(p_pos, pt2d(1.0 + GRAD_P[0] * g_scale, -1.0 + GRAD_P[1] * g_scale), buff=0, color=CORAL, stroke_width=6)
        lbl_g = Text("∇f = (−1, −5)ᵀ", font=SANS, font_size=21, color=CORAL).next_to(arr_g.get_end(), LEFT, buff=0.12)
        arr_ng = Arrow(p_pos, pt2d(1.0 - GRAD_P[0] * g_scale, -1.0 - GRAD_P[1] * g_scale), buff=0, color=MINT, stroke_width=6)
        lbl_ng = Text("−∇f = (1, 5)ᵀ (giảm nhanh nhất)", font=SANS, font_size=20, color=MINT).next_to(arr_ng.get_end(), LEFT, buff=0.1)

        self.play(GrowArrow(arr_g), FadeIn(lbl_g), run_time=2.4)
        self.wait(4.0)
        self.play(GrowArrow(arr_ng), FadeIn(lbl_ng), run_time=2.4)

        # Animate descent trajectory from (1, -1) toward (0, 0)
        xk = P.copy()
        path_pts = [pt2d(xk[0], xk[1])]
        for _ in range(18):
            g = HESS @ xk
            xk = xk - 0.11 * g
            path_pts.append(pt2d(xk[0], xk[1]))
        desc_path = VMobject(color=MINT, stroke_width=3.5).set_points_smoothly(path_pts)
        runner = Dot(path_pts[0], radius=0.09, color=MINT)
        self.play(Create(desc_path), MoveAlongPath(runner, desc_path), run_time=6.0)
        self.wait(6.5)

        self.play(FadeOut(Group(
            cap2, card2, contours, ax_x, ax_y, lbl_x, lbl_y, p_dot, p_lbl,
            slice_x1, arr_dx1, lbl_dx1, slice_x2, arr_dx2, lbl_dx2,
            arr_g, lbl_g, arr_ng, lbl_ng, desc_path, runner,
        )), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Hessian Curvature — Convex Bowl vs Saddle Point
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Ma trận Hessian & Tiêu chuẩn Sylvester", color=LAVENDER, size=25, y=4.05)
        card3 = badge_box([
            ("Hessian bậc hai:  H = [[2, 3], [3, 8]]", GOLD, 23),
            ("• Định thức con chính:  H₁₁ = 2 > 0", MINT, 21),
            ("• Định thức toàn phần:  det(H) = 2·8 − 3·3 = 7 > 0", CYAN, 21),
            ("⇒ H ≻ 0 (xác định dương): mặt cong lồi mạnh toàn cục!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Morph 3D wireframe from convex bowl (det H = +7) to saddle (det H = -4)
        morph_tr = ValueTracker(0.0)  # 0 = convex bowl, 1 = saddle
        az3_tr = ValueTracker(0.6)

        def make_curvature_surface():
            t = morph_tr.get_value()
            R = rot_matrix(elev=1.05, azim=az3_tr.get_value())
            g = VGroup()
            us = np.linspace(-1.45, 1.45, 9)
            vs = np.linspace(-1.45, 1.45, 29)
            # Family 1: u fixed
            for u in us:
                xs = np.full_like(vs, u)
                ys = vs
                z_bowl = 0.22 * (xs**2 + 1.5 * xs * ys + 2.0 * ys**2) - 0.55
                z_sad = 0.42 * (xs**2 - ys**2)
                zs = (1 - t) * z_bowl + t * z_sad
                pts3 = np.stack([xs, ys, zs], axis=1) @ R.T
                pts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in pts3]
                col = interpolate_color(ManimColor(CYAN), ManimColor(CORAL), t)
                g.add(VMobject(color=col, stroke_width=2.2, stroke_opacity=0.82).set_points_smoothly(pts2))
            # Family 2: v fixed
            for v in us:
                xs = vs
                ys = np.full_like(vs, v)
                z_bowl = 0.22 * (xs**2 + 1.5 * xs * ys + 2.0 * ys**2) - 0.55
                z_sad = 0.42 * (xs**2 - ys**2)
                zs = (1 - t) * z_bowl + t * z_sad
                pts3 = np.stack([xs, ys, zs], axis=1) @ R.T
                pts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in pts3]
                col = interpolate_color(ManimColor(MINT), ManimColor(PINK), t)
                g.add(VMobject(color=col, stroke_width=2.2, stroke_opacity=0.82).set_points_smoothly(pts2))
            # Critical point at origin
            o_z = (1 - t) * (-0.55)
            o3 = np.array([[0.0, 0.0, o_z]]) @ R.T
            o2 = np.array([o3[0, 0] * 1.15, 0.35 + o3[0, 1] * 1.15, 0.0])
            g.add(Dot(o2, radius=0.11, color=GOLD))
            return g

        surf_curv = always_redraw(make_curvature_surface)
        lbl_mode = always_redraw(lambda: Text(
            "H ≻ 0 · Cực tiểu chặt (det H = +7)" if morph_tr.get_value() < 0.5
            else "det H < 0 · Điểm yên ngựa (x₁² − x₂²)",
            font=SANS, font_size=22,
            color=MINT if morph_tr.get_value() < 0.5 else CORAL,
        ).move_to([0, 2.90, 0]))

        self.add(surf_curv, lbl_mode)
        self.play(az3_tr.animate.set_value(0.6 + 1.8), run_time=12.0, rate_func=linear)
        self.wait(3.5)

        card3_b = badge_box([
            ("Đối chiếu · Điểm yên ngựa:  g(x₁, x₂) = x₁² − x₂²", CORAL, 23),
            ("• Hessian:  H = [[2, 0], [0, −2]]  ⇒  det(H) = −4 < 0", PINK, 21),
            ("• Cong lên dọc x₁ (+2) nhưng cong xuống dọc x₂ (−2).", WHITE, 21),
            ("⇒ ∇g(0, 0) = 0 nhưng KHÔNG phải cực tiểu! Phải xem H.", GOLD, 21),
        ], y=-4.85, h=2.65, accent=CORAL)

        self.play(
            morph_tr.animate.set_value(1.0),
            az3_tr.animate.set_value(0.6 + 3.2),
            FadeTransform(card3, card3_b),
            run_time=8.0,
        )
        self.play(az3_tr.animate.set_value(0.6 + 5.2), run_time=14.0, rate_func=linear)
        self.wait(8.5)

        self.remove(surf_curv, lbl_mode)
        self.play(FadeOut(Group(cap3, card3_b)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Chain Rule on Constrained Optimization x+y=1
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Quy tắc Dây chuyền & Tối ưu có ràng buộc", color=GOLD, size=25, y=4.05)
        card4 = badge_box([
            ("Bài toán:  min f(x, y) = x² + y²   với   x + y = 1", GOLD, 23),
            ("• Tham số hóa y = 1 − x  ⇒  h(x) = f(x, 1 − x)", WHITE, 21),
            ("• Quy tắc dây chuyền:  h'(x) = f_x·(1) + f_y·(−1) = 4x − 2", CYAN, 21),
            ("• h'(x) = 0  ⇔  x* = 0.5, y* = 0.5  (tiếp xúc đường tròn!)", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        def ptc(x, y):
            return np.array([-0.55 + x * 1.85, -0.55 + y * 1.85, 0.0])

        cx_ax = Line(ptc(-0.7, 0), ptc(1.8, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        cy_ax = Line(ptc(0, -0.7), ptc(0, 1.8), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        circles = VGroup()
        ths = np.linspace(0, 2 * math.pi, 90)
        for r2, col, op in [(0.25, TEAL, 0.35), (0.5, MINT, 0.95), (1.0, SKY, 0.50), (1.6, LAVENDER, 0.38)]:
            r = math.sqrt(r2)
            pts = [ptc(r * math.cos(t), r * math.sin(t)) for t in ths]
            circles.add(VMobject(color=col, stroke_width=3.6 if r2 == 0.5 else 1.8, stroke_opacity=op).set_points_smoothly(pts))

        line_c = Line(ptc(-0.35, 1.35), ptc(1.35, -0.35), color=GOLD, stroke_width=4.0)
        line_lbl = Text("x + y = 1", font=SANS, font_size=22, color=GOLD).next_to(ptc(1.15, -0.15), RIGHT, buff=0.12)

        self.play(Create(cx_ax), Create(cy_ax), Create(circles), Create(line_c), FadeIn(line_lbl), run_time=2.2)

        x_tr = ValueTracker(-0.15)

        def make_slider():
            xv = x_tr.get_value()
            yv = 1.0 - xv
            fv = xv**2 + yv**2
            hp = 4.0 * xv - 2.0
            pos = ptc(xv, yv)
            g = VGroup()
            g.add(Dot(pos, radius=0.13, color=CYAN).set_opacity(0.35))
            g.add(Dot(pos, radius=0.08, color=WHITE))
            # Gradient arrow (2x, 2y) scaled
            gn = math.hypot(2 * xv, 2 * yv) + 1e-6
            ux, uy = 2 * xv / gn * 0.55, 2 * yv / gn * 0.55
            g.add(Arrow(pos, ptc(xv + ux, yv + uy), buff=0, color=PINK, stroke_width=4.2))
            # Live readout
            col_hp = MINT if abs(hp) < 0.08 else CORAL
            txt = Text(
                f"x = {xv:+.2f}  ·  f = {fv:.2f}  ·  h'(x) = {hp:+.2f}",
                font=SANS, font_size=22, color=col_hp,
            ).move_to([0, 2.90, 0])
            g.add(txt)
            return g

        slider_dyn = always_redraw(make_slider)
        self.add(slider_dyn)
        self.play(x_tr.animate.set_value(1.15), run_time=10.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(0.50), run_time=7.0, rate_func=smooth)

        opt_ring = Circle(radius=0.22, color=MINT, stroke_width=3.5).move_to(ptc(0.5, 0.5))
        opt_lbl = Text("Tối ưu (0.5, 0.5) · f = 0.5", font=SANS, font_size=21, color=MINT).next_to(opt_ring, UR, buff=0.14)
        self.play(Create(opt_ring), FadeIn(opt_lbl), run_time=1.6)
        self.wait(11.0)

        self.remove(slider_dyn)
        self.play(FadeOut(Group(cap4, card4, cx_ax, cy_ax, circles, line_c, line_lbl, opt_ring, opt_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bộ ba công cụ Giải tích đa biến", color=MINT, size=26, y=3.65)
        summary = badge_box([
            ("1. Gradient ∇f(x): tổng hợp đạo hàm riêng → hướng tăng nhanh nhất.", CYAN, 22),
            ("2. Hessian ∇²f(x): đọc độ cong bậc hai (H ≻ 0 ⇒ lồi mạnh).", LAVENDER, 22),
            ("3. Quy tắc dây chuyền: lan truyền ngược & rút gọn ràng buộc.", GOLD, 22),
            ("• Kiểm tra cực tiểu: ∇f(x*) = 0  VÀ  Hessian H(x*) ≻ 0.", MINT, 22),
            ("• Bài học 00-01-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
