"""Manim 3D-neon reel (>= 3 min): Gradient & Directional Derivatives.
Lesson: 00-01-03 Gradient and Directional Derivatives (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 00-01-03 ────────────────────────────────
# f(x, y) = x^2 + 2 y^2 at p = (1, 1)
PX, PY = 1.0, 1.0
F_P = PX**2 + 2.0 * PY**2
GRAD = np.array([2.0 * PX, 4.0 * PY])
GRAD_NORM = float(np.linalg.norm(GRAD))
assert abs(F_P - 3.0) < 1e-9
assert abs(GRAD_NORM - 2.0 * math.sqrt(5.0)) < 1e-9
U_TEST = np.array([0.6, 0.8])
assert abs(float(GRAD @ U_TEST) - 4.4) < 1e-9
V_TANG = np.array([-2.0 / math.sqrt(5.0), 1.0 / math.sqrt(5.0)])
assert abs(float(GRAD @ V_TANG)) < 1e-9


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


class OptGradient(Scene):
    def construct(self):
        stars = make_starfield(90, seed=103)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~32s): Opening Hook + 3D-Neon Rotating Paraboloid f(x,y)=x²+2y²
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · GIẢI TÍCH ĐA BIẾN CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Gradient & Đạo hàm", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("theo hướng D_u f(x)", size=46, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Mặt paraboloid 3D: f(x, y) = x² + 2y²", color=SKY, size=27, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        az_tr = ValueTracker(0.45)

        def make_paraboloid():
            R = rot_matrix(elev=1.08, azim=az_tr.get_value())
            g = VGroup()
            # Glowing 3D contour ellipses z = c for c in [0.6, 1.5, 3.0, 5.0, 7.5]
            c_vals = [0.6, 1.5, 3.0, 5.0, 7.5]
            cols = [MINT, TEAL, GOLD, CYAN, LAVENDER]
            ths = np.linspace(0, 2 * math.pi, 65)
            for cv, col in zip(c_vals, cols):
                pts3 = np.stack([
                    np.sqrt(cv) * np.cos(ths),
                    np.sqrt(cv / 2.0) * np.sin(ths),
                    np.full_like(ths, (cv - 3.5) * 0.36),
                ], axis=1)
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.72, 0.35 + p[1] * 0.72, 0.0]) for p in rot]
                sw = 4.2 if abs(cv - 3.0) < 0.01 else 2.2
                g.add(VMobject(color=col, stroke_width=sw, stroke_opacity=0.88).set_points_smoothly(pts2))
            # Point p = (1, 1, f=3) on the gold level curve
            p3 = np.array([[1.0, 1.0, (3.0 - 3.5) * 0.36]]) @ R.T
            p2 = np.array([p3[0, 0] * 0.72, 0.35 + p3[0, 1] * 0.72, 0.0])
            g.add(Dot(p2, radius=0.14, color=GOLD).set_opacity(0.32))
            g.add(Dot(p2, radius=0.09, color=WHITE))
            return g

        surf_dyn = always_redraw(make_paraboloid)
        card1 = badge_box([
            ("Ví dụ trọng tâm của bài học:  f(x, y) = x² + 2y²", GOLD, 23),
            ("• Tại điểm p = (1, 1):   f(1, 1) = 3  (đường mức màu vàng).", WHITE, 21),
            ("• Gradient:  ∇f(1, 1) = (2x, 4y)ᵀ = (2, 4)ᵀ.", CYAN, 21),
            ("• Độ lớn độ dốc cực đại:  ‖∇f(1, 1)‖ = 2√5 ≈ 4.472.", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.add(surf_dyn)
        self.play(FadeIn(card1, shift=UP * 0.15), run_time=1.4)
        self.play(az_tr.animate.set_value(0.45 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.wait(3.5)

        self.remove(surf_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~48s): Live 360° Directional Sweep D_u f = ‖∇f‖ cos θ
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Quét 360° hướng đơn vị u(θ) tại p = (1, 1)", color=CYAN, size=27, y=4.05)
        self.play(FadeIn(cap2), run_time=1.0)

        # 2D level-set map inside stage: x in [-2.6, 2.6], y in [-2.6, 2.6]
        def pt2d(x, y):
            return np.array([x * 0.92, 0.35 + y * 0.92, 0.0])

        ellipses = VGroup()
        ths = np.linspace(0, 2 * math.pi, 90)
        for cv, col, op in [(0.75, MINT, 0.35), (1.5, TEAL, 0.45), (3.0, GOLD, 0.95), (5.0, SKY, 0.45)]:
            pts = [pt2d(math.sqrt(cv) * math.cos(t), math.sqrt(cv / 2.0) * math.sin(t)) for t in ths]
            ellipses.add(VMobject(color=col, stroke_width=3.2 if cv == 3.0 else 1.8, stroke_opacity=op).set_points_smoothly(pts))

        p_dot = Dot(pt2d(1.0, 1.0), radius=0.10, color=WHITE)
        grad_ang = math.atan2(4.0, 2.0)
        g_vec = Arrow(
            pt2d(1.0, 1.0),
            pt2d(1.0 + 1.15 * math.cos(grad_ang), 1.0 + 1.15 * math.sin(grad_ang)),
            buff=0, color=CYAN, stroke_width=4.5, max_tip_length_to_length_ratio=0.18,
        )
        g_lbl = Text("∇f = (2, 4)", font=SANS, font_size=20, color=CYAN).move_to(pt2d(1.78, 2.22))

        self.play(Create(ellipses), FadeIn(p_dot), GrowArrow(g_vec), FadeIn(g_lbl), run_time=1.8)

        theta_tr = ValueTracker(0.0)  # angle relative to grad_ang

        def make_dir_sweep():
            dth = theta_tr.get_value()
            ang = grad_ang + dth
            ux, uy = math.cos(ang), math.sin(ang)
            du = float(GRAD[0] * ux + GRAD[1] * uy)
            u_col = MINT if du > 0.25 else (CORAL if du < -0.25 else GOLD)
            u_arrow = Arrow(
                pt2d(1.0, 1.0), pt2d(1.0 + 1.10 * ux, 1.0 + 1.10 * uy),
                buff=0, color=u_col, stroke_width=4.2, max_tip_length_to_length_ratio=0.18,
            )
            deg = (math.degrees(dth) % 360.0)
            readout = Text(
                f"θ = {deg:5.1f}°   |   D_u f(1,1) = {du:+.3f}",
                font=SANS, font_size=23, color=u_col,
            ).move_to([0, -2.92, 0])

            # Mini gauge bar inside bottom card top
            return VGroup(u_arrow, readout)

        dir_dyn = always_redraw(make_dir_sweep)
        card2 = badge_box([
            ("Công thức hình học:  D_u f(p) = ∇f(p)ᵀ u = ‖∇f‖ cos θ", GOLD, 22),
            ("• u = (3/5, 4/5)    ⇒  D_u f = +4.400  (tăng gần tối đa)", MINT, 21),
            ("• v = (−2/√5, 1/√5) ⇒  D_v f =  0.000  (tiếp tuyến đường mức)", GOLD, 21),
            ("• u* = −∇f / ‖∇f‖  ⇒  D_u* f = −4.472 (giảm nhanh nhất!)", CORAL, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.add(dir_dyn)
        self.play(FadeIn(card2, shift=UP * 0.15), run_time=1.3)
        self.wait(2.5)
        # Pause at u = (3/5, 4/5) -> angle atan2(4,3) - atan2(4,2)
        a_u = math.atan2(4.0, 3.0) - grad_ang
        self.play(theta_tr.animate.set_value(a_u), run_time=3.5)
        self.wait(3.5)
        # Sweep to tangent (90 deg)
        self.play(theta_tr.animate.set_value(math.pi / 2.0), run_time=6.0, rate_func=smooth)
        self.wait(4.5)
        # Sweep to steepest descent (180 deg)
        self.play(theta_tr.animate.set_value(math.pi), run_time=6.5, rate_func=smooth)
        self.wait(5.5)
        # Complete full 360° rotation
        self.play(theta_tr.animate.set_value(2.0 * math.pi), run_time=10.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(dir_dyn)
        self.play(FadeOut(Group(cap2, p_dot, g_vec, g_lbl, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Orthogonality to Level Curve x² + 2y² = 3
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Gradient luôn vuông góc với đường mức", color=GOLD, size=27, y=4.05)
        self.play(FadeIn(cap3), run_time=1.0)

        phi_tr = ValueTracker(math.atan2(1.0 * math.sqrt(2.0), 1.0))

        def make_ortho():
            phi = phi_tr.get_value()
            x = math.sqrt(3.0) * math.cos(phi)
            y = math.sqrt(1.5) * math.sin(phi)
            gx, gy = 2.0 * x, 4.0 * y
            gn = math.hypot(gx, gy)
            nx, ny = gx / gn, gy / gn
            tx, ty = -ny, nx
            p = pt2d(x, y)
            a_n = Arrow(p, pt2d(x + 0.95 * nx, y + 0.95 * ny), buff=0, color=CYAN, stroke_width=4.2, max_tip_length_to_length_ratio=0.18)
            a_t = Arrow(p, pt2d(x + 0.95 * tx, y + 0.95 * ty), buff=0, color=GOLD, stroke_width=3.8, max_tip_length_to_length_ratio=0.18)
            # Small right-angle marker
            s = 0.20
            c1 = pt2d(x + s * nx, y + s * ny)
            c2 = pt2d(x + s * (nx + tx), y + s * (ny + ty))
            c3 = pt2d(x + s * tx, y + s * ty)
            sq = VMobject(color=WHITE, stroke_width=2.0).set_points_as_corners([c1, c2, c3])
            dot = Dot(p, radius=0.09, color=WHITE)
            info = Text(f"Điểm ({x:+.2f}, {y:+.2f})  |  ∇f · v = 0.000 (90°)", font=SANS, font_size=22, color=GOLD).move_to([0, -2.92, 0])
            return VGroup(a_n, a_t, sq, dot, info)

        ortho_dyn = always_redraw(make_ortho)
        card3 = badge_box([
            ("Vì sao ∇f(x) luôn vuông góc đường mức f(x) = c?", GOLD, 23),
            ("• Đi dọc theo đường mức:  f(x(t)) = c  (hằng số).", WHITE, 21),
            ("• Lấy đạo hàm theo t:  ∇f(x(t))ᵀ · x'(t) = 0.", CYAN, 21),
            ("• ⇒ Gradient luôn trực giao với tiếp tuyến tại mọi điểm!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.add(ortho_dyn)
        self.play(FadeIn(card3, shift=UP * 0.15), run_time=1.3)
        self.play(phi_tr.animate.set_value(phi_tr.get_value() + 2.0 * math.pi), run_time=30.0, rate_func=linear)
        self.wait(7.0)

        self.remove(ortho_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Descent Half-Space & Steepest Descent Path
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Nửa mặt phẳng giảm & Đường hạ dốc nhanh nhất", color=MINT, size=26, y=4.05)
        self.play(FadeIn(cap4), run_time=1.0)

        # Compute exact steepest descent with exact line search on f(x,y)=x^2+2y^2 from (1.6, 1.0)
        pts_gd = [np.array([1.6, 1.0])]
        for _ in range(7):
            x, y = pts_gd[-1]
            gx, gy = 2.0 * x, 4.0 * y
            # Exact line search alpha = (gx^2 + gy^2) / (2*(gx^2 + 2*gy^2))
            alpha = (gx * gx + gy * gy) / (2.0 * (gx * gx + 2.0 * gy * gy))
            pts_gd.append(np.array([x - alpha * gx, y - alpha * gy]))

        card4 = badge_box([
            ("Điều kiện hướng giảm (Descent Direction):", MINT, 23),
            ("• Mọi vector d thỏa  ∇f(x)ᵀ d < 0  đều làm f giảm.", WHITE, 21),
            ("• Chọn d = −∇f(x) cho tốc độ giảm cục bộ nhanh nhất.", CYAN, 21),
            ("• Quỹ đạo cắt vuông góc từng đường mức elip về (0, 0)!", GOLD, 21),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(FadeIn(card4, shift=UP * 0.15), run_time=1.3)

        path_grp = VGroup()
        cur_dot = Dot(pt2d(*pts_gd[0]), radius=0.11, color=CORAL)
        self.play(FadeIn(cur_dot), run_time=0.8)
        for k in range(len(pts_gd) - 1):
            a = pt2d(*pts_gd[k])
            b = pt2d(*pts_gd[k + 1])
            seg = Arrow(a, b, buff=0.03, color=MINT, stroke_width=3.8, max_tip_length_to_length_ratio=0.22)
            path_grp.add(seg)
            fv = pts_gd[k + 1][0]**2 + 2.0 * pts_gd[k + 1][1]**2
            step_txt = Text(f"Bước {k+1}:  f(x) = {fv:.4f}", font=SANS, font_size=22, color=MINT).move_to([0, -2.92, 0])
            self.play(GrowArrow(seg), cur_dot.animate.move_to(b), FadeIn(step_txt), run_time=2.8)
            self.wait(1.0)
            if k < len(pts_gd) - 2:
                self.remove(step_txt)

        self.wait(6.5)
        self.play(FadeOut(Group(cap4, stage, ellipses, path_grp, cur_dot, step_txt, card4)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~28s): Closing Summary
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tổng kết · Hình học của Gradient", color=GOLD, size=29, y=3.85)
        summary = badge_box([
            ("1. Đạo hàm theo hướng:  D_u f(x) = ∇f(x)ᵀ u = ‖∇f‖ cos θ", CYAN, 22),
            ("2. Tăng nhanh nhất:     u = +∇f / ‖∇f‖  (+‖∇f‖)", MINT, 22),
            ("3. Giảm nhanh nhất:     u* = −∇f / ‖∇f‖ (−‖∇f‖)", CORAL, 22),
            ("4. Trực giao đường mức: ∇f(x) ⊥ tiếp tuyến f(x) = c", GOLD, 22),
            ("5. Hướng giảm hợp lệ:   ∇f(x)ᵀ d < 0  (góc tù với ∇f)", LAVENDER, 22),
        ], y=-0.35, w=8.2, h=5.4, accent=CYAN)
        footer = Text("Tự học Tối ưu hóa cho Khoa học Dữ liệu · Chương 0", font=SERIF, font_size=24, color=CYAN).move_to([0, -5.25, 0])

        self.play(FadeIn(cap5), FadeIn(summary, shift=UP * 0.2), FadeIn(footer), run_time=2.0)
        self.wait(24.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary, footer)), run_time=1.5)
