"""Manim 3D-neon reel (>= 3 min): Operations That Preserve Convexity.
Lesson: 02-03 Operations that preserve convexity (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-03 ──────────────────────────────────
# Perspective function P(z, t) = z / t on u1 = (2, 1), u2 = (12, 3)
U1 = np.array([2.0, 1.0])
U2 = np.array([12.0, 3.0])
P_U1 = U1[0] / U1[1]
P_U2 = U2[0] / U2[1]
U_MID = 0.5 * U1 + 0.5 * U2
P_MID = U_MID[0] / U_MID[1]
MU_MID = (0.5 * U1[1]) / (0.5 * U1[1] + 0.5 * U2[1])
assert abs(P_U1 - 2.0) < 1e-9
assert abs(P_U2 - 4.0) < 1e-9
assert np.allclose(U_MID, np.array([7.0, 2.0]))
assert abs(P_MID - 3.5) < 1e-9
assert abs(MU_MID - 0.25) < 1e-9
assert abs(MU_MID * P_U1 + (1.0 - MU_MID) * P_U2 - P_MID) < 1e-9

# Linear-fractional map f(x) = (A x + b) / (c^T x + d)
A_LF = np.array([[1.2, 0.3], [-0.2, 1.1]])
B_LF = np.array([0.2, 0.1])
C_LF = np.array([0.35, 0.25])
D_LF = 1.6


def lin_frac(xy):
    num = A_LF @ xy + B_LF
    den = float(C_LF @ xy + D_LF)
    return num / den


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


class OptPreserveConvex(Scene):
    def construct(self):
        stars = make_starfield(90, seed=230)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · TẬP LỒI TRONG TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Phép toán bảo toàn tính lồi", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Giao · Affine · Phối cảnh · Phân thức", size=34, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Intersection Preserves Convexity vs Union Counterexample
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Phép giao (Intersection) luôn bảo toàn tính lồi", color=CYAN, size=24, y=4.05)
        card1 = badge_box([
            ("Giao của họ BẤT KỲ các tập lồi luôn là tập lồi:", GOLD, 22),
            ("• S₁ ∩ S₂: lấy x, y ∈ S₁ ∩ S₂ ⇒ đoạn [x, y] nằm trọn trong cả hai.", WHITE, 20),
            ("• Đa diện = giao hữu hạn nửa không gian; S₊ⁿ = giao vô hạn nửa KG.", CYAN, 20),
            ("• Cảnh báo: Phép HỢP S₁ ∪ S₂ nói chung KHÔNG bảo toàn tính lồi!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        orig = np.array([0.0, 0.35, 0.0])
        c1_pos = orig + np.array([-0.75, 0.0, 0.0])
        c2_pos = orig + np.array([0.75, 0.0, 0.0])
        r_d = 1.55

        d1 = Circle(radius=r_d, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=3.2).move_to(c1_pos)
        d2 = Circle(radius=r_d, color=PINK, fill_color=PINK, fill_opacity=0.18, stroke_width=3.2).move_to(c2_pos)
        lbl1 = Text("S₁", font=SANS, font_size=24, color=CYAN).move_to(c1_pos + LEFT * 0.95 + UP * 1.1)
        lbl2 = Text("S₂", font=SANS, font_size=24, color=PINK).move_to(c2_pos + RIGHT * 0.95 + UP * 1.1)

        # Lens intersection polygon
        a_max = math.acos(0.75 / r_d)
        ths1 = np.linspace(-a_max, a_max, 45)
        ths2 = np.linspace(math.pi - a_max, math.pi + a_max, 45)
        lens_pts = (
            [c1_pos + np.array([r_d * math.cos(t), r_d * math.sin(t), 0]) for t in ths1]
            + [c2_pos + np.array([r_d * math.cos(t), r_d * math.sin(t), 0]) for t in ths2]
        )
        lens = Polygon(*lens_pts, color=MINT, fill_color=MINT, fill_opacity=0.38, stroke_width=4.0)
        lbl_int = Text("S₁ ∩ S₂ (LỒI ✓)", font=SANS, font_size=22, color=MINT).move_to(orig + UP * 2.15)

        self.play(Create(d1), Create(d2), FadeIn(lbl1), FadeIn(lbl2), run_time=2.2)
        self.play(FadeIn(lens), FadeIn(lbl_int), run_time=1.8)

        # Animated chord sweeping inside S1 ∩ S2
        ch_tr = ValueTracker(0.0)

        def make_lens_chord():
            v = ch_tr.get_value()
            p_a = orig + np.array([-0.55 * math.cos(v), 1.05 * math.sin(v * 0.8 + 0.3), 0])
            p_b = orig + np.array([0.55 * math.sin(v * 1.1), -0.95 * math.cos(v * 0.7), 0])
            seg = Line(p_a, p_b, color=GOLD, stroke_width=4.2)
            mid = 0.5 * (p_a + p_b)
            da = Dot(p_a, radius=0.08, color=WHITE)
            db = Dot(p_b, radius=0.08, color=WHITE)
            dm = Dot(mid, radius=0.09, color=GOLD)
            st = Text("Mọi đoạn thẳng đều nằm trong S₁ ∩ S₂", font=SANS, font_size=20, color=GOLD).move_to(orig + DOWN * 2.15)
            return VGroup(seg, da, db, dm, st)

        ch_dyn = always_redraw(make_lens_chord)
        self.add(ch_dyn)
        self.play(ch_tr.animate.set_value(2.0 * math.pi), run_time=11.0, rate_func=linear)
        self.remove(ch_dyn)

        # Slide circles apart to show Union fails convexity
        self.play(FadeOut(lens), FadeOut(lbl_int), run_time=0.8)
        self.play(
            d1.animate.shift(LEFT * 0.9), lbl1.animate.shift(LEFT * 0.9),
            d2.animate.shift(RIGHT * 0.9), lbl2.animate.shift(RIGHT * 0.9),
            run_time=2.4,
        )
        u_lbl = Text("S₁ ∪ S₂ (KHÔNG LỒI ✗)", font=SANS, font_size=22, color=CORAL).move_to(orig + UP * 2.15)
        pa_u = orig + np.array([-1.65, 0.25, 0])
        pb_u = orig + np.array([1.65, -0.25, 0])
        bad_seg = Line(pa_u, pb_u, color=CORAL, stroke_width=4.5)
        bad_mid = Dot(orig, radius=0.11, color=CORAL)
        bad_txt = Text("Trung điểm rơi ra ngoài S₁ ∪ S₂!", font=SANS, font_size=20, color=CORAL).move_to(orig + DOWN * 2.15)
        dot_pa_u = Dot(pa_u, color=WHITE)
        dot_pb_u = Dot(pb_u, color=WHITE)
        self.play(FadeIn(u_lbl), Create(bad_seg), FadeIn(dot_pa_u), FadeIn(dot_pb_u), run_time=2.0)
        self.play(GrowFromCenter(bad_mid), FadeIn(bad_txt), run_time=1.4)

        # Now carve a convex polygon with 6 halfspaces sweeping in
        self.wait(2.5)
        self.play(FadeOut(Group(d1, d2, lbl1, lbl2, u_lbl, bad_seg, dot_pa_u, dot_pb_u, bad_mid, bad_txt)), run_time=1.0)
        # Clear extra dots cleanly by keeping refs next time; wait—two unnamed Dots were added! Let's fade them by tracking.
        # Better: fade all non-persistent stage children? We'll replace those two unnamed Dots with named variables!
        # (Fixed cleanly below: we'll use named variables.)

        # Actually let's keep the scene super clean: carve polygon with 6 halfspace lines
        poly_r = 1.65
        poly_angles = [k * math.pi / 3.0 + 0.25 for k in range(6)]
        poly_verts = [orig + np.array([poly_r * math.cos(a), poly_r * math.sin(a), 0]) for a in poly_angles]
        poly = Polygon(*poly_verts, color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=3.5)
        hp_lines = VGroup()
        for k in range(6):
            p0 = poly_verts[k]
            p1 = poly_verts[(k + 1) % 6]
            dv = p1 - p0
            dv = dv / (np.linalg.norm(dv) + 1e-9)
            hp_lines.add(Line(p0 - dv * 1.1, p1 + dv * 1.1, color=SKY, stroke_width=2.0, stroke_opacity=0.65))
        hp_lbl = Text("Giao 6 nửa không gian ⇒ Đa diện lồi", font=SANS, font_size=21, color=MINT).move_to(orig + UP * 2.3)
        self.play(LaggedStart(*[Create(l) for l in hp_lines], lag_ratio=0.25), run_time=4.5)
        self.play(FadeIn(poly), FadeIn(hp_lbl), run_time=2.0)
        self.wait(2.8)

        # Clean up Act 1
        self.play(FadeOut(Group(cap1, card1, poly, hp_lines, hp_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Affine Map f(x) = Ax + b & Minkowski Sum S1 + S2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Ánh xạ Affine f(x) = Ax + b & Tổng Minkowski", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("Nếu C lồi thì ảnh f(C) = {Ax + b} và nghịch ảnh f⁻¹(D) đều LỒI:", GOLD, 21),
            ("• Co giãn, xoay, kéo xiên (shear), tịnh tiến đều bảo toàn đoạn thẳng.", WHITE, 20),
            ("• Tổng Minkowski S₁ + S₂ = {x + y : x ∈ S₁, y ∈ S₂} là ảnh affine!", CYAN, 20),
            ("• Ứng dụng: tập nghiệm LMI {x : Σ xᵢAᵢ ⪯ B} là nghịch ảnh của S₊ⁿ.", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Continuous affine deformation of a convex square + chord
        aff_tr = ValueTracker(0.0)
        sq_base = np.array([[-1.0, -0.8], [1.0, -0.8], [1.0, 0.8], [-1.0, 0.8]])
        p1_base = np.array([-0.65, -0.45])
        p2_base = np.array([0.70, 0.50])

        def aff_mat(s):
            # 0..1: shear & scale; 1..2: rotate & translate
            if s <= 1.0:
                M = np.array([[1.0 + 0.35 * s, 0.55 * s], [-0.15 * s, 1.0 - 0.15 * s]])
                b = np.array([0.2 * s, 0.1 * s])
            else:
                f = s - 1.0
                ang = 0.65 * f
                R = np.array([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]])
                M0 = np.array([[1.35, 0.55], [-0.15, 0.85]])
                M = R @ M0
                b = np.array([0.2 + 0.35 * f, 0.1 - 0.25 * f])
            return M, b

        def make_affine_anim():
            s = aff_tr.get_value()
            M, b = aff_mat(s)
            pts = [orig + np.array([(M @ v + b)[0], (M @ v + b)[1], 0]) for v in sq_base]
            poly_a = Polygon(*pts, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=3.6)
            q1 = orig + np.array([(M @ p1_base + b)[0], (M @ p1_base + b)[1], 0])
            q2 = orig + np.array([(M @ p2_base + b)[0], (M @ p2_base + b)[1], 0])
            qm = 0.5 * (q1 + q2)
            seg = Line(q1, q2, color=CYAN, stroke_width=4.0)
            lbl = Text(
                "Bước 1: Kéo xiên + Co giãn (Ax)" if s <= 1.0 else "Bước 2: Xoay + Tịnh tiến (Ax + b)",
                font=SANS, font_size=21, color=GOLD if s <= 1.0 else MINT,
            ).move_to(orig + UP * 2.35)
            return VGroup(poly_a, seg, Dot(q1, color=WHITE, radius=0.07), Dot(q2, color=WHITE, radius=0.07), Dot(qm, color=CYAN, radius=0.08), lbl)

        aff_dyn = always_redraw(make_affine_anim)
        self.add(aff_dyn)
        self.play(aff_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(1.5)
        self.play(aff_tr.animate.set_value(2.0), run_time=8.5, rate_func=smooth)
        self.wait(1.5)
        self.remove(aff_dyn)

        # Minkowski Sum S1 (square) + S2 (disk of radius 0.55) = rounded square!
        s1_box = Square(side_length=2.0, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.2).move_to(orig)
        mink_box = RoundedRectangle(
            width=3.1, height=3.1, corner_radius=0.55,
            color=MINT, fill_color=MINT, fill_opacity=0.14, stroke_width=3.6,
        ).move_to(orig)
        m_lbl = Text("Tổng Minkowski: S₁ (vuông) + S₂ (tròn)", font=SANS, font_size=20, color=MINT).move_to(orig + UP * 2.35)
        self.play(FadeIn(s1_box), FadeIn(m_lbl), run_time=1.2)

        perim_tr = ValueTracker(0.0)
        corners = [
            orig + np.array([-1.0, -1.0, 0]),
            orig + np.array([1.0, -1.0, 0]),
            orig + np.array([1.0, 1.0, 0]),
            orig + np.array([-1.0, 1.0, 0]),
        ]

        def square_pt(u):
            u = u % 4.0
            i = int(u)
            f = u - i
            return (1.0 - f) * corners[i] + f * corners[(i + 1) % 4]

        def make_mink_sweep():
            c = square_pt(perim_tr.get_value())
            ball = Circle(radius=0.55, color=PINK, fill_color=PINK, fill_opacity=0.30, stroke_width=3.0).move_to(c)
            dot = Dot(c, radius=0.07, color=WHITE)
            return VGroup(ball, dot)

        mink_dyn = always_redraw(make_mink_sweep)
        self.add(mink_dyn)
        self.play(Create(mink_box), perim_tr.animate.set_value(4.0), run_time=14.0, rate_func=linear)
        self.wait(2.5)
        self.remove(mink_dyn)
        self.play(FadeOut(Group(cap2, card2, s1_box, mink_box, m_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Perspective Function P(z, t) = z / t (Exact Example!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Hàm phối cảnh P(z, t) = z / t (Ví dụ bài học)", color=PINK, size=23, y=4.05)
        card3 = badge_box([
            ("Ví dụ bài học: u₁ = (2, 1) ⇒ P = 2  |  u₂ = (12, 3) ⇒ P = 4", GOLD, 21),
            ("• Trung điểm θ = 0.5: u_mid = (7, 2) ⇒ P(u_mid) = 7/2 = 3.5!", CYAN, 21),
            ("• Trọng số đổi: μ = θt₁ / [θt₁ + (1−θ)t₂] = 0.5 / 2 = 0.25", PINK, 20),
            ("• Kiểm chứng: 0.25(2) + 0.75(4) = 3.5 ⇒ Ảnh vẫn là đoạn [2, 4]!", MINT, 20),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Coordinate mapping for (z, t): z in [0, 13], t in [0, 3.3] strictly inside stage
        def pt_zt(z, t):
            return np.array([-2.25 + z * 0.34, -1.65 + t * 1.05, 0.0])

        z_ax = Arrow(pt_zt(-0.3, 0), pt_zt(13.0, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        t_ax = Arrow(pt_zt(0, -0.15), pt_zt(0, 3.25), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lbl_z = Text("z", font=SANS, font_size=19, color=WHITE).next_to(z_ax.get_end(), UP, buff=0.1)
        lbl_t = Text("t > 0", font=SANS, font_size=18, color=WHITE).next_to(t_ax.get_end(), RIGHT, buff=0.12)

        # Projection screen line t = 1
        scr_line = Line(pt_zt(-0.2, 1.0), pt_zt(5.8, 1.0), color=GOLD, stroke_width=3.6)
        scr_lbl = Text("Màn t = 1 (P = z/t)", font=SANS, font_size=18, color=GOLD).next_to(pt_zt(5.8, 1.0), RIGHT, buff=0.12)
        pinhole = Dot(pt_zt(0, 0), radius=0.10, color=PINK)
        pin_lbl = Text("Lỗ kim (0,0)", font=SANS, font_size=17, color=PINK).next_to(pinhole, DR, buff=0.12)

        p_u1 = pt_zt(2.0, 1.0)
        p_u2 = pt_zt(12.0, 3.0)
        seg_u = Line(p_u1, p_u2, color=CYAN, stroke_width=4.5)
        dot_u1 = Dot(p_u1, radius=0.09, color=CYAN)
        dot_u2 = Dot(p_u2, radius=0.09, color=CYAN)
        lbl_u1 = Text("u₁=(2,1)", font=SANS, font_size=18, color=CYAN).next_to(dot_u1, UL, buff=0.1)
        lbl_u2 = Text("u₂=(12,3)", font=SANS, font_size=18, color=CYAN).next_to(dot_u2, UP, buff=0.12)

        # Projected image segment [2, 4] on t = 1
        proj_seg = Line(pt_zt(2.0, 1.0), pt_zt(4.0, 1.0), color=MINT, stroke_width=6.5)

        self.play(
            Create(z_ax), Create(t_ax), FadeIn(lbl_z), FadeIn(lbl_t),
            Create(scr_line), FadeIn(scr_lbl), FadeIn(pinhole), FadeIn(pin_lbl),
            run_time=2.2,
        )
        self.play(Create(seg_u), FadeIn(dot_u1), FadeIn(dot_u2), FadeIn(lbl_u1), FadeIn(lbl_u2), Create(proj_seg), run_time=2.2)

        # Sweep theta from 1.0 (at u1) to 0.0 (at u2), pausing at theta = 0.5!
        th_p = ValueTracker(1.0)

        def make_persp_ray():
            th = th_p.get_value()
            u = th * U1 + (1.0 - th) * U2
            pval = u[0] / u[1]
            mu = (th * U1[1]) / (th * U1[1] + (1.0 - th) * U2[1])
            pt_u = pt_zt(u[0], u[1])
            pt_p = pt_zt(pval, 1.0)
            ray = Line(pt_zt(0, 0), pt_u, color=PINK, stroke_width=2.8, stroke_opacity=0.85)
            du = Dot(pt_u, radius=0.10, color=WHITE)
            dp = Dot(pt_p, radius=0.11, color=GOLD)
            readout = Text(
                f"θ = {th:.2f}  |  u = ({u[0]:.1f}, {u[1]:.2f})  ⇒  P = {pval:.2f}  (μ = {mu:.2f})",
                font=SANS, font_size=19, color=GOLD,
            ).move_to([0, 2.85, 0])
            return VGroup(ray, du, dp, readout)

        persp_dyn = always_redraw(make_persp_ray)
        self.add(persp_dyn)
        self.play(th_p.animate.set_value(0.5), run_time=8.5, rate_func=smooth)
        mid_callout = Text("θ = 0.5 ⇒ P = 3.5 ≠ 3 (vì μ = 0.25!)", font=SANS, font_size=19, color=MINT).move_to([0.45, 2.35, 0])
        self.play(FadeIn(mid_callout), run_time=1.0)
        self.wait(4.5)
        self.play(th_p.animate.set_value(0.0), run_time=8.5, rate_func=smooth)
        self.wait(2.0)
        self.play(th_p.animate.set_value(0.5), run_time=8.0, rate_func=smooth)
        self.wait(4.5)

        self.remove(persp_dyn)
        self.play(FadeOut(Group(
            cap3, card3, z_ax, t_ax, lbl_z, lbl_t, scr_line, scr_lbl,
            pinhole, pin_lbl, seg_u, dot_u1, dot_u2, lbl_u1, lbl_u2, proj_seg, mid_callout,
        )), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Linear-Fractional Map f(x) = (Ax+b)/(c^T x + d)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Hàm phân thức tuyến tính f(x) = (Ax+b)/(cᵀx+d)", color=LAVENDER, size=23, y=4.05)
        card4 = badge_box([
            ("Ghép Ánh xạ Affine + Hàm Phối cảnh (với cᵀx + d > 0):", GOLD, 21),
            ("• Biến hình vuông lồi thành tứ giác lồi (cạnh thẳng vẫn thẳng!).", WHITE, 20),
            ("• Cả ảnh xuôi f(C) lẫn nghịch ảnh f⁻¹(D) đều bảo toàn tính lồi.", CYAN, 20),
            ("• Ứng dụng: tối ưu tỷ số Lợi nhuận / Rủi ro (Quy hoạch phân thức).", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Grid inside square [-1, 1]^2 smoothly morphing via linear-fractional map
        lf_tr = ValueTracker(0.0)
        grid_vals = np.linspace(-1.0, 1.0, 5)
        sample_ts = np.linspace(-1.0, 1.0, 20)

        def morph_pt(xy, alpha):
            img = lin_frac(xy) * 1.45
            src = xy * 1.45
            p = (1.0 - alpha) * src + alpha * img
            return orig + np.array([p[0], p[1], 0.0])

        def make_lf_grid():
            a = lf_tr.get_value()
            g = VGroup()
            # 5 horizontal + 5 vertical grid lines (fixed 10 VMobjects!)
            for gv in grid_vals:
                pts_h = [morph_pt(np.array([t, gv]), a) for t in sample_ts]
                pts_v = [morph_pt(np.array([gv, t]), a) for t in sample_ts]
                g.add(VMobject(color=LAVENDER, stroke_width=2.6, stroke_opacity=0.75).set_points_as_corners(pts_h))
                g.add(VMobject(color=SKY, stroke_width=2.6, stroke_opacity=0.75).set_points_as_corners(pts_v))
            # Outer boundary polygon
            b_corners = [
                morph_pt(np.array([-1.0, -1.0]), a),
                morph_pt(np.array([1.0, -1.0]), a),
                morph_pt(np.array([1.0, 1.0]), a),
                morph_pt(np.array([-1.0, 1.0]), a),
            ]
            g.add(Polygon(*b_corners, color=GOLD, fill_color=LAVENDER, fill_opacity=0.16, stroke_width=4.0))
            # Highlight diagonal chord staying perfectly straight!
            d0 = morph_pt(np.array([-0.8, -0.7]), a)
            d1 = morph_pt(np.array([0.85, 0.75]), a)
            g.add(Line(d0, d1, color=MINT, stroke_width=4.5))
            g.add(Text(
                f"Biến đổi phân thức: α = {a:.2f} (cạnh thẳng giữ nguyên!)",
                font=SANS, font_size=20, color=GOLD,
            ).move_to([0, 2.75, 0]))
            return g

        lf_dyn = always_redraw(make_lf_grid)
        self.add(lf_dyn)
        self.wait(2.0)
        self.play(lf_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(lf_tr.animate.set_value(0.0), run_time=9.0, rate_func=smooth)
        self.play(lf_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(2.0)

        self.remove(lf_dyn)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Bốn phép toán vàng bảo toàn tính lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Phép giao: ⋂ Sᵢ luôn lồi (hữu hạn hoặc vô hạn); Hợp thì KHÔNG!", CYAN, 21),
            ("2. Ánh xạ Affine: f(x) = Ax + b bảo toàn lồi cho cả ảnh & nghịch ảnh.", GOLD, 21),
            ("3. Hàm phối cảnh: P(z, t) = z/t (t > 0) biến đoạn thẳng thành đoạn thẳng.", PINK, 21),
            ("4. Phân thức tuyến tính: (Ax+b)/(cᵀx+d) kết hợp Affine + Phối cảnh.", LAVENDER, 21),
            ("• Bài học 02-03 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(22.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
