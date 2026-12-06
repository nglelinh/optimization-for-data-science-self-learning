"""Manim 3D-neon reel (>= 3 min): Vectors, Norms (L1/L2/Linf) & Cauchy-Schwarz.
Lesson: 00-02-01 Vectors and Vector Spaces (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 00-02-01 ────────────────────────────────
V = np.array([3.0, -4.0])
W = np.array([1.0, 2.0])
V_L1 = float(np.linalg.norm(V, 1))
V_L2 = float(np.linalg.norm(V, 2))
V_LINF = float(np.linalg.norm(V, np.inf))
DOT_VW = float(V @ W)
PROD_NORMS = float(np.linalg.norm(V, 2) * np.linalg.norm(W, 2))
COS_TH = DOT_VW / PROD_NORMS
ANG_DEG = math.degrees(math.acos(COS_TH))

assert abs(V_L1 - 7.0) < 1e-9
assert abs(V_L2 - 5.0) < 1e-9
assert abs(V_LINF - 4.0) < 1e-9
assert V_LINF <= V_L2 <= V_L1
assert abs(DOT_VW - (-5.0)) < 1e-9
assert abs(PROD_NORMS - 5.0 * math.sqrt(5.0)) < 1e-9
assert abs(ANG_DEG - 116.565051177) < 1e-4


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


def lp_unit_pts(p, radius=1.9, center=(0, 0.35), n=120):
    ths = np.linspace(0, 2 * math.pi, n)
    pts = []
    for t in ths:
        c, s = math.cos(t), math.sin(t)
        if p > 40:
            denom = max(abs(c), abs(s))
        else:
            denom = (abs(c)**p + abs(s)**p)**(1.0 / p)
        x = center[0] + radius * c / denom
        y = center[1] + radius * s / denom
        pts.append(np.array([x, y, 0.0]))
    return pts


class OptVectors(Scene):
    def construct(self):
        stars = make_starfield(90, seed=201)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~34s): 3D-Neon Rotating L1 Octahedron, L2 Sphere, Linf Cube
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · ĐẠI SỐ TUYẾN TÍNH CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Vector, Chuẩn ℓ₁/ℓ₂/ℓ∞", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("& Cauchy–Schwarz", size=46, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Hình cầu đơn vị 3D của các chuẩn ℓ₁ · ℓ₂ · ℓ∞", color=SKY, size=26, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        az_tr = ValueTracker(0.4)

        # Octahedron (L1) vertices & edges
        oct_v = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], dtype=float)
        oct_e = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5), (2, 4), (2, 5), (3, 4), (3, 5)]
        # Cube (Linf) vertices & edges
        cube_v = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], dtype=float)
        cube_e = [(i, j) for i in range(8) for j in range(i + 1, 8) if np.sum(np.abs(cube_v[i] - cube_v[j])) == 2]

        def make_3d_balls():
            R = rot_matrix(elev=0.65, azim=az_tr.get_value())
            g = VGroup()
            scale = 1.45
            # Linf cube (outer, lavender)
            cv_r = cube_v @ R.T
            for i, j in cube_e:
                p1 = np.array([cv_r[i, 0] * scale, 0.35 + cv_r[i, 1] * scale, 0.0])
                p2 = np.array([cv_r[j, 0] * scale, 0.35 + cv_r[j, 1] * scale, 0.0])
                g.add(Line(p1, p2, color=LAVENDER, stroke_width=2.0, stroke_opacity=0.55))
            # L2 sphere meridians (middle, cyan)
            ths = np.linspace(0, 2 * math.pi, 49)
            for phi in [0.0, math.pi / 3, 2 * math.pi / 3]:
                pts3 = np.stack([np.cos(ths) * math.cos(phi), np.cos(ths) * math.sin(phi), np.sin(ths)], axis=1) @ R.T
                pts2 = [np.array([p[0] * scale, 0.35 + p[1] * scale, 0.0]) for p in pts3]
                g.add(VMobject(color=CYAN, stroke_width=2.2, stroke_opacity=0.65).set_points_smoothly(pts2))
            eq3 = np.stack([np.cos(ths), np.sin(ths), np.zeros_like(ths)], axis=1) @ R.T
            eq2 = [np.array([p[0] * scale, 0.35 + p[1] * scale, 0.0]) for p in eq3]
            g.add(VMobject(color=CYAN, stroke_width=2.6, stroke_opacity=0.80).set_points_smoothly(eq2))
            # L1 octahedron (inner, gold)
            ov_r = oct_v @ R.T
            for i, j in oct_e:
                p1 = np.array([ov_r[i, 0] * scale, 0.35 + ov_r[i, 1] * scale, 0.0])
                p2 = np.array([ov_r[j, 0] * scale, 0.35 + ov_r[j, 1] * scale, 0.0])
                g.add(Line(p1, p2, color=GOLD, stroke_width=3.4, stroke_opacity=0.95))
            for k in range(6):
                pk = np.array([ov_r[k, 0] * scale, 0.35 + ov_r[k, 1] * scale, 0.0])
                g.add(Dot(pk, radius=0.07, color=GOLD))
            return g

        balls_dyn = always_redraw(make_3d_balls)
        card1 = badge_box([
            ("Mọi phương án tối ưu là một vector x ∈ ℝⁿ!", GOLD, 23),
            ("• Khối bát diện vàng (ℓ₁): nhiều đỉnh nhọn trên trục → nghiệm thưa.", GOLD, 21),
            ("• Hình cầu xanh (ℓ₂): trơn tròn đẳng hướng → phạt Ridge mượt.", CYAN, 21),
            ("• Hình lập phương tím (ℓ∞): chặn biên cực đại từng tọa độ.", LAVENDER, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.add(balls_dyn)
        self.play(FadeIn(card1, shift=UP * 0.15), run_time=1.4)
        self.play(az_tr.animate.set_value(0.4 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.wait(5.5)

        self.remove(balls_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Live L_p Morph + Worked Example v = (3, -4)ᵀ
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · So sánh ba chuẩn trên v = (3, −4)ᵀ", color=CYAN, size=26, y=4.05)
        card2 = badge_box([
            ("Ví dụ bài học:  v = (3, −4)ᵀ", GOLD, 23),
            ("• Chuẩn ℓ₁ (Manhattan):   ‖v‖₁ = |3| + |−4| = 7", GOLD, 21),
            ("• Chuẩn ℓ₂ (Euclid):      ‖v‖₂ = √(3² + (−4)²) = 5", CYAN, 21),
            ("• Chuẩn ℓ∞ (cực đại):     ‖v‖∞ = max(|3|, |−4|) = 4   (4 ≤ 5 ≤ 7)", LAVENDER, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Part 2A: Live morph of 2D unit ball p = 1 -> 2 -> 8 -> inf
        p_tr = ValueTracker(1.0)

        def make_lp_ball():
            pv = p_tr.get_value()
            col = GOLD if pv < 1.35 else (CYAN if pv < 3.5 else LAVENDER)
            pts = lp_unit_pts(pv, radius=1.95, center=(0, 0.35), n=120)
            curve = VMobject(color=col, stroke_width=4.2).set_points_smoothly(pts)
            lbl_txt = "‖x‖₁ = 1  (Hình thoi)" if pv < 1.35 else ("‖x‖₂ = 1  (Hình tròn)" if pv < 3.5 else "‖x‖∞ = 1  (Hình vuông)")
            lbl = Text(lbl_txt, font=SANS, font_size=23, color=col).move_to([0, 3.0, 0])
            return VGroup(curve, lbl)

        lp_dyn = always_redraw(make_lp_ball)
        self.add(lp_dyn)
        self.wait(2.5)
        self.play(p_tr.animate.set_value(2.0), run_time=4.5)
        self.wait(2.5)
        self.play(p_tr.animate.set_value(60.0), run_time=5.0)
        self.wait(3.0)
        self.remove(lp_dyn)

        # Part 2B: Geometric measurement of v = (3, -4)
        def ptv(x, y):
            return np.array([-0.6 + x * 0.56, 1.45 + y * 0.56, 0.0])

        o_pt = ptv(0, 0)
        v_pt = ptv(3, -4)
        ax1 = Line(ptv(-1.2, 0), ptv(4.5, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ax2 = Line(ptv(0, -4.8), ptv(0, 1.2), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        v_arr = Arrow(o_pt, v_pt, buff=0, color=CYAN, stroke_width=5.5)
        v_lbl = Text("v = (3, −4)ᵀ · ‖v‖₂ = 5", font=SANS, font_size=21, color=CYAN).next_to(v_pt, DOWN, buff=0.14)

        # L1 Manhattan L-path
        l1_h = Line(o_pt, ptv(3, 0), color=GOLD, stroke_width=4.2)
        l1_v = Line(ptv(3, 0), v_pt, color=GOLD, stroke_width=4.2)
        l1_lbl = Text("|3| + |−4| = 7 (ℓ₁)", font=SANS, font_size=20, color=GOLD).next_to(ptv(3, -1.7), RIGHT, buff=0.14)

        # Linf dashed bracket along max component |-4| = 4
        linf_bar = DashedLine(ptv(-0.45, 0), ptv(-0.45, -4), color=LAVENDER, stroke_width=3.6)
        linf_lbl = Text("max = 4 (ℓ∞)", font=SANS, font_size=20, color=LAVENDER).next_to(linf_bar, LEFT, buff=0.12)

        self.play(Create(ax1), Create(ax2), GrowArrow(v_arr), FadeIn(v_lbl), run_time=2.5)
        self.play(Create(l1_h), Create(l1_v), FadeIn(l1_lbl), run_time=3.0)
        self.wait(4.5)
        self.play(Create(linf_bar), FadeIn(linf_lbl), run_time=2.5)
        self.wait(10.0)

        self.play(FadeOut(Group(cap2, card2, ax1, ax2, v_arr, v_lbl, l1_h, l1_v, l1_lbl, linf_bar, linf_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Inner Product, Angle & Cauchy-Schwarz Live Sweep
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Tích vô hướng & Bất đẳng thức Cauchy–Schwarz", color=PINK, size=24, y=4.05)
        card3 = badge_box([
            ("Kiểm chứng Cauchy–Schwarz:  |vᵀw| ≤ ‖v‖₂ · ‖w‖₂", GOLD, 23),
            ("• Với v = (3, −4)ᵀ và w = (1, 2)ᵀ:   vᵀw = 3(1) + (−4)(2) = −5", WHITE, 21),
            ("• ‖v‖₂‖w‖₂ = 5·√5 ≈ 11.18  ⇒  |−5| ≤ 11.18  (luôn đúng!)", CYAN, 21),
            ("• Góc θ ≈ 116.6° (góc tù) ⇒ nếu v = ∇f thì w là HƯỚNG GIẢM!", MINT, 21),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        orig = np.array([0.0, 0.35, 0.0])
        sc = 0.44
        v_end = orig + np.array([V[0] * sc, V[1] * sc, 0.0])
        v_vec = Arrow(orig, v_end, buff=0, color=CYAN, stroke_width=5.5)
        v_tag = Text("v = (3, −4)ᵀ", font=SANS, font_size=21, color=CYAN).next_to(v_end, RIGHT, buff=0.1)

        # Reference circle for ||w|| = sqrt(5)
        w_norm = math.sqrt(5.0)
        w_circ = Circle(radius=w_norm * sc, color=WHITE, stroke_opacity=0.22, stroke_width=1.8).move_to(orig)
        self.play(Create(w_circ), GrowArrow(v_vec), FadeIn(v_tag), run_time=1.8)

        ang_v = math.atan2(V[1], V[0])
        ang_w = math.atan2(W[1], W[0])
        th_tr = ValueTracker(ang_v)

        def make_w_sweep():
            a = th_tr.get_value()
            wx = w_norm * math.cos(a)
            wy = w_norm * math.sin(a)
            wend = orig + np.array([wx * sc, wy * sc, 0.0])
            dot_val = V[0] * wx + V[1] * wy
            col = MINT if dot_val < -0.5 else (GOLD if abs(dot_val) <= 0.5 else CORAL)
            g = VGroup()
            g.add(Arrow(orig, wend, buff=0, color=col, stroke_width=5.5))
            # Projection of w onto v
            proj_k = dot_val / (V_L2**2)
            p_end = orig + np.array([proj_k * V[0] * sc, proj_k * V[1] * sc, 0.0])
            g.add(DashedLine(wend, p_end, color=WHITE, stroke_opacity=0.55, stroke_width=2.0))
            g.add(Dot(p_end, radius=0.07, color=col))
            # Readout
            cos_v = dot_val / (V_L2 * w_norm)
            deg_v = math.degrees(math.acos(max(-1.0, min(1.0, cos_v))))
            tag_dir = "Hướng giảm (vᵀw < 0)" if dot_val < -0.5 else ("Trực giao" if abs(dot_val) <= 0.5 else "Hướng tăng (vᵀw > 0)")
            txt = Text(f"vᵀw = {dot_val:+.2f}  ·  θ = {deg_v:.1f}°  ·  {tag_dir}", font=SANS, font_size=21, color=col).move_to([0, 3.05, 0])
            g.add(txt)
            return g

        sweep_dyn = always_redraw(make_w_sweep)
        self.add(sweep_dyn)
        self.play(th_tr.animate.set_value(ang_v + 2.0 * math.pi), run_time=18.0, rate_func=linear)
        # Land exactly on w = (1, 2)
        target_a = ang_w + (2.0 * math.pi if ang_w < ang_v else 0.0)
        self.play(th_tr.animate.set_value(target_a), run_time=6.0, rate_func=smooth)

        w_lbl = Text("w = (1, 2)ᵀ", font=SANS, font_size=21, color=MINT).next_to(orig + np.array([W[0] * sc, W[1] * sc, 0.0]), UP, buff=0.14)
        self.play(FadeIn(w_lbl), run_time=1.0)
        self.wait(13.5)

        self.remove(sweep_dyn)
        self.play(FadeOut(Group(cap3, card3, w_circ, v_vec, v_tag, w_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Optimization Geometry — L1 Sparsity vs L2 Smoothness
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Vì sao chuẩn ℓ₁ tạo nghiệm thưa (LASSO)?", color=GOLD, size=25, y=4.05)
        card4 = badge_box([
            ("Ý nghĩa quyết định trong Học máy & Tối ưu hóa:", GOLD, 23),
            ("• Phạt ℓ₁ (LASSO): đường mức chạm ĐỈNH NHỌN trên trục ⇒ x₁ = 0!", GOLD, 21),
            ("• Phạt ℓ₂ (Ridge): đường mức tiếp xúc trơn ⇒ mọi tọa độ ≠ 0.", CYAN, 21),
            ("• Hình học của chuẩn quyết định trực tiếp cấu trúc nghiệm tối ưu!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Left sub-stage: L1 diamond; Right sub-stage: L2 circle
        lc = np.array([-1.55, 0.15, 0.0])
        rc = np.array([1.55, 0.15, 0.0])
        r_ball = 1.05
        d_pts = lp_unit_pts(1.0, radius=r_ball, center=(lc[0], lc[1]), n=80)
        c_pts = lp_unit_pts(2.0, radius=r_ball, center=(rc[0], rc[1]), n=80)
        diamond = VMobject(color=GOLD, stroke_width=3.6, fill_color=GOLD, fill_opacity=0.14).set_points_smoothly(d_pts)
        circle = VMobject(color=CYAN, stroke_width=3.6, fill_color=CYAN, fill_opacity=0.14).set_points_smoothly(c_pts)

        # Axes for both
        lax = VGroup(
            Line(lc + LEFT * 1.4, lc + RIGHT * 1.4, color=WHITE, stroke_opacity=0.25, stroke_width=1.4),
            Line(lc + DOWN * 1.4, lc + UP * 1.4, color=WHITE, stroke_opacity=0.25, stroke_width=1.4),
            Text("LASSO (ℓ₁)", font=SANS, font_size=22, color=GOLD).move_to(lc + UP * 2.15),
        )
        rax = VGroup(
            Line(rc + LEFT * 1.4, rc + RIGHT * 1.4, color=WHITE, stroke_opacity=0.25, stroke_width=1.4),
            Line(rc + DOWN * 1.4, rc + UP * 1.4, color=WHITE, stroke_opacity=0.25, stroke_width=1.4),
            Text("Ridge (ℓ₂)", font=SANS, font_size=22, color=CYAN).move_to(rc + UP * 2.15),
        )
        self.play(FadeIn(lax), FadeIn(rax), Create(diamond), Create(circle), run_time=2.0)

        # Loss center above-right of each ball
        loss_off = np.array([0.62, 1.52, 0.0])
        l_src = Dot(lc + loss_off, radius=0.07, color=CORAL)
        r_src = Dot(rc + loss_off, radius=0.07, color=CORAL)
        self.play(FadeIn(l_src), FadeIn(r_src), run_time=0.8)

        # Expanding concentric loss ellipses
        rad_tr = ValueTracker(0.15)

        def make_loss_waves():
            rv = rad_tr.get_value()
            g = VGroup()
            for base in (lc, rc):
                for k in (0.45, 0.72, 1.0):
                    e = Ellipse(width=rv * k * 2.2, height=rv * k * 1.35, color=CORAL, stroke_width=2.4 if k == 1.0 else 1.4, stroke_opacity=0.85 if k == 1.0 else 0.4).rotate(0.45).move_to(base + loss_off)
                    g.add(e)
            return g

        waves_dyn = always_redraw(make_loss_waves)
        self.add(waves_dyn)
        self.play(rad_tr.animate.set_value(0.84), run_time=10.0, rate_func=smooth)

        # Highlight contact points
        hit_l1 = Dot(lc + UP * r_ball, radius=0.11, color=MINT)
        lbl_l1 = Text("x₁ = 0 (Thưa!)", font=SANS, font_size=19, color=MINT).next_to(hit_l1, LEFT, buff=0.12)
        hit_l2 = Dot(rc + np.array([0.46, 0.94, 0.0]), radius=0.11, color=PINK)
        lbl_l2 = Text("x₁ ≠ 0, x₂ ≠ 0", font=SANS, font_size=19, color=PINK).next_to(hit_l2, RIGHT, buff=0.10)
        self.play(FadeIn(hit_l1), FadeIn(lbl_l1), FadeIn(hit_l2), FadeIn(lbl_l2), run_time=1.8)
        self.wait(22.0)

        self.remove(waves_dyn)
        self.play(FadeOut(Group(cap4, card4, lax, rax, diamond, circle, l_src, r_src, hit_l1, lbl_l1, hit_l2, lbl_l2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~23s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hình học không gian vector ℝⁿ", color=MINT, size=26, y=3.65)
        summary = badge_box([
            ("1. Mọi nghiệm tối ưu là vector x ∈ ℝⁿ biểu diễn qua cơ sở.", CYAN, 22),
            ("2. Trật tự chuẩn luôn đúng:  ‖x‖∞ ≤ ‖x‖₂ ≤ ‖x‖₁.", GOLD, 22),
            ("3. Cauchy–Schwarz: |vᵀw| ≤ ‖v‖₂‖w‖₂; vᵀw < 0 ⇒ hướng giảm.", PINK, 22),
            ("4. Hình cầu ℓ₁ có đỉnh nhọn tạo nghiệm thưa (LASSO).", MINT, 22),
            ("• Bài học 00-02-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
