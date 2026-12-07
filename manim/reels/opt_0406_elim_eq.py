"""Manim 3D-neon reel (>= 3 min): Eliminating Equality Constraints — Nullspace Parametrization x = Fz + x0.
Lesson: 04-06 Eliminating Equality Constraints (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-06 ───────────────────────────────────
# min_{x in R^3} f(x) = x1^2 + 2*x2^2 + x3^2  s.t. x1 + x2 + x3 = 3, x1 - x3 = 1
# Particular solution: x0 = (1, 2, 0)^T
# Nullspace basis: F = (1, -2, 1)^T  (AF = 0)
# Parametrization: x(z) = (1 + z, 2 - 2z, z)^T
# Reduced 1D quadratic: f~(z) = 10*z^2 - 14*z + 9
# f~'(z) = 20*z - 14 = 0 => z* = 0.7
# Recovered 3D optimum: x* = (1.7, 0.6, 0.7), f* = 4.1
x0 = np.array([1.0, 2.0, 0.0])
F_vec = np.array([1.0, -2.0, 1.0])
z_star = 0.7
x_star = x0 + z_star * F_vec
f_star = x_star[0]**2 + 2.0 * x_star[1]**2 + x_star[2]**2
assert abs(x_star[0] + x_star[1] + x_star[2] - 3.0) < 1e-9
assert abs(x_star[0] - x_star[2] - 1.0) < 1e-9
assert abs(f_star - 4.1) < 1e-9
assert abs((10.0 * z_star**2 - 14.0 * z_star + 9.0) - 4.1) < 1e-9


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


def fit_readout(txt, color, y=-2.22, max_w=5.25, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptElimEquality(Scene):
    def construct(self):
        stars = make_starfield(90, seed=406)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-06 LOẠI BỎ RÀNG BUỘC ĐẲNG THỨC", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Khử Ràng Buộc Ax = b", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tham Số Hóa Hạt Nhân x = Fz + x₀ (3D → 1D)", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Center 3D coordinates around (1.5, 1.0, 0.5) so the line sits nicely in frame
        ctr3 = np.array([1.5, 1.0, 0.5])

        # Two constraint planes around the intersection line x(z) = (1+z, 2-2z, z):
        # Plane 1: x1 + x2 + x3 = 3 (normal (1,1,1), orthogonal tangent u1 = (1,0,-1))
        # Plane 2: x1 - x3 = 1      (normal (1,0,-1), orthogonal tangent u2 = (0,1,0))
        def plane_quad(u_dir, half_w=1.15):
            pa = x0 + (-0.4) * F_vec - half_w * u_dir
            pb = x0 + (1.6) * F_vec - half_w * u_dir
            pc = x0 + (1.6) * F_vec + half_w * u_dir
            pd = x0 + (-0.4) * F_vec + half_w * u_dir
            return np.array([pa, pb, pc, pd]) - ctr3

        p1_3d = plane_quad(np.array([0.75, 0.0, -0.75]), half_w=1.0)
        p2_3d = plane_quad(np.array([0.0, 1.0, 0.0]), half_w=1.0)
        line_a3 = (x0 + (-0.45) * F_vec) - ctr3
        line_b3 = (x0 + (1.65) * F_vec) - ctr3
        x0_3 = x0 - ctr3
        x0_f3 = (x0 + 0.65 * F_vec) - ctr3

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Two 3D Planes Intersecting Along Line x = Fz + x0
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Giao hai mặt phẳng Ax = b là đường thẳng x = Fz + x₀", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học trong ℝ³ · min x₁² + 2x₂² + x₃²:", GOLD, 21),
            ("• Hai mặt phẳng:  x₁ + x₂ + x₃ = 3   và   x₁ − x₃ = 1.", WHITE, 20),
            ("• Nghiệm riêng:   x₀ = (1, 2, 0)ᵀ   (thỏa Ax₀ = b).", CYAN, 20),
            ("• Cơ sở hạt nhân: F = (1, −2, 1)ᵀ   (AF = 0)  ⇒  x(z) = Fz + x₀.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        az1 = ValueTracker(0.45)

        def make_planes_3d():
            az = az1.get_value()
            R = rot_matrix(elev=1.05, azim=az)
            s = 0.88
            def proj(v):
                r = v @ R.T
                return np.array([r[0] * s, 0.35 + r[1] * s, 0.0])
            q1 = Polygon(*[proj(v) for v in p1_3d], fill_color=CYAN, fill_opacity=0.16, stroke_color=CYAN, stroke_width=2.2)
            q2 = Polygon(*[proj(v) for v in p2_3d], fill_color=LAVENDER, fill_opacity=0.16, stroke_color=LAVENDER, stroke_width=2.2)
            ln = Line(proj(line_a3), proj(line_b3), color=GOLD, stroke_width=5.0)
            d0 = Dot(proj(x0_3), radius=0.11, color=MINT)
            arr_f = Arrow(proj(x0_3), proj(x0_f3), buff=0, color=PINK, stroke_width=4.2, max_tip_length_to_length_ratio=0.22)
            l0 = Text("x₀=(1,2,0)", font=SANS, font_size=16, color=MINT).next_to(d0, UP + LEFT, buff=0.08)
            lf = Text("F=(1,−2,1)", font=SANS, font_size=16, color=PINK).next_to(arr_f.get_end(), RIGHT, buff=0.08)
            read = fit_readout("Mọi điểm trên đường vàng đều thỏa Ax = b với mọi z ∈ ℝ!", GOLD)
            return VGroup(q1, q2, ln, d0, arr_f, l0, lf, read)

        pl_obj = always_redraw(make_planes_3d)
        self.add(pl_obj)
        self.play(az1.animate.set_value(0.45 + 3.5 * math.pi), run_time=35.0, rate_func=linear)
        self.wait(3.5)
        self.remove(pl_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Sliding x(z) Along 3D Line Checking Ax = b Live
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Trượt z ∈ ℝ dọc đường thẳng x(z) = (1+z, 2−2z, z)", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Kiểm chứng trực tiếp x(z) = (1+z, 2−2z, z):", GOLD, 21),
            ("• x₁ + x₂ + x₃ = (1+z) + (2−2z) + z = 3  (LUÔN ĐÚNG!).", MINT, 20),
            ("• x₁ − x₃ = (1+z) − z = 1  (LUÔN ĐÚNG!).", CYAN, 20),
            ("• Bài toán 3D có 2 ràng buộc nay chỉ còn 1 biến tự do z ∈ ℝ!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        z_tr = ValueTracker(-0.35)
        az2 = ValueTracker(0.75)

        def make_slide_3d():
            z = z_tr.get_value()
            az = az2.get_value()
            R = rot_matrix(elev=1.05, azim=az)
            s = 0.88
            def proj(v):
                r = v @ R.T
                return np.array([r[0] * s, 0.35 + r[1] * s, 0.0])
            ln = Line(proj(line_a3), proj(line_b3), color=TEAL, stroke_width=4.2)
            # Tick marks at z = 0, 0.7, 1.0
            d_x0 = Dot(proj(x0_3), radius=0.08, color=WHITE)
            xv = x0 + z * F_vec
            fv = xv[0]**2 + 2.0 * xv[1]**2 + xv[2]**2
            pv = proj(xv - ctr3)
            at_opt = abs(z - z_star) < 0.04
            col = GOLD if at_opt else CYAN
            dz = Dot(pv, radius=0.125, color=col)
            ring = Circle(radius=0.24, color=col, stroke_width=2.6).move_to(pv)
            tag_x = Text(f"x=({xv[0]:.1f},{xv[1]:.1f},{xv[2]:.1f})", font=SANS, font_size=17, color=col).next_to(dz, UP + RIGHT, buff=0.10)
            read = fit_readout(f"z={z:+.2f}  ·  f(x(z)) = {fv:.2f}  ·  Σ=3.0, x₁−x₃=1.0 ✓", col)
            return VGroup(ln, d_x0, dz, ring, tag_x, read)

        sl3d = always_redraw(make_slide_3d)
        self.add(sl3d)
        self.play(z_tr.animate.set_value(1.50), az2.animate.set_value(0.75 + 1.5 * math.pi), run_time=15.0, rate_func=smooth)
        self.play(z_tr.animate.set_value(0.70), az2.animate.set_value(0.75 + 2.5 * math.pi), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(z_tr.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        self.play(z_tr.animate.set_value(0.70), run_time=4.0, rate_func=smooth)
        self.remove(sl3d)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): 1D Unconstrained Parabola f~(z) = 10z^2 - 14z + 9
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Giải parabol 1 biến không ràng buộc f̃(z) = 10z²−14z+9", color=MINT, size=21, y=4.08)
        card3 = badge_box([
            ("Thay x(z) vào hàm mục tiêu (không cần nhân tử Lagrange!):", GOLD, 20),
            ("• f̃(z) = (1+z)² + 2(2−2z)² + z² = 10z² − 14z + 9.", CYAN, 20),
            ("• Đạo hàm:  f̃'(z) = 20z − 14 = 0  ⇒  z* = 0.7,  f* = 4.1.", MINT, 20),
            ("• Khôi phục ℝ³:  x* = F(0.7) + x₀ = (1.7, 0.6, 0.7)ᵀ ✓", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt_p(z, val):
            px = -1.65 + z * 2.15
            py = -1.75 + val * 0.28
            return np.array([px, py, 0.0])

        ax_z = Arrow(pt_p(-0.45, 0), pt_p(1.90, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_f = Arrow(pt_p(0, -0.5), pt_p(0, 16.5), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lz = Text("z", font=SANS, font_size=19, color=WHITE).next_to(ax_z.get_end(), DOWN, buff=0.08)
        lfv = Text("f̃(z)", font=SANS, font_size=19, color=WHITE).next_to(ax_f.get_end(), RIGHT, buff=0.08)

        zs_p = np.linspace(-0.35, 1.75, 100)
        pts_p = [pt_p(z, 10.0 * z * z - 14.0 * z + 9.0) for z in zs_p]
        crv_p = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts_p)
        glow_p = VMobject(color=CYAN, stroke_width=10.5, stroke_opacity=0.16).set_points_smoothly(pts_p)
        d_pmin = Dot(pt_p(0.7, 4.1), radius=0.105, color=GOLD)
        l_pmin = Text("z*=0.7, f*=4.1", font=SANS, font_size=17, color=GOLD).next_to(d_pmin, DOWN, buff=0.14)
        base_p = VGroup(ax_z, ax_f, lz, lfv, glow_p, crv_p, d_pmin, l_pmin)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base_p), run_time=1.6)

        zp_tr = ValueTracker(-0.25)

        def make_parab_probe():
            z = zp_tr.get_value()
            fv = 10.0 * z * z - 14.0 * z + 9.0
            sl = 20.0 * z - 14.0
            p = pt_p(z, fv)
            at_opt = abs(z - 0.7) < 0.04
            col = GOLD if at_opt else MINT
            # Local tangent segment of half-width dz = 0.35
            dz = 0.35
            t0 = pt_p(z - dz, fv - sl * dz)
            t1 = pt_p(z + dz, fv + sl * dz)
            tang = Line(t0, t1, color=col, stroke_width=3.8)
            dp = Dot(p, radius=0.11, color=col)
            read = fit_readout(f"z={z:+.2f}  ·  f̃(z)={fv:.2f}  ·  f̃'(z)={sl:+.1f}", col)
            return VGroup(tang, dp, read)

        p_probe = always_redraw(make_parab_probe)
        self.add(p_probe)
        self.play(zp_tr.animate.set_value(1.65), run_time=14.0, rate_func=smooth)
        self.play(zp_tr.animate.set_value(0.70), run_time=11.0, rate_func=smooth)
        self.wait(4.5)
        self.play(zp_tr.animate.set_value(0.05), run_time=5.0, rate_func=smooth)
        self.play(zp_tr.animate.set_value(0.70), run_time=4.5, rate_func=smooth)
        self.remove(p_probe)
        self.play(FadeOut(Group(cap3, card3, base_p)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~36s): 3D Neon Ellipsoid f(x) = 4.1 Kissing Line at x*
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Đường x(z) tiếp xúc elipsoid f(x) = 4.1 tại x*", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Bảo toàn tính lồi & Đánh đổi độ thưa trong thực tế:", GOLD, 21),
            ("• Hợp thành affine f(Fz+x₀), gᵢ(Fz+x₀) luôn giữ nguyên tính lồi ✓", MINT, 20),
            ("• Giảm số chiều biến từ n xuống n − rank(A) (ở đây 3 → 1).", CYAN, 20),
            ("• Lưu ý bài toán rất lớn: A thưa nhưng F thường DÀY ĐẶC (dense)!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az4 = ValueTracker(0.25)
        # Ellipsoid x1^2 + 2*x2^2 + x3^2 = 4.1 centered at origin -> radii (sqrt(4.1), sqrt(2.05), sqrt(4.1))
        rx_e, ry_e, rz_e = math.sqrt(4.1), math.sqrt(2.05), math.sqrt(4.1)
        th_e = np.linspace(0, 2 * math.pi, 44, endpoint=False)
        ell_rings = [
            np.column_stack([rx_e * math.cos(lat) * np.cos(th_e), ry_e * math.cos(lat) * np.sin(th_e), np.full_like(th_e, rz_e * math.sin(lat))])
            for lat in (-0.55, 0.0, 0.55)
        ]
        # Line x(z) in origin-centered coords
        el_a = x0 + (-0.35) * F_vec
        el_b = x0 + (1.55) * F_vec

        def make_ellipsoid():
            az = az4.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            s = 0.72
            def proj(v):
                r = v @ R.T
                return np.array([r[0] * s, 0.35 + r[1] * s, 0.0])
            g = VGroup()
            for r3, col in zip(ell_rings, (TEAL, CYAN, LAVENDER)):
                pts2 = [proj(v) for v in r3]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.78).set_points_smoothly(pts2))
            # Meridian ring
            mer3 = np.column_stack([rx_e * np.cos(th_e), np.zeros_like(th_e), rz_e * np.sin(th_e)])
            mpts2 = [proj(v) for v in mer3]
            mpts2.append(mpts2[0])
            g.add(VMobject(color=PINK, stroke_width=2.8, stroke_opacity=0.65).set_points_smoothly(mpts2))
            # Constraint line tangent at x_star
            g.add(Line(proj(el_a), proj(el_b), color=GOLD, stroke_width=4.6))
            pxs = proj(x_star)
            g.add(Dot(pxs, radius=0.125, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.6).move_to(pxs))
            return g

        el_obj = always_redraw(make_ellipsoid)
        self.add(el_obj)
        self.play(az4.animate.set_value(0.25 + 4.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(3.8)
        self.remove(el_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Loại bỏ Ràng buộc Đẳng thức Ax = b", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("• Tham số hóa:  Ax = b  ⇔  x = Fz + x₀  (Ax₀ = b, col(F) = null(A)).", GOLD, 19),
            ("• Bài toán mới: min_z f(Fz + x₀)   s.t.   gᵢ(Fz + x₀) ≤ 0.", CYAN, 20),
            ("• Bảo toàn tính lồi hoàn toàn nhờ hợp thành với ánh xạ affine.", MINT, 20),
            ("• Ví dụ 04-06:  z* = 0.7  →  x* = (1.7, 0.6, 0.7),  f* = 4.1.", LAVENDER, 20),
            ("• Bài học 04-06 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
