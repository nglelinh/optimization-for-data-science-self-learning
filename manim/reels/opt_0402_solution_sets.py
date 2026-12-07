"""Manim 3D-neon reel (>= 3 min): Convex Solution Sets — Flat-Bottom Segment vs Strict Convexity Uniqueness.
Lesson: 04-02 Convex Solution Sets (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-02 ───────────────────────────────────
# Feasible square F = [0, 2] x [0, 2]
# Problem A: f_A(x1, x2) = |x1 + x2 - 2| -> X_opt is segment (2,0)-(0,2), f_A* = 0
assert abs(2 + 0 - 2) == 0 and abs(0 + 2 - 2) == 0 and abs(1 + 1 - 2) == 0
# Problem B: f_B(x1, x2) = |x1 + x2 - 2| + 0.1*(x1^2 + x2^2)
# On x1 + x2 = 2: f_B(2,0)=0.4, f_B(0,2)=0.4, f_B(1,1)=0.2 (unique global min!)
assert abs((0 + 0.1 * (4 + 0)) - 0.4) < 1e-9
assert abs((0 + 0.1 * (1 + 1)) - 0.2) < 1e-9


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


class OptSolutionSets(Scene):
    def construct(self):
        stars = make_starfield(90, seed=402)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-02 TẬP NGHIỆM LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tập Nghiệm Lồi & Tính Duy Nhất", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Đáy Bát Phẳng (Vô Số Nghiệm) vs Lồi Chặt (1 Nghiệm)", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # 2D square F = [0, 2] x [0, 2]
        def pt2(x1, x2):
            px = -1.75 + x1 * 1.75
            py = -1.35 + x2 * 1.75
            return np.array([px, py, 0.0])

        sq = Polygon(
            pt2(0, 0), pt2(2, 0), pt2(2, 2), pt2(0, 2),
            fill_color=TEAL, fill_opacity=0.18,
            stroke_color=TEAL, stroke_width=3.2,
        )
        lx0 = Text("(0,0)", font=SANS, font_size=16, color=WHITE).next_to(pt2(0, 0), DOWN + LEFT, buff=0.06)
        lx20 = Text("(2,0)", font=SANS, font_size=16, color=GOLD).next_to(pt2(2, 0), DOWN + RIGHT, buff=0.06)
        lx02 = Text("(0,2)", font=SANS, font_size=16, color=GOLD).next_to(pt2(0, 2), UP + LEFT, buff=0.06)
        lx22 = Text("(2,2)", font=SANS, font_size=16, color=WHITE).next_to(pt2(2, 2), UP + RIGHT, buff=0.06)
        # Contour lines for |x1 + x2 - 2| = 0.5, 1.0
        c_lines = VGroup(
            Line(pt2(0, 1.5), pt2(1.5, 0), color=CYAN, stroke_width=1.8, stroke_opacity=0.35),
            Line(pt2(0.5, 2), pt2(2, 0.5), color=CYAN, stroke_width=1.8, stroke_opacity=0.35),
            Line(pt2(0, 1.0), pt2(1.0, 0), color=CYAN, stroke_width=1.8, stroke_opacity=0.25),
            Line(pt2(1.0, 2), pt2(2, 1.0), color=CYAN, stroke_width=1.8, stroke_opacity=0.25),
        )
        opt_seg = Line(pt2(2, 0), pt2(0, 2), color=GOLD, stroke_width=5.0)
        sq_base = VGroup(sq, c_lines, opt_seg, lx0, lx20, lx02, lx22)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Problem A — Convex Combination Along X_opt Segment
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bài toán A · f_A(x) = |x₁ + x₂ − 2| có cả đoạn thẳng nghiệm!", color=GOLD, size=22, y=4.08)
        card1 = badge_box([
            ("Tính chất 1 · Tập nghiệm X_opt luôn là TẬP LỒI:", GOLD, 21),
            ("• x⁽¹⁾=(2,0) và x⁽²⁾=(0,2) đều đạt f_A* = 0 trên ℱ = [0,2]².", WHITE, 20),
            ("• Tổ hợp lồi z(θ) = θ(2,0) + (1−θ)(0,2) cho f_A(z) = 0 với mọi θ!", MINT, 20),
            ("• Cả đoạn thẳng nối (2,0) đến (0,2) đều là nghiệm tối ưu.", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(sq_base), FadeIn(card1), run_time=2.2,
        )

        th_tr = ValueTracker(0.05)

        def make_comb_a():
            th = th_tr.get_value()
            x1 = 2.0 * th
            x2 = 2.0 * (1.0 - th)
            pz = pt2(x1, x2)
            d1 = Dot(pt2(2, 0), radius=0.095, color=GOLD)
            d2 = Dot(pt2(0, 2), radius=0.095, color=GOLD)
            dz = Dot(pz, radius=0.115, color=MINT)
            ring = Circle(radius=0.23, color=MINT, stroke_width=2.6).move_to(pz)
            read = fit_readout(f"θ={th:.2f}  ·  z=({x1:.2f}, {x2:.2f})  ·  f_A(z) = |{x1+x2:.2f}−2| = 0.00 ✓", MINT)
            return VGroup(d1, d2, dz, ring, read)

        comb_a = always_redraw(make_comb_a)
        self.add(comb_a)
        self.play(th_tr.animate.set_value(0.95), run_time=13.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.50), run_time=10.0, rate_func=smooth)
        self.wait(4.5)
        self.play(th_tr.animate.set_value(0.15), run_time=7.5, rate_func=smooth)
        self.wait(1.5)
        self.remove(comb_a)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Problem B — Turning on Ridge 0.1*(x1^2 + x2^2)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bài toán B · Cộng điều chuẩn Ridge 0.1(x₁²+x₂²) → 1 nghiệm!", color=CYAN, size=22, y=4.08)
        card2 = badge_box([
            ("Tính chất 2 · Hàm lồi chặt ⇒ NGHIỆM DUY NHẤT:", GOLD, 21),
            ("• f_B(x) = |x₁ + x₂ − 2| + 0.1(x₁² + x₂²) có Hessian 0.2I ≻ 0.", CYAN, 20),
            ("• Tại (2,0) & (0,2): f_B = 0.40  >  tại trung điểm (1,1): f_B = 0.20!", MINT, 20),
            ("• Tập nghiệm co từ vô số điểm về đúng 1 điểm duy nhất x* = (1, 1).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        lam_tr = ValueTracker(0.0)
        # Sweep lambda from 0 -> 0.10 while showing Ridge circles and values at (2,0), (1,1), (0,2)

        def make_ridge():
            lam = lam_tr.get_value()
            f_end = lam * 4.0
            f_mid = lam * 2.0
            # Draw concentric Ridge circles centered at (0,0) clipped visually
            c1 = Arc(radius=1.75 * math.sqrt(2.0), start_angle=0, angle=math.pi / 2, color=LAVENDER, stroke_width=2.5, stroke_opacity=min(0.85, lam * 8.5)).move_arc_center_to(pt2(0, 0))
            c2 = Arc(radius=1.75 * 2.0, start_angle=0, angle=math.pi / 2, color=PINK, stroke_width=2.5, stroke_opacity=min(0.85, lam * 8.5)).move_arc_center_to(pt2(0, 0))
            d_mid = Dot(pt2(1, 1), radius=0.12, color=GOLD)
            r_mid = Circle(radius=0.18 + lam * 1.4, color=GOLD, stroke_width=3.0).move_to(pt2(1, 1))
            t_mid = Text(f"f(1,1)={f_mid:.2f}", font=SANS, font_size=17, color=GOLD).next_to(pt2(1, 1), UP + RIGHT, buff=0.14)
            t_end = Text(f"f(2,0)={f_end:.2f}", font=SANS, font_size=16, color=CORAL).next_to(pt2(2, 0), UP + LEFT, buff=0.16)
            read = fit_readout(f"λ = {lam:.3f}  ·  f_B(1,1) = {f_mid:.2f}  <  f_B(2,0) = {f_end:.2f}", MINT if lam > 0.02 else GOLD)
            return VGroup(c1, c2, d_mid, r_mid, t_mid, t_end, read)

        ridge_obj = always_redraw(make_ridge)
        self.add(ridge_obj)
        self.play(lam_tr.animate.set_value(0.10), run_time=14.0, rate_func=smooth)
        self.wait(5.0)
        self.play(lam_tr.animate.set_value(0.0), run_time=9.0, rate_func=smooth)
        self.play(lam_tr.animate.set_value(0.10), run_time=9.0, rate_func=smooth)
        self.wait(2.5)
        self.remove(ridge_obj)
        self.play(FadeOut(Group(cap2, card2, sq_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): 1D Cross-Section Along x1 + x2 = 2 & Strict Jensen Proof
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Mặt cắt dọc x₁ + x₂ = 2 · Bất đẳng thức Jensen chặt", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Chứng minh phản chứng tính duy nhất (t = x₁ ∈ [0, 2]):", GOLD, 21),
            ("• Dọc biên:  f_B(t, 2−t) = 0.2(t − 1)² + 0.2  (parabol cong lên).", CYAN, 20),
            ("• Giả sử x ≠ y cùng đạt f*: Jensen chặt ⇒ f(½x + ½y) < f* (VÔ LÝ!).", CORAL, 20),
            ("• Vậy hàm lồi chặt có tối đa MỘT nghiệm tối ưu duy nhất ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt_1d(t, y):
            px = -2.0 + t * 2.0
            py = -1.35 + y * 5.6
            return np.array([px, py, 0.0])

        ax1_x = Arrow(pt_1d(-0.15, 0), pt_1d(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax1_y = Arrow(pt_1d(0, -0.05), pt_1d(0, 0.65), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        l1x = Text("t = x₁", font=SANS, font_size=18, color=WHITE).next_to(ax1_x.get_end(), DOWN, buff=0.08)
        l1y = Text("f(t, 2−t)", font=SANS, font_size=18, color=WHITE).next_to(ax1_y.get_end(), RIGHT, buff=0.08)
        flat_a = Line(pt_1d(0, 0), pt_1d(2, 0), color=TEAL, stroke_width=3.2, stroke_opacity=0.65)
        ts_1d = np.linspace(0.0, 2.0, 80)
        crv_b = VMobject(color=CYAN, stroke_width=4.4).set_points_smoothly([pt_1d(t, 0.2 * (t - 1)**2 + 0.2) for t in ts_1d])
        base_1d = VGroup(ax1_x, ax1_y, l1x, l1y, flat_a, crv_b)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base_1d), run_time=1.6)

        t_probe = ValueTracker(0.10)

        def make_strict_jensen():
            t = t_probe.get_value()
            # Symmetric chord between (0, 0.4) and (2, 0.4) at height 0.4
            ft = 0.2 * (t - 1.0)**2 + 0.2
            p_cur = pt_1d(t, ft)
            p_ch = pt_1d(t, 0.4)
            chord = Line(pt_1d(0, 0.4), pt_1d(2, 0.4), color=GOLD, stroke_width=3.6)
            gap = Line(p_cur, p_ch, color=MINT, stroke_width=4.2)
            dc = Dot(p_cur, radius=0.10, color=CYAN)
            dh = Dot(p_ch, radius=0.09, color=GOLD)
            read = fit_readout(f"t={t:.2f}  ·  f_B={ft:.3f}  <  dây cung = 0.400  (lõm xuống {0.4-ft:.3f})", MINT)
            return VGroup(chord, gap, dc, dh, read)

        sj_obj = always_redraw(make_strict_jensen)
        self.add(sj_obj)
        self.play(t_probe.animate.set_value(1.90), run_time=14.0, rate_func=smooth)
        self.play(t_probe.animate.set_value(1.00), run_time=10.5, rate_func=smooth)
        self.wait(4.5)
        self.play(t_probe.animate.set_value(0.25), run_time=5.5, rate_func=smooth)
        self.play(t_probe.animate.set_value(1.00), run_time=4.5, rate_func=smooth)
        self.remove(sj_obj)
        self.play(FadeOut(Group(cap3, card3, base_1d)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Morph — Flat Trough -> Strictly Convex Bowl
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Mô phỏng 3D · Biến hình từ máng phẳng sang chiếc bát lồi chặt", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Ý nghĩa thực tế trong Học máy (Lasso vs Elastic Net):", GOLD, 21),
            ("• Hồi quy thiếu hạng / Lasso (ℓ₁): lồi nhưng có đáy phẳng → vô số nghiệm.", TEAL, 20),
            ("• Cộng Ridge (λ/2)‖x‖₂² (λ > 0): uốn cong đáy bát → 1 nghiệm ổn định!", MINT, 20),
            ("• Xem đường màu vàng co từ cả đoạn thẳng về 1 điểm duy nhất.", CYAN, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.4)
        morph_tr = ValueTracker(0.0)
        u_grid = np.linspace(-1.2, 1.2, 22)
        v_levels = [-1.0, -0.5, 0.0, 0.5, 1.0]

        def make_3d_morph():
            az = az_tr.get_value()
            m = morph_tr.get_value()  # 0 = flat trough |u|, 1 = |u| + 0.5*(u^2 + v^2)
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            cols = [TEAL, CYAN, GOLD, CYAN, TEAL]
            # Cross-section curves across trough (varying u at fixed v)
            for v0, col in zip(v_levels, cols):
                z_vals = 0.65 * np.abs(u_grid) + m * 0.45 * (u_grid**2 + v0**2) - 0.85
                pts3 = np.column_stack([u_grid, np.full_like(u_grid, v0), z_vals])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 1.12, 0.35 + p[1] * 1.12, 0.0]) for p in rot]
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.80).set_points_smoothly(pts2))
            # Valley spine along u = 0 (varying v)
            z_spine = m * 0.45 * (u_grid**2) - 0.85
            sp3 = np.column_stack([np.zeros_like(u_grid), u_grid, z_spine])
            srot = sp3 @ R.T
            spts2 = [np.array([p[0] * 1.12, 0.35 + p[1] * 1.12, 0.0]) for p in srot]
            g.add(VMobject(color=GOLD, stroke_width=5.2).set_points_smoothly(spts2))
            # Minimum dot at (0, 0, -0.85)
            bp = (np.array([0.0, 0.0, -0.85]) @ R.T)[:2] * 1.12 + np.array([0, 0.35])
            g.add(Dot([bp[0], bp[1], 0], radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to([bp[0], bp[1], 0]))
            return g

        m3d = always_redraw(make_3d_morph)
        self.add(m3d)
        self.play(az_tr.animate.set_value(0.4 + 2.0 * math.pi), morph_tr.animate.set_value(1.0), run_time=17.0, rate_func=smooth)
        self.play(az_tr.animate.set_value(0.4 + 4.0 * math.pi), morph_tr.animate.set_value(0.0), run_time=10.0, rate_func=smooth)
        self.play(morph_tr.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        self.wait(2.5)
        self.remove(m3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hai tính chất vàng của Tập nghiệm", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Tính chất 1:  X_opt = argmin f(x) luôn là một TẬP LỒI.", GOLD, 21),
            ("• Tính chất 2:  Nếu f lồi chặt ⇒ nghiệm tối ưu là DUY NHẤT.", CYAN, 21),
            ("• Bài toán A:  |x₁+x₂−2|  ⇒  cả đoạn thẳng nối (2,0)–(0,2).", MINT, 20),
            ("• Bài toán B:  + 0.1(x₁²+x₂²)  ⇒  duy nhất x* = (1,1), f* = 0.2.", LAVENDER, 20),
            ("• Bài học 04-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
