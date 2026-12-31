"""Manim 3D-neon reel (>= 3 min): Chapter 01-01 Optimization Problems — Standard Form, Cost Allocation, Implicit Constraints & 4 Outcomes.
Lesson: 01-01 Bài toán tối ưu hóa? (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-01 ────────────────────────────────
# Worked example: min 3*x1 + 2*x2 s.t. x1 + x2 >= 5, x1 >= 1, x2 >= 2
# Vertices: A = (1, 4), B = (3, 2)
A_PT = np.array([1.0, 4.0])
B_PT = np.array([3.0, 2.0])
C_VEC = np.array([3.0, 2.0])
assert abs(float(C_VEC @ A_PT) - 11.0) < 1e-9
assert abs(float(C_VEC @ B_PT) - 13.0) < 1e-9
# Active constraints at A: g1 = 5 - x1 - x2 = 0, g2 = 1 - x1 = 0; slack: g3 = 2 - x2 = -2 < 0
assert abs(5.0 - A_PT[0] - A_PT[1]) < 1e-9
assert abs(1.0 - A_PT[0]) < 1e-9
assert abs((2.0 - A_PT[1]) - (-2.0)) < 1e-9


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


class OptCh01Problems(Scene):
    def construct(self):
        stars = make_starfield(90, seed=101)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Standard Form Anatomy min f0(x) s.t. gi <= 0, hj = 0
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · BÀI 01-01 · BÀI TOÁN TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Giải phẫu Bài toán Tối ưu", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Dạng chuẩn, Miền khả thi & p*", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Dịch câu chuyện thực tế thành: min f₀(x), gᵢ(x) ≤ 0, hⱼ(x) = 0", color=SKY, size=23, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        orig = np.array([0.0, 0.35, 0.0])
        # Draw a glowing feasible polygon + sweeping objective contours
        poly_pts = [
            orig + np.array([-1.5, -1.1, 0]),
            orig + np.array([1.4, -1.3, 0]),
            orig + np.array([1.8, 0.9, 0]),
            orig + np.array([0.2, 1.8, 0]),
            orig + np.array([-1.6, 0.8, 0]),
        ]
        feas = Polygon(*poly_pts, fill_color=TEAL, fill_opacity=0.22, stroke_color=TEAL, stroke_width=3.2)
        feas_lbl = Text("Miền khả thi C\n(gᵢ(x) ≤ 0)", font=SANS, font_size=20, color=MINT).move_to(orig + np.array([-0.1, 0.15, 0]))

        # Equality constraint line cutting across feasible polygon
        eq_line = Line(orig + np.array([-2.2, -0.4, 0]), orig + np.array([2.2, 1.35, 0]), color=LAVENDER, stroke_width=3.5)
        eq_lbl = Text("h₁(x) = 0", font=SANS, font_size=19, color=LAVENDER).move_to(orig + np.array([1.55, 1.48, 0]))

        card1 = badge_box([
            ("Bốn mảnh ghép của dạng chuẩn tối ưu hóa:", GOLD, 22),
            ("• Biến quyết định x ∈ ℝⁿ: đại lượng ta điều chỉnh được.", WHITE, 21),
            ("• Hàm mục tiêu f₀(x): chi phí cần tối thiểu (max u ⇔ min −u).", CYAN, 20),
            ("• Miền khả thi C: tập x thỏa mọi gᵢ(x) ≤ 0 và hⱼ(x) = 0.", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(feas), FadeIn(feas_lbl), Create(eq_line), FadeIn(eq_lbl), FadeIn(card1), run_time=2.2)

        # Sweeping contour circles centered at (-1.8, 1.9) to hit intersection of h1=0 and left edge of C
        c_center = orig + np.array([-2.1, 1.5, 0])
        r_tr = ValueTracker(0.45)

        def make_contour1():
            r = r_tr.get_value()
            g = VGroup()
            g.add(Circle(radius=r, color=GOLD, stroke_width=3.4).move_to(c_center))
            if r > 0.7:
                g.add(Circle(radius=r - 0.55, color=GOLD, stroke_width=1.8, stroke_opacity=0.45).move_to(c_center))
            g.add(Text(f"Đường mức f₀(x) = {r*4.0:.1f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.95, 0]))
            return g

        cnt_dyn = always_redraw(make_contour1)
        self.add(cnt_dyn)
        self.play(r_tr.animate.set_value(1.52), run_time=12.0, rate_func=smooth)
        xstar1 = orig + np.array([-1.05, 0.06, 0])
        opt1_dot = Dot(xstar1, radius=0.11, color=GOLD)
        opt1_lbl = Text("x* (Nghiệm tối ưu, p* = f₀(x*))", font=SANS, font_size=19, color=GOLD).move_to(orig + np.array([0.35, -1.95, 0]))
        self.play(FadeIn(opt1_dot), FadeIn(opt1_lbl), run_time=1.4)
        self.wait(19.6)

        self.remove(cnt_dyn)
        self.play(FadeOut(Group(cap1, card1, feas, feas_lbl, eq_line, eq_lbl, opt1_dot, opt1_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Example — Cost Allocation min 3x1 + 2x2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Ví dụ bài học · min 3x₁ + 2x₂  (x₁+x₂ ≥ 5, x₁ ≥ 1, x₂ ≥ 2)", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("Chuẩn hóa ≤ 0: g₁ = 5−x₁−x₂ ≤ 0, g₂ = 1−x₁ ≤ 0, g₃ = 2−x₂ ≤ 0", GOLD, 20),
            ("• Hai đỉnh biên dưới: A = (1, 4) ⇒ f₀ = 11  |  B = (3, 2) ⇒ f₀ = 13", CYAN, 20),
            ("• Nghiệm tối ưu duy nhất: x* = (1, 4)ᵀ, giá trị tối ưu p* = 11 triệu!", MINT, 20),
            ("• Tại x*: g₁=0, g₂=0 (ràng buộc CHẶT), g₃=−2 < 0 (ràng buộc lỏng).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x1, x2):
            sx = -2.25 + x1 * 0.72
            sy = -1.95 + x2 * 0.72
            return np.array([sx, sy, 0.0])

        ax2_x = Arrow(pt2(0, 0), pt2(6.5, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, 0), pt2(0, 6.4), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        l2_x = Text("x₁ (tấn)", font=SANS, font_size=18, color=WHITE).next_to(ax2_x.get_end(), DOWN, buff=0.12)
        l2_y = Text("x₂ (tấn)", font=SANS, font_size=18, color=WHITE).next_to(ax2_y.get_end(), RIGHT, buff=0.12)

        # Feasible polygon clipped to [0, 6.2] x [0, 6.0]
        fpoly2 = Polygon(
            pt2(1, 4), pt2(3, 2), pt2(6.1, 2), pt2(6.1, 6.0), pt2(1, 6.0),
            fill_color=TEAL, fill_opacity=0.26, stroke_width=0,
        )
        # Boundary lines
        line_g1 = Line(pt2(0, 5), pt2(5, 0), color=CYAN, stroke_width=3.0)
        line_g2 = Line(pt2(1, 0), pt2(1, 6.0), color=PINK, stroke_width=3.0)
        line_g3 = Line(pt2(0, 2), pt2(6.1, 2), color=LAVENDER, stroke_width=3.0)

        dot_a = Dot(pt2(1, 4), radius=0.11, color=MINT)
        lbl_a = Text("A(1,4) → 11", font=SANS, font_size=18, color=MINT).next_to(dot_a, RIGHT, buff=0.14).shift(UP * 0.12)
        dot_b = Dot(pt2(3, 2), radius=0.10, color=CORAL)
        lbl_b = Text("B(3,2) → 13", font=SANS, font_size=18, color=CORAL).next_to(dot_b, UP, buff=0.16).shift(RIGHT * 0.25)

        self.play(
            Create(ax2_x), Create(ax2_y), FadeIn(l2_x), FadeIn(l2_y),
            FadeIn(fpoly2), Create(line_g1), Create(line_g2), Create(line_g3),
            run_time=2.5,
        )
        self.play(FadeIn(dot_a), FadeIn(lbl_a), FadeIn(dot_b), FadeIn(lbl_b), run_time=1.4)

        # Sweep cost line 3*x1 + 2*x2 = c from c = 20 -> 13 -> 11
        c_tr = ValueTracker(20.0)

        def make_cost_line():
            c = c_tr.get_value()
            # Line from x1 = 0 (x2 = c/2) to x2 = 0 (x1 = c/3), clipped to [0, 6.1] x [0, 6.0]
            pts = []
            for x1 in (0.0, 6.1):
                x2 = (c - 3.0 * x1) / 2.0
                if 0.0 <= x2 <= 6.0:
                    pts.append((x1, x2))
            for x2 in (0.0, 6.0):
                x1 = (c - 2.0 * x2) / 3.0
                if 0.0 <= x1 <= 6.1:
                    pts.append((x1, x2))
            pts = sorted(set(pts))
            g = VGroup()
            if len(pts) >= 2:
                col = MINT if abs(c - 11.0) < 0.15 else GOLD
                g.add(Line(pt2(*pts[0]), pt2(*pts[-1]), color=col, stroke_width=4.4))
            status = f"Chi phí 3x₁ + 2x₂ = {c:.1f}" + ("  ★ TỐI ƯU p* = 11!" if abs(c - 11.0) < 0.15 else "")
            g.add(Text(status, font=SANS, font_size=21, color=MINT if abs(c - 11.0) < 0.15 else GOLD).move_to([0, 2.95, 0]))
            return g

        cost_dyn = always_redraw(make_cost_line)
        self.add(cost_dyn)
        self.play(c_tr.animate.set_value(13.0), run_time=8.0, rate_func=smooth)
        self.wait(3.5)
        self.play(c_tr.animate.set_value(11.0), run_time=7.0, rate_func=smooth)
        ring_a = Circle(radius=0.22, color=MINT, stroke_width=3.2).move_to(pt2(1, 4))
        self.play(Create(ring_a), run_time=1.0)
        self.wait(20.2)

        self.remove(cost_dyn)
        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, l2_x, l2_y, fpoly2, line_g1, line_g2, line_g3, dot_a, lbl_a, dot_b, lbl_b, ring_a)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Explicit vs Implicit Constraints (min log(x))
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Ràng buộc tường minh vs. Ràng buộc ngầm: min log(x)", color=PINK, size=24, y=4.05)
        card3 = badge_box([
            ("Miền xác định chung:  D = dom(f) ∩ ⋂ dom(gᵢ) ∩ ⋂ dom(hⱼ)", GOLD, 21),
            ("• Xét min log(x): không ghi ràng buộc nào, nhưng dom(log) = (0, +∞)!", WHITE, 20),
            ("• Ràng buộc ngầm x > 0 ngăn biến đi vào vùng đỏ x ≤ 0.", CORAL, 21),
            ("• Khi x → 0⁺ thì log(x) → −∞ (không bị chặn dưới, p* = −∞)!", CYAN, 21),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(x, y):
            sx = -0.65 + x * 0.72
            sy = 0.55 + y * 0.62
            return np.array([sx, sy, 0.0])

        # Forbidden zone x <= 0
        forb = Rectangle(width=2.1, height=4.8, fill_color=CORAL, fill_opacity=0.18, stroke_color=CORAL, stroke_width=2.0).move_to([-1.7, 0.35, 0])
        forb_lbl = Text("Vùng cấm\nx ≤ 0\n(ngoài dom)", font=SANS, font_size=19, color=CORAL).move_to([-1.7, 0.6, 0])

        ax3_x = Arrow(pt3(-2.5, 0), pt3(4.5, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -3.6), pt3(0, 3.2), buff=0, color=CORAL, stroke_width=3.2)
        xs3 = np.linspace(0.05, 4.3, 140)
        log_curve = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([pt3(x, math.log(x)) for x in xs3])
        log_lbl = Text("f(x) = ln(x)", font=SANS, font_size=21, color=CYAN).move_to(pt3(2.8, 1.65))

        self.play(FadeIn(forb), FadeIn(forb_lbl), Create(ax3_x), Create(ax3_y), Create(log_curve), FadeIn(log_lbl), run_time=2.4)

        x_tr = ValueTracker(3.5)

        def make_log_dot():
            xv = x_tr.get_value()
            yv = math.log(xv)
            p = pt3(xv, yv)
            g = VGroup()
            g.add(Dot(p, radius=0.16, color=GOLD).set_opacity(0.32))
            g.add(Dot(p, radius=0.09, color=GOLD))
            g.add(Text(f"x = {xv:.2f} > 0  ⇒  ln(x) = {yv:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.95, 0]))
            return g

        ld_dyn = always_redraw(make_log_dot)
        self.add(ld_dyn)
        self.play(x_tr.animate.set_value(0.08), run_time=14.0, rate_func=smooth)
        self.wait(19.2)

        self.remove(ld_dyn)
        self.play(FadeOut(Group(cap3, card3, forb, forb_lbl, ax3_x, ax3_y, log_curve, log_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Four Possible Outcomes of an Optimization Problem
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bốn kịch bản nghiệm (X_opt) và giá trị tối ưu (p*)", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Luôn phân biệt rõ giá trị tối ưu p* với nghiệm tối ưu x*:", GOLD, 22),
            ("• (1) Nghiệm duy nhất x*  |  (2) Vô số nghiệm cùng đạt p*.", MINT, 21),
            ("• (3) Vô nghiệm (Infeasible, C = ∅) ⇒ quy ước p* = +∞.", CORAL, 21),
            ("• (4) Không bị chặn dưới (Unbounded) ⇒ p* = −∞.", CYAN, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        centers = [
            (np.array([-1.35, 1.55, 0]), "1. Duy nhất x*", MINT),
            (np.array([1.35, 1.55, 0]), "2. Vô số x*", CYAN),
            (np.array([-1.35, -0.95, 0]), "3. Vô nghiệm (p*=+∞)", CORAL),
            (np.array([1.35, -0.95, 0]), "4. Không chặn (p*=−∞)", GOLD),
        ]
        panels = VGroup()
        for c, lbl, col in centers:
            box = RoundedRectangle(width=2.55, height=2.15, corner_radius=0.18, fill_color="#091d24", fill_opacity=0.85, stroke_color=col, stroke_width=2.2).move_to(c)
            t = Text(lbl, font=SANS, font_size=16, color=col)
            if t.width > 2.35:
                t.scale_to_fit_width(2.35)
            t.move_to(c + UP * 0.82)
            panels.add(VGroup(box, t))

        # Mini graphics inside each panel
        # 1: Parabola with single dot
        c0 = centers[0][0]
        p1_curve = VMobject(color=MINT, stroke_width=3.0).set_points_smoothly([c0 + np.array([x, 0.7 * x ** 2 - 0.55, 0]) for x in np.linspace(-0.85, 0.85, 40)])
        p1_dot = Dot(c0 + np.array([0, -0.55, 0]), radius=0.08, color=GOLD)

        # 2: Flat-bottomed convex function (segment of optima)
        c1 = centers[1][0]
        p2_curve = VMobject(color=CYAN, stroke_width=3.0).set_points_as_corners([
            c1 + np.array([-0.9, 0.35, 0]), c1 + np.array([-0.45, -0.5, 0]),
            c1 + np.array([0.45, -0.5, 0]), c1 + np.array([0.9, 0.35, 0]),
        ])
        p2_seg = Line(c1 + np.array([-0.45, -0.5, 0]), c1 + np.array([0.45, -0.5, 0]), color=GOLD, stroke_width=6.0)

        # 3: Two disjoint circles (empty intersection)
        c2 = centers[2][0]
        p3_a = Circle(radius=0.42, color=CORAL, fill_color=CORAL, fill_opacity=0.20, stroke_width=2.4).move_to(c2 + np.array([-0.52, -0.12, 0]))
        p3_b = Circle(radius=0.42, color=SKY, fill_color=SKY, fill_opacity=0.20, stroke_width=2.4).move_to(c2 + np.array([0.52, -0.12, 0]))
        p3_x = Text("C = ∅", font=SANS, font_size=20, color=CORAL).move_to(c2 + np.array([0, -0.75, 0]))

        # 4: Decreasing line going to -inf
        c3 = centers[3][0]
        p4_arr = Arrow(c3 + np.array([-0.8, 0.42, 0]), c3 + np.array([0.85, -0.75, 0]), buff=0, color=GOLD, stroke_width=4.0)

        minis = [VGroup(p1_curve, p1_dot), VGroup(p2_curve, p2_seg), VGroup(p3_a, p3_b, p3_x), VGroup(p4_arr)]

        for pan, mn in zip(panels, minis):
            self.play(FadeIn(pan), Create(mn), run_time=3.2)
            self.wait(2.2)

        self.wait(16.0)
        self.play(FadeOut(Group(cap4, card4, panels, *minis)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bài 01-01 Bài toán Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Dạng chuẩn: min f₀(x) thỏa gᵢ(x) ≤ 0 và hⱼ(x) = 0.", CYAN, 22),
            ("2. Cực đại hóa u(x) luôn đổi được về cực tiểu hóa −u(x).", GOLD, 22),
            ("3. Đừng quên ràng buộc ngầm từ miền xác định D = dom(f) ∩ ...", CORAL, 21),
            ("4. Ví dụ xưởng: x* = (1, 4), p* = 11; g₁, g₂ chặt, g₃ lỏng.", MINT, 21),
            ("5. Phân biệt rõ 4 kịch bản: duy nhất, vô số, vô nghiệm, không chặn.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
