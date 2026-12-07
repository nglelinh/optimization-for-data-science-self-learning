"""Manim 3D-neon reel (>= 3 min): Generalized Inequalities, Loewner Order & Minimum vs Minimal.
Lesson: 02-04 Generalized inequalities (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-04 ──────────────────────────────────
# Loewner order example on S_+^2
MAT_A = np.array([[3.0, 1.0], [1.0, 2.0]])
MAT_B = np.array([[2.0, 0.0], [0.0, 1.0]])
MAT_C = np.array([[3.0, 0.0], [0.0, 0.0]])

DIFF_AB = MAT_A - MAT_B  # [[1, 1], [1, 1]] -> eigvals 2, 0 (>= 0) => B <= A
DIFF_CB = MAT_C - MAT_B  # [[1, 0], [0, -1]] -> eigvals 1, -1 => incomparable!
EIG_AB = np.sort(np.linalg.eigvalsh(DIFF_AB))
EIG_CB = np.sort(np.linalg.eigvalsh(DIFF_CB))
assert np.allclose(EIG_AB, np.array([0.0, 2.0]))
assert np.allclose(EIG_CB, np.array([-1.0, 1.0]))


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


class OptGenIneq(Scene):
    def construct(self):
        stars = make_starfield(90, seed=240)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · TẬP LỒI & THỨ TỰ HÌNH NÓN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bất đẳng thức tổng quát", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Hình nón thích hợp · Tối tiểu vs Cực tiểu", size=33, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Proper Cone K (4 Conditions: Convex, Closed, Solid, Pointed)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Hình nón thích hợp K (Proper Cone): Đủ 4 điều kiện", color=CYAN, size=23, y=4.05)
        card1 = badge_box([
            ("K là hình nón thích hợp nếu: Lồi · Đóng · Đặc · Nhọn:", GOLD, 21),
            ("• Đặc (solid): có phần trong int(K) ≠ ∅ (chứa quả cầu mở).", CYAN, 20),
            ("• Nhọn (pointed): K ∩ (−K) = {0} (không chứa cả đường thẳng).", MINT, 20),
            ("• Nhờ 4 điều kiện, ⪯_K có tính phản xạ, phản đối xứng, bắc cầu!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Sweep half-angle alpha of a 2D cone from 0 deg (not solid) -> 45 deg (proper!) -> 90 deg (not pointed!)
        ang_tr = ValueTracker(0.01)

        def make_cone_test():
            a = ang_tr.get_value()  # radians, half-angle around +45 deg axis
            axis = math.pi / 4.0
            a1 = axis - a
            a2 = axis + a
            r = 2.15
            if a < 0.06:
                col = CORAL
                st = "Góc = 0° (Tia 1D): KHÔNG ĐẶC (int K = ∅) ✗"
            elif a > math.pi / 2.0 - 0.06:
                col = CORAL
                st = "Góc = 180° (Nửa mặt phẳng): KHÔNG NHỌN ✗"
            else:
                col = MINT
                st = f"Góc mở = {math.degrees(2*a):.0f}°: HÌNH NÓN THÍCH HỢP ✓"
            pts = [orig]
            for k in range(25):
                t = a1 + (a2 - a1) * k / 24.0
                pts.append(orig + np.array([r * math.cos(t), r * math.sin(t), 0]))
            sector = Polygon(*pts, color=col, fill_color=col, fill_opacity=0.25, stroke_width=3.6)
            ray1 = Line(orig, orig + np.array([r * math.cos(a1), r * math.sin(a1), 0]), color=col, stroke_width=4.2)
            ray2 = Line(orig, orig + np.array([r * math.cos(a2), r * math.sin(a2), 0]), color=col, stroke_width=4.2)
            # Interior ball (shrinks to 0 if not solid)
            ball_r = max(0.01, min(0.32, 0.85 * math.sin(a)))
            ball_c = orig + np.array([1.25 * math.cos(axis), 1.25 * math.sin(axis), 0])
            ball = Circle(radius=ball_r, color=GOLD, fill_color=GOLD, fill_opacity=0.35, stroke_width=2.2).move_to(ball_c)
            lbl = Text(st, font=SANS, font_size=21, color=col).move_to([0, 2.85, 0])
            return VGroup(sector, ray1, ray2, ball, Dot(orig, color=WHITE, radius=0.07), lbl)

        cone_dyn = always_redraw(make_cone_test)
        self.add(cone_dyn)
        self.wait(2.5)
        self.play(ang_tr.animate.set_value(math.pi / 4.0), run_time=8.5, rate_func=smooth)
        self.wait(3.5)
        self.play(ang_tr.animate.set_value(math.pi / 2.0), run_time=8.5, rate_func=smooth)
        self.wait(3.5)
        self.play(ang_tr.animate.set_value(math.pi / 4.0), run_time=6.5, rate_func=smooth)
        self.wait(2.2)

        self.remove(cone_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Partial Order x <=_K y on K = R_+^2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Thứ tự bộ phận: x ⪯_K y ⇔ y − x ∈ K (K = ℝ₊²)", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("Khác với trục số ℝ, hai vector có thể KHÔNG SO SÁNH ĐƯỢC:", GOLD, 21),
            ("• Vùng xanh (y ∈ x + K): y₁ ≥ x₁ và y₂ ≥ x₂  ⇒  x ⪯_K y.", MINT, 20),
            ("• Vùng lam (y ∈ x − K): y₁ ≤ x₁ và y₂ ≤ x₂  ⇒  y ⪯_K x.", CYAN, 20),
            ("• Hai góc còn lại: KHÔNG SO SÁNH ĐƯỢC (thứ tự bộ phận)!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Draw 4 quadrants around x = orig
        q_size = 2.35
        q_tr = Polygon(orig, orig + RIGHT * q_size, orig + RIGHT * q_size + UP * q_size, orig + UP * q_size,
                       color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=2.2)
        q_bl = Polygon(orig, orig + LEFT * q_size, orig + LEFT * q_size + DOWN * q_size, orig + DOWN * q_size,
                       color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=2.2)
        q_tl = Polygon(orig, orig + LEFT * q_size, orig + LEFT * q_size + UP * q_size, orig + UP * q_size,
                       color=CORAL, fill_color=CORAL, fill_opacity=0.10, stroke_width=1.4)
        q_br = Polygon(orig, orig + RIGHT * q_size, orig + RIGHT * q_size + DOWN * q_size, orig + DOWN * q_size,
                       color=CORAL, fill_color=CORAL, fill_opacity=0.10, stroke_width=1.4)
        lx = Dot(orig, radius=0.10, color=WHITE)
        lbl_x = Text("x", font=SANS, font_size=22, color=WHITE).next_to(lx, UL, buff=0.12)
        l_tr = Text("x + K (y ⪰ x)", font=SANS, font_size=19, color=MINT).move_to(orig + np.array([1.25, 1.85, 0]))
        l_bl = Text("x − K (y ⪯ x)", font=SANS, font_size=19, color=CYAN).move_to(orig + np.array([-1.25, -1.85, 0]))
        self.play(FadeIn(q_tr), FadeIn(q_bl), FadeIn(q_tl), FadeIn(q_br), FadeIn(lx), FadeIn(lbl_x), FadeIn(l_tr), FadeIn(l_bl), run_time=2.0)

        # Orbit point y around x and classify live!
        orb_tr = ValueTracker(0.35)

        def make_y_orbit():
            th = orb_tr.get_value()
            r = 1.55
            dx = r * math.cos(th)
            dy = r * math.sin(th)
            py = orig + np.array([dx, dy, 0])
            if dx >= 0 and dy >= 0:
                col = MINT
                msg = f"y − x ∈ K  ⇒  x ⪯ y  (So sánh được ✓)"
            elif dx <= 0 and dy <= 0:
                col = CYAN
                msg = f"x − y ∈ K  ⇒  y ⪯ x  (So sánh được ✓)"
            else:
                col = CORAL
                msg = f"y − x ∉ K, x − y ∉ K  ⇒  KHÔNG SO SÁNH ĐƯỢC!"
            arr = Arrow(orig, py, buff=0.06, color=col, stroke_width=4.5)
            dy_dot = Dot(py, radius=0.10, color=col)
            dy_lbl = Text("y", font=SANS, font_size=22, color=col).next_to(dy_dot, UR, buff=0.08)
            banner = Text(msg, font=SANS, font_size=20, color=col).move_to([0, 2.85, 0])
            return VGroup(arr, dy_dot, dy_lbl, banner)

        orb_dyn = always_redraw(make_y_orbit)
        self.add(orb_dyn)
        self.play(orb_tr.animate.set_value(0.35 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.play(orb_tr.animate.set_value(0.35 + 3.0 * math.pi), run_time=10.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(orb_dyn)
        self.play(FadeOut(Group(cap2, card2, q_tr, q_bl, q_tl, q_br, lx, lbl_x, l_tr, l_bl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Loewner Order on 3D PSD Cone S_+^2 (Exact Lesson Example!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Thứ tự Loewner trên nón ma trận S₊² (Ví dụ bài học)", color=LAVENDER, size=22, y=4.05)
        card3 = badge_box([
            ("A = [[3,1],[1,2]],  B = [[2,0],[0,1]],  C = [[3,0],[0,0]]:", GOLD, 20),
            ("• A − B = [[1,1],[1,1]] có λ = 2, 0 ≥ 0  ⇒  A − B ∈ S₊² (B ⪯ A)!", MINT, 20),
            ("• C − B = [[1,0],[0,−1]] có λ = +1, −1  ⇒  ngoài S₊² và −S₊²!", CORAL, 20),
            ("⇒ B và C KHÔNG SO SÁNH ĐƯỢC theo thứ tự Loewner!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Project 3D PSD cone {(x, y, z) : x>=0, z>=0, xz >= y^2}
        # Re-parametrize: u = (x+z)/2 >= 0 (cone height), v = (x-z)/2, w = y => u^2 >= v^2 + w^2!
        # That's a standard 45-degree circular cone along +Z (height u)!
        # A - B = [[1,1],[1,1]] => u=1, v=0, w=1 (on boundary: u^2 = 1 = 0^2 + 1^2!)
        # C - B = [[1,0],[0,-1]] => u=0, v=1, w=0 (outside cone: u=0 < sqrt(1^2+0)=1!)
        az_tr = ValueTracker(0.45)

        def proj3(pt3, R):
            q = R @ pt3
            return orig + np.array([q[0] * 1.15, q[1] * 1.15 - 0.65, 0.0])

        def make_psd_cone():
            az = az_tr.get_value()
            R = rot_matrix(elev=0.38, azim=az)
            g = VGroup()
            # 3 horizontal rings at u = 0.7, 1.3, 1.9
            ths = np.linspace(0, 2 * math.pi, 48)
            for u_h in (0.7, 1.3, 1.9):
                pts = [proj3(np.array([u_h * math.cos(t), u_h * math.sin(t), u_h]), R) for t in ths]
                g.add(VMobject(color=LAVENDER, stroke_width=2.0, stroke_opacity=0.65).set_points_smoothly(pts))
            # 8 generator rays
            for k in range(8):
                t = k * math.pi / 4.0
                p0 = proj3(np.array([0.0, 0.0, 0.0]), R)
                p1 = proj3(np.array([1.9 * math.cos(t), 1.9 * math.sin(t), 1.9]), R)
                g.add(Line(p0, p1, color=CYAN, stroke_width=1.8, stroke_opacity=0.50))
            # Point A - B = (v=0, w=1, u=1) -> on boundary of S_+^2!
            p_ab = proj3(np.array([0.0, 1.0, 1.0]), R)
            g.add(Arrow(proj3(np.zeros(3), R), p_ab, buff=0, color=MINT, stroke_width=4.5))
            g.add(Dot(p_ab, radius=0.10, color=MINT))
            g.add(Text("A−B ∈ ∂S₊² (B ⪯ A ✓)", font=SANS, font_size=18, color=MINT).next_to(p_ab, UR, buff=0.08))
            # Point C - B = (v=1, w=0, u=0) -> outside S_+^2!
            p_cb = proj3(np.array([1.2, 0.0, 0.0]), R)
            g.add(Arrow(proj3(np.zeros(3), R), p_cb, buff=0, color=CORAL, stroke_width=4.5))
            g.add(Dot(p_cb, radius=0.10, color=CORAL))
            g.add(Text("C−B ∉ S₊² (✗)", font=SANS, font_size=18, color=CORAL).next_to(p_cb, DR, buff=0.08))
            g.add(Text("Hình nón nửa xác định dương S₊² (3D)", font=SANS, font_size=21, color=LAVENDER).move_to([0, 2.85, 0]))
            return g

        psd_dyn = always_redraw(make_psd_cone)
        self.add(psd_dyn)
        self.play(az_tr.animate.set_value(0.45 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.play(az_tr.animate.set_value(0.45 + 3.2 * math.pi), run_time=15.0, rate_func=smooth)
        self.wait(4.5)

        self.remove(psd_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Minimum vs Minimal (Pareto Frontier) in R_+^2
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Phần tử Tối tiểu (Minimum) vs Cực tiểu (Pareto)", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Phân biệt cốt lõi trong tối ưu hóa đa mục tiêu (K = ℝ₊²):", GOLD, 21),
            ("• Trái (Tối tiểu x₁): S₁ ⊆ x₁ + K (duy nhất, nhỏ hơn MỌI điểm).", CYAN, 20),
            ("• Phải (Cực tiểu x₂): (x₂ − K) ∩ S₂ = {x₂} (không bị điểm nào vượt trội).", MINT, 20),
            ("• Tập hợp mọi điểm cực tiểu tạo thành Biên tối ưu Pareto!", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        lc = np.array([-1.55, 0.25, 0.0])
        rc = np.array([1.55, 0.25, 0.0])

        # Left: S1 has unique minimum x1 at bottom-left corner
        x1_pt = lc + np.array([-0.85, -0.85, 0])
        s1_poly = Polygon(
            x1_pt,
            lc + np.array([0.85, -0.55, 0]),
            lc + np.array([1.05, 0.95, 0]),
            lc + np.array([-0.55, 0.85, 0]),
            color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=3.2,
        )
        cone_x1 = Polygon(
            x1_pt, x1_pt + RIGHT * 2.1, x1_pt + RIGHT * 2.1 + UP * 2.1, x1_pt + UP * 2.1,
            color=GOLD, fill_color=GOLD, fill_opacity=0.10, stroke_width=2.0,
        )
        l_hdr = Text("Tối tiểu (Minimum)", font=SANS, font_size=21, color=CYAN).move_to(lc + UP * 2.25)
        l_sub = Text("S₁ ⊆ x₁ + K (duy nhất)", font=SANS, font_size=18, color=GOLD).move_to(lc + DOWN * 1.95)
        d_x1 = Dot(x1_pt, radius=0.10, color=GOLD)

        # Right: S2 is a disk/quarter-convex shape with a curved Pareto frontier
        r_hdr = Text("Cực tiểu (Pareto)", font=SANS, font_size=21, color=MINT).move_to(rc + UP * 2.25)
        r_sub = Text("(x − K) ∩ S₂ = {x}", font=SANS, font_size=18, color=PINK).move_to(rc + DOWN * 1.95)
        s2_circ = Circle(radius=1.05, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=2.6).move_to(rc + np.array([0.15, 0.15, 0]))
        pareto_arc = Arc(
            radius=1.05, start_angle=math.pi, angle=math.pi / 2.0,
            color=PINK, stroke_width=6.0,
        ).move_arc_center_to(rc + np.array([0.15, 0.15, 0]))

        self.play(
            FadeIn(l_hdr), FadeIn(l_sub), FadeIn(cone_x1), FadeIn(s1_poly), FadeIn(d_x1),
            FadeIn(r_hdr), FadeIn(r_sub), FadeIn(s2_circ), Create(pareto_arc),
            run_time=2.5,
        )

        # Sweep x2 along the Pareto frontier showing (x2 - K) never enters S2!
        p_tr = ValueTracker(math.pi + 0.08)

        def make_pareto_probe():
            a = p_tr.get_value()
            ctr = rc + np.array([0.15, 0.15, 0])
            px = ctr + np.array([1.05 * math.cos(a), 1.05 * math.sin(a), 0])
            neg_cone = Polygon(
                px, px + LEFT * 0.95, px + LEFT * 0.95 + DOWN * 0.95, px + DOWN * 0.95,
                color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=2.4,
            )
            dx = Dot(px, radius=0.10, color=WHITE)
            return VGroup(neg_cone, dx)

        par_dyn = always_redraw(make_pareto_probe)
        self.add(par_dyn)
        self.play(p_tr.animate.set_value(1.5 * math.pi - 0.08), run_time=12.0, rate_func=smooth)
        self.play(p_tr.animate.set_value(math.pi + 0.08), run_time=10.0, rate_func=smooth)
        self.play(p_tr.animate.set_value(1.25 * math.pi), run_time=6.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(par_dyn)
        self.play(FadeOut(Group(
            cap4, card4, l_hdr, l_sub, cone_x1, s1_poly, d_x1,
            r_hdr, r_sub, s2_circ, pareto_arc,
        )), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Bất đẳng thức tổng quát & Biên Pareto", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Hình nón thích hợp K: Lồi, Đóng, Đặc (int K ≠ ∅), Nhọn (K ∩ −K = {0}).", CYAN, 21),
            ("2. Bất đẳng thức tổng quát: x ⪯_K y ⇔ y − x ∈ K (thứ tự bộ phận).", GOLD, 21),
            ("3. Thứ tự Loewner (K = S₊ⁿ): A ⪯ B ⇔ B − A ⪰ 0 (trị riêng ≥ 0).", LAVENDER, 21),
            ("4. Tối tiểu (S ⊆ x+K, duy nhất) ≠ Cực tiểu Pareto ((x−K) ∩ S = {x}).", PINK, 21),
            ("• Bài học 02-04 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
