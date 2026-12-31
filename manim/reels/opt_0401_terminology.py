"""Manim 3D-neon reel (>= 3 min): Basic Terminology — Domain D, Feasible Set, Active Constraints & eps-Suboptimal.
Lesson: 04-01 Basic Terminology (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-01 ───────────────────────────────────
# min f(x1, x2) = -ln(x1) + x2^2  s.t. g1 = x1 + x2 - 2 <= 0, g2 = -x2 <= 0
# Domain D = {x1 > 0}; (0, 1) is NOT feasible; (1, 0.5) IS feasible
# Optimum: x* = (2, 0), f* = -ln(2) ~= -0.693147
# Both g1(2,0)=0 and g2(2,0)=0 are active
# Suboptimal check at (1.9, 0.1): f = -ln(1.9) + 0.01 ~= -0.631854, gap ~= 0.061293
f_star = -math.log(2.0)
f_tilde = -math.log(1.9) + 0.1**2
gap_tilde = f_tilde - f_star
assert abs(f_star - (-0.693147)) < 1e-4
assert 0.05 < gap_tilde < 0.10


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


class OptTerminology(Scene):
    def construct(self):
        stars = make_starfield(90, seed=401)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-01 THUẬT NGỮ CƠ BẢN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Giải Phẫu Bài Toán Chuẩn", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Miền D · Tập Khả Thi · Ràng Buộc Tích Cực · ε-Cận Tối Ưu", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coordinate helper: x1 in [-0.7, 2.7], x2 in [-0.4, 2.5]
        def pt2(x1, x2):
            px = -1.25 + x1 * 1.48
            py = -1.35 + x2 * 1.48
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt2(-0.65, 0), pt2(2.65, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.35), pt2(0, 2.45), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.08)

        # Forbidden zone x1 <= 0 (outside domain D of -log(x1))
        forbid = Polygon(
            pt2(-0.65, -0.35), pt2(0, -0.35), pt2(0, 2.45), pt2(-0.65, 2.45),
            fill_color=CORAL, fill_opacity=0.14, stroke_width=0,
        )
        wall_d = DashedLine(pt2(0, -0.35), pt2(0, 2.45), color=CORAL, stroke_width=3.2)
        lbl_d = Text("x₁ ≤ 0\n∉ D", font=SANS, font_size=16, color=CORAL).move_to(pt2(-0.34, 1.55))

        # Feasible triangle F: x1 > 0, x2 >= 0, x1 + x2 <= 2
        tri = Polygon(
            pt2(0.02, 0), pt2(2, 0), pt2(0.02, 1.98),
            fill_color=TEAL, fill_opacity=0.22,
            stroke_color=TEAL, stroke_width=3.0,
        )
        lbl_g1 = Text("g₁: x₁+x₂=2", font=SANS, font_size=16, color=TEAL).move_to(pt2(1.48, 1.25))
        lbl_g2 = Text("g₂: x₂=0", font=SANS, font_size=16, color=TEAL).move_to(pt2(1.0, -0.22))
        base_2d = VGroup(forbid, wall_d, lbl_d, ax_x, ax_y, lx1, lx2, tri, lbl_g1, lbl_g2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Implicit Domain D vs Feasible Set F
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Mảnh ghép 1 · Miền xác định D (x₁ > 0) vs Tập khả thi ℱ", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · min f(x) = −log(x₁) + x₂²:", GOLD, 21),
            ("• Miền ngầm:  D = {(x₁, x₂) : x₁ > 0} vì −log(x₁) đòi hỏi x₁ > 0.", CORAL, 20),
            ("• Điểm (0, 1) thỏa g₁, g₂ ≤ 0 nhưng nằm ngoài D → KHÔNG khả thi ✗", PINK, 20),
            ("• Điểm (1, 0.5) thuộc D và thỏa g₁ = −0.5 ≤ 0, g₂ ≤ 0 → KHẢ THI ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_2d), FadeIn(card1), run_time=2.2,
        )

        # Probe moving through (0, 1) -> (1, 0.5) -> (1.6, 1.2) -> (0.5, 0.8) -> (1, 0.5)
        t_tr = ValueTracker(0.0)
        wps = [(0.0, 1.0), (1.0, 0.5), (1.65, 1.15), (-0.3, 0.6), (0.0, 1.0), (1.0, 0.5)]

        def interp_wp(t):
            s = t * (len(wps) - 1)
            i = min(len(wps) - 2, int(s))
            f = s - i
            return (wps[i][0] + f * (wps[i + 1][0] - wps[i][0]), wps[i][1] + f * (wps[i + 1][1] - wps[i][1]))

        def make_probe1():
            x1, x2 = interp_wp(t_tr.get_value())
            p = pt2(x1, x2)
            in_d = x1 > 0.02
            in_g1 = (x1 + x2 - 2.0) <= 0.01
            in_g2 = x2 >= -0.01
            if not in_d:
                col, st = CORAL, "NGOÀI MIỀN D (x₁ ≤ 0) ✗"
            elif not (in_g1 and in_g2):
                col, st = PINK, "VI PHẠM RÀNG BUỘC ✗"
            else:
                col, st = MINT, "ĐIỂM KHẢ THI ✓"
            dot = Dot(p, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p)
            read = fit_readout(f"x = ({x1:.2f}, {x2:.2f})  →  {st}", col)
            return VGroup(dot, ring, read)

        probe1 = always_redraw(make_probe1)
        self.add(probe1)
        self.play(t_tr.animate.set_value(0.20), run_time=6.5, rate_func=smooth)
        self.wait(2.5)
        self.play(t_tr.animate.set_value(0.60), run_time=10.0, rate_func=smooth)
        self.play(t_tr.animate.set_value(0.80), run_time=6.5, rate_func=smooth)
        self.wait(2.5)
        self.play(t_tr.animate.set_value(1.00), run_time=6.5, rate_func=smooth)
        self.wait(2.5)
        self.remove(probe1)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Level Curves Descending to x*=(2,0) & Active Constraints
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Mảnh ghép 2 · Cực tiểu x* = (2, 0) & Ràng buộc tích cực", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Tìm điểm tối ưu x* và kiểm tra ràng buộc tích cực:", GOLD, 21),
            ("• Muốn giảm −log(x₁) + x₂² → tăng x₁ tối đa, giảm x₂ về 0.", WHITE, 20),
            ("• Nghiệm tối ưu:  x* = (2, 0),   f* = −log(2) ≈ −0.6931.", MINT, 20),
            ("• Tại x*: g₁(2,0) = 0 và g₂(2,0) = 0 → CẢ HAI đều TÍCH CỰC!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Level curve of -ln(x1) + x2^2 = c => x1 = exp(x2^2 - c)
        c_tr = ValueTracker(0.55)
        x2_vals = np.linspace(-0.25, 1.35, 60)

        def make_level():
            c = c_tr.get_value()
            pts = []
            for v2 in x2_vals:
                v1 = math.exp(v2 * v2 - c)
                v1c = min(2.55, max(0.03, v1))
                pts.append(pt2(v1c, v2))
            at_opt = abs(c - f_star) < 0.04
            col = GOLD if at_opt else CYAN
            crv = VMobject(color=col, stroke_width=4.0).set_points_smoothly(pts)
            glow = VMobject(color=col, stroke_width=10.0, stroke_opacity=0.16).set_points_smoothly(pts)
            # Highlight active edges when near optimum
            op_act = 1.0 if at_opt else 0.15
            e1 = Line(pt2(0.02, 1.98), pt2(2, 0), color=GOLD, stroke_width=4.8, stroke_opacity=op_act)
            e2 = Line(pt2(0.02, 0), pt2(2, 0), color=GOLD, stroke_width=4.8, stroke_opacity=op_act)
            read = fit_readout(f"Mức f(x) = {c:+.3f}   (f* = −log 2 ≈ −0.693)", col)
            return VGroup(glow, crv, e1, e2, read)

        lvl_obj = always_redraw(make_level)
        self.add(lvl_obj)
        self.play(c_tr.animate.set_value(f_star), run_time=15.0, rate_func=smooth)
        d_opt = Dot(pt2(2, 0), radius=0.115, color=GOLD)
        l_opt = Text("x*=(2,0)", font=SANS, font_size=18, color=GOLD).next_to(d_opt, UP + RIGHT, buff=0.08)
        self.play(FadeIn(d_opt), FadeIn(l_opt), run_time=1.0)
        self.wait(5.0)
        self.play(c_tr.animate.set_value(0.15), run_time=8.0, rate_func=smooth)
        self.play(c_tr.animate.set_value(f_star), run_time=8.0, rate_func=smooth)
        self.wait(3.0)
        self.remove(lvl_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): eps-Suboptimal Region & Test Point x~ = (1.9, 0.1)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Mảnh ghép 3 · Nghiệm ε-cận tối ưu với x̃ = (1.9, 0.1)", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Kiểm tra x̃ = (1.9, 0.1) (điểm khả thi gần nghiệm):", GOLD, 21),
            ("• f(x̃) = −log(1.9) + 0.01 ≈ −0.6319   (lệch Δ = 0.0612).", WHITE, 20),
            ("• Với ε = 0.10:  Δ = 0.0612 ≤ 0.10  ⇒  0.1-cận tối ưu ✓", MINT, 20),
            ("• Với ε = 0.05:  Δ = 0.0612 > 0.05  ⇒  KHÔNG 0.05-cận tối ưu ✗", CORAL, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        d_til = Dot(pt2(1.9, 0.1), radius=0.095, color=PINK)
        l_til = Text("x̃=(1.9,0.1)", font=SANS, font_size=16, color=PINK).next_to(d_til, UP + LEFT, buff=0.14)
        self.play(FadeIn(d_til), FadeIn(l_til), run_time=1.0)

        eps_tr = ValueTracker(0.45)

        def make_eps_zone():
            eps = eps_tr.get_value()
            c_lim = f_star + eps
            # Build polygon inside F where -ln(x1) + x2^2 <= c_lim <=> x1 >= exp(x2^2 - c_lim)
            # Intersect with x1 + x2 <= 2 and x2 >= 0
            x2_max = 0.0
            for cand in np.linspace(0.0, 1.5, 80):
                if math.exp(cand * cand - c_lim) + cand <= 2.0:
                    x2_max = cand
            x2_max = max(0.02, x2_max)
            ys_up = np.linspace(0.0, x2_max, 24)
            poly_pts = [pt2(2.0, 0.0)]
            for v2 in ys_up:
                poly_pts.append(pt2(2.0 - v2, v2))
            for v2 in reversed(ys_up):
                v1 = min(2.0 - v2, math.exp(v2 * v2 - c_lim))
                poly_pts.append(pt2(v1, v2))
            ok = gap_tilde <= eps
            col = MINT if ok else CORAL
            zone = Polygon(*poly_pts, fill_color=col, fill_opacity=0.35, stroke_color=col, stroke_width=3.2)
            st = "x̃ NẰM TRONG ✓" if ok else "x̃ BỊ LOẠI ✗"
            read = fit_readout(f"ε = {eps:.3f}  ·  Δ(x̃) = 0.0612   [{st}]", col)
            return VGroup(zone, read)

        eps_obj = always_redraw(make_eps_zone)
        self.add(eps_obj)
        self.play(eps_tr.animate.set_value(0.10), run_time=11.0, rate_func=smooth)
        self.wait(4.5)
        self.play(eps_tr.animate.set_value(0.05), run_time=9.5, rate_func=smooth)
        self.wait(4.5)
        self.play(eps_tr.animate.set_value(0.12), run_time=6.5, rate_func=smooth)
        self.wait(2.5)
        self.remove(eps_obj)
        self.play(FadeOut(Group(cap3, card3, d_opt, l_opt, d_til, l_til, base_2d)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Why Equality Constraints Must Be Affine (3D Neon)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Mảnh ghép 4 · Vì sao ràng buộc đẳng thức hⱼ(x)=0 phải AFFINE?", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("hⱼ(x) = 0  ⇔  hⱼ(x) ≤ 0  VÀ  −hⱼ(x) ≤ 0:", GOLD, 21),
            ("• Mặt cong h(x)=0 (vòng tròn): dây cung rời khỏi mặt → KHÔNG lồi ✗", CORAL, 20),
            ("• Siêu phẳng affine aᵀx = b: mọi dây cung nằm gọn trong mặt → LỒI ✓", MINT, 20),
            ("• Do đó tập khả thi S luôn là tập lồi (đa diện / polytope).", CYAN, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.0)
        th_c = np.linspace(0, 2 * math.pi, 48, endpoint=False)
        circ_3d = np.column_stack([1.15 * np.cos(th_c), 1.15 * np.sin(th_c), np.full_like(th_c, 0.95)])
        pA_3d = np.array([1.15, 0.0, 0.95])
        pB_3d = np.array([-0.55, 1.01, 0.95])
        # Affine plane z = -0.85
        sq_3d = np.array([
            [-1.35, -1.15, -0.85], [1.35, -1.15, -0.85],
            [1.35, 1.15, -0.85], [-1.35, 1.15, -0.85],
        ])
        qA_3d = np.array([-0.9, -0.5, -0.85])
        qB_3d = np.array([0.9, 0.6, -0.85])

        def make_3d_eq():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            # Top: curved non-affine circle + chord outside
            crot = circ_3d @ R.T
            cpts = [np.array([p[0] * 1.05, 0.35 + p[1] * 1.05, 0.0]) for p in crot]
            cpts.append(cpts[0])
            g.add(VMobject(color=CORAL, stroke_width=4.2).set_points_smoothly(cpts))
            pa2 = (pA_3d @ R.T)[:2] * 1.05 + np.array([0, 0.35])
            pb2 = (pB_3d @ R.T)[:2] * 1.05 + np.array([0, 0.35])
            g.add(Line([pa2[0], pa2[1], 0], [pb2[0], pb2[1], 0], color=GOLD, stroke_width=3.6))
            g.add(Dot([pa2[0], pa2[1], 0], radius=0.09, color=GOLD))
            g.add(Dot([pb2[0], pb2[1], 0], radius=0.09, color=GOLD))
            # Bottom: affine plane + chord inside
            srot = sq_3d @ R.T
            spts = [np.array([p[0] * 1.05, 0.35 + p[1] * 1.05, 0.0]) for p in srot]
            g.add(Polygon(*spts, fill_color=MINT, fill_opacity=0.22, stroke_color=MINT, stroke_width=3.4))
            qa2 = (qA_3d @ R.T)[:2] * 1.05 + np.array([0, 0.35])
            qb2 = (qB_3d @ R.T)[:2] * 1.05 + np.array([0, 0.35])
            g.add(Line([qa2[0], qa2[1], 0], [qb2[0], qb2[1], 0], color=CYAN, stroke_width=3.8))
            g.add(Dot([qa2[0], qa2[1], 0], radius=0.09, color=CYAN))
            g.add(Dot([qb2[0], qb2[1], 0], radius=0.09, color=CYAN))
            return g

        eq3d = always_redraw(make_3d_eq)
        self.add(eq3d)
        self.play(az_tr.animate.set_value(4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.8)
        self.remove(eq3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Thuật ngữ chuẩn Tối ưu hóa Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Miền D = dom(f) ∩ ⋂dom(gᵢ) ∩ ⋂dom(hⱼ)  (ℱ ⊆ D).", CORAL, 20),
            ("• Ràng buộc lồi gᵢ(x) ≤ 0  &  đẳng thức affine hⱼ(x) = 0.", CYAN, 20),
            ("• Tích cực: gᵢ(x*) = 0   |   ε-cận tối ưu: f(x) ≤ f* + ε.", GOLD, 20),
            ("• Cực tiểu hóa f lồi  ⇔  Cực đại hóa −f lõm.", LAVENDER, 20),
            ("• Bài học 04-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
