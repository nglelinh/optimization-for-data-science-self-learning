"""Manim 3D-neon reel (>= 3 min): Set Theory Fundamentals for Optimization.
Lesson: 00-03-01 Cơ sở Lý thuyết tập hợp (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-03-01 ────────────────────────────────
# Feasible region D = S1 ∩ S2 ∩ S3:
#   S1: x1 + x2 <= 4,  S2: x1 >= 0, x2 >= 0,  S3: x1 <= 3
# Objective: min f(x1, x2) = -2*x1 - 3*x2
VERTICES = {
    "A": np.array([0.0, 0.0]),
    "B": np.array([3.0, 0.0]),
    "C": np.array([3.0, 1.0]),
    "E": np.array([0.0, 4.0]),
}
F_VALS = {k: float(-2.0 * v[0] - 3.0 * v[1]) for k, v in VERTICES.items()}
assert abs(F_VALS["A"] - 0.0) < 1e-9
assert abs(F_VALS["B"] - (-6.0)) < 1e-9
assert abs(F_VALS["C"] - (-9.0)) < 1e-9
assert abs(F_VALS["E"] - (-12.0)) < 1e-9
assert min(F_VALS, key=F_VALS.get) == "E"

# Set operations example from lesson: A = {1,2,3}, B = {3,4,5}
SET_A = {1, 2, 3}
SET_B = {3, 4, 5}
assert SET_A | SET_B == {1, 2, 3, 4, 5}
assert SET_A & SET_B == {3}
assert SET_A - SET_B == {1, 2}


def stage_text(txt, color, size=20, max_w=5.35):
    t = Text(txt, font=SANS, font_size=size, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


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


class OptSets(Scene):
    def construct(self):
        stars = make_starfield(90, seed=301)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Carving Feasible Region D = S₁ ∩ S₂ ∩ S₃
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · LÝ THUYẾT TẬP HỢP CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Cơ sở Lý thuyết tập hợp", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Miền khả thi & Tập mức dưới", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Dựng miền khả thi D = S₁ ∩ S₂ ∩ S₃ trong ℝ²", color=SKY, size=25, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        # Coordinate helper inside stage: x1 in [-0.3, 4.6], x2 in [-0.3, 4.6]
        def pt(x1, x2):
            return np.array([-1.95 + x1 * 0.88, -1.85 + x2 * 0.88, 0.0])

        ax_x = Arrow(pt(-0.35, 0), pt(4.65, 0), buff=0, color=WHITE, stroke_opacity=0.55, stroke_width=2.2)
        ax_y = Arrow(pt(0, -0.35), pt(0, 4.65), buff=0, color=WHITE, stroke_opacity=0.55, stroke_width=2.2)
        lbl_x = Text("x₁", font=SANS, font_size=20, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.12)
        lbl_y = Text("x₂", font=SANS, font_size=20, color=WHITE).next_to(ax_y.get_end(), LEFT, buff=0.12)

        ticks = VGroup()
        for v in (1, 2, 3, 4):
            px = pt(v, 0)
            py = pt(0, v)
            ticks.add(Line(px + DOWN * 0.07, px + UP * 0.07, color=WHITE, stroke_opacity=0.45))
            ticks.add(Text(str(v), font=SANS, font_size=15, color=WHITE).next_to(px, DOWN, buff=0.14))
            ticks.add(Line(py + LEFT * 0.07, py + RIGHT * 0.07, color=WHITE, stroke_opacity=0.45))
            ticks.add(Text(str(v), font=SANS, font_size=15, color=WHITE).next_to(py, LEFT, buff=0.14))

        card1 = badge_box([
            ("Bài toán ví dụ:  min f(x₁, x₂) = −2x₁ − 3x₂", GOLD, 23),
            ("• S₂: x₁ ≥ 0, x₂ ≥ 0  (góc phần tư thứ nhất)", CYAN, 21),
            ("• S₃: x₁ ≤ 3  (giới hạn sản phẩm 1)", LAVENDER, 21),
            ("• S₁: x₁ + x₂ ≤ 4  (tổng tài nguyên ≤ 4) ⇒ Giao D!", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(Create(ax_x), Create(ax_y), FadeIn(lbl_x), FadeIn(lbl_y), FadeIn(ticks), FadeIn(card1), run_time=2.0)

        # Step 1: S2 (first quadrant)
        s2_poly = Polygon(pt(0, 0), pt(4.4, 0), pt(4.4, 4.4), pt(0, 4.4),
                          fill_color=CYAN, fill_opacity=0.13, stroke_color=CYAN, stroke_width=1.8)
        s2_lbl = Text("S₂: x₁, x₂ ≥ 0", font=SANS, font_size=19, color=CYAN).move_to(pt(3.1, 4.05))
        self.play(FadeIn(s2_poly), FadeIn(s2_lbl), run_time=2.4)
        self.wait(2.8)

        # Step 2: Intersect with S3 (x1 <= 3)
        line_s3 = Line(pt(3, -0.25), pt(3, 4.5), color=LAVENDER, stroke_width=3.2)
        s3_poly = Polygon(pt(0, 0), pt(3, 0), pt(3, 4.4), pt(0, 4.4),
                          fill_color=LAVENDER, fill_opacity=0.18, stroke_width=0)
        s3_lbl = Text("x₁ = 3", font=SANS, font_size=18, color=LAVENDER).next_to(pt(3, 4.1), RIGHT, buff=0.12)
        self.play(Create(line_s3), FadeIn(s3_lbl), ReplacementTransform(s2_poly, s3_poly), FadeOut(s2_lbl), run_time=2.8)
        self.wait(3.0)

        # Step 3: Intersect with S1 (x1 + x2 <= 4) -> exact feasible polygon D
        line_s1 = Line(pt(-0.15, 4.15), pt(4.15, -0.15), color=GOLD, stroke_width=3.2)
        s1_lbl = Text("x₁ + x₂ = 4", font=SANS, font_size=18, color=GOLD).move_to(pt(2.55, 2.25)).rotate(-math.pi / 4)
        d_poly = Polygon(
            pt(0, 0), pt(3, 0), pt(3, 1), pt(0, 4),
            fill_color=MINT, fill_opacity=0.28, stroke_color=MINT, stroke_width=3.6,
        )
        d_lbl = Text("D = S₁∩S₂∩S₃", font=SANS, font_size=17, color=MINT).move_to(pt(1.25, 1.35))
        self.play(Create(line_s1), FadeIn(s1_lbl), ReplacementTransform(s3_poly, d_poly), FadeIn(d_lbl), run_time=3.2)
        self.wait(3.0)

        # Highlight 4 vertices A, B, C, E with clean non-overlapping positions
        v_specs = [
            ("A(0,0)", (0, 0), np.array([0.48, 0.25, 0.0]), WHITE),
            ("B(3,0)", (3, 0), np.array([0.55, 0.28, 0.0]), CYAN),
            ("C(3,1)", (3, 1), np.array([0.55, 0.22, 0.0]), LAVENDER),
            ("E(0,4)", (0, 4), np.array([0.55, 0.16, 0.0]), GOLD),
        ]
        v_dots = VGroup()
        for name, (vx, vy), off, col in v_specs:
            dot = Dot(pt(vx, vy), radius=0.09, color=col)
            lbl = Text(name, font=SANS, font_size=17, color=col).move_to(pt(vx, vy) + off)
            v_dots.add(dot, lbl)
            self.play(GrowFromCenter(dot), FadeIn(lbl), run_time=1.2)
            self.wait(0.8)

        self.wait(9.0)
        self.play(FadeOut(Group(cap1, card1)), run_time=0.9)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Level-Line Sweep f(x₁, x₂) = −2x₁ − 3x₂ & Unbounded Trap
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Quét tập mức f(x₁, x₂) = −2x₁ − 3x₂ = c trên D", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Giá trị tại 4 đỉnh của miền giao D:", GOLD, 23),
            ("• f(0,0) = 0   |   f(3,0) = −6   |   f(3,1) = −9", CYAN, 21),
            ("• Đỉnh E(0,4): f(0,4) = −2(0) − 3(4) = −12 (Tối ưu toàn cục!)", MINT, 21),
            ("• Nếu bỏ S₁ (x₁ + x₂ ≤ 4): miền không bị chặn ⇒ f → −∞!", CORAL, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.3)

        c_tr = ValueTracker(0.0)

        def make_level_line():
            c = c_tr.get_value()
            pts_in = []
            for x1 in (-0.25, 4.35):
                x2 = (-c - 2.0 * x1) / 3.0
                if -0.25 <= x2 <= 4.45:
                    pts_in.append((x1, x2))
            for x2 in (-0.25, 4.45):
                x1 = (-c - 3.0 * x2) / 2.0
                if -0.25 <= x1 <= 4.35:
                    pts_in.append((x1, x2))
            g = VGroup()
            if len(pts_in) >= 2:
                pts_in.sort()
                p0 = pt(pts_in[0][0], pts_in[0][1])
                p1 = pt(pts_in[-1][0], pts_in[-1][1])
                col = GOLD if abs(c + 12.0) < 0.35 else PINK
                g.add(Line(p0, p1, color=col, stroke_width=4.2))
                g.add(Line(p0, p1, color=col, stroke_width=10.0, stroke_opacity=0.18))
            status = f"Tập mức c = {c:.1f}" + ("  ★ CỰC TIỂU TẠI E(0,4)!" if abs(c + 12.0) < 0.35 else "")
            g.add(stage_text(status, GOLD if abs(c + 12.0) < 0.35 else PINK, size=20).move_to([0, 2.95, 0]))
            return g

        lvl_dyn = always_redraw(make_level_line)
        self.add(lvl_dyn)
        self.play(c_tr.animate.set_value(-6.0), run_time=4.5, rate_func=smooth)
        self.wait(2.2)
        self.play(c_tr.animate.set_value(-9.0), run_time=4.0, rate_func=smooth)
        self.wait(2.2)
        self.play(c_tr.animate.set_value(-12.0), run_time=4.5, rate_func=smooth)

        star_ring = Circle(radius=0.22, color=GOLD, stroke_width=3.6).move_to(pt(0, 4))
        self.play(Create(star_ring), run_time=1.0)
        self.wait(6.0)

        self.remove(lvl_dyn)
        unb_poly = Polygon(pt(0, 0), pt(3, 0), pt(3, 4.4), pt(0, 4.4),
                           fill_color=CORAL, fill_opacity=0.20, stroke_color=CORAL, stroke_width=2.5)
        unb_arr = Arrow(pt(1.5, 2.0), pt(1.5, 4.45), buff=0, color=CORAL, stroke_width=5.0)
        unb_txt = stage_text("Bỏ S₁ ⇒ Miền mở lên trên, f → −∞!", CORAL, size=20).move_to([0, 2.95, 0])
        self.play(
            FadeOut(line_s1), FadeOut(s1_lbl), FadeOut(star_ring), FadeOut(d_lbl),
            ReplacementTransform(d_poly, unb_poly),
            GrowArrow(unb_arr), FadeIn(unb_txt),
            run_time=2.5,
        )
        self.wait(14.5)

        self.play(FadeOut(Group(cap2, card2, ax_x, ax_y, lbl_x, lbl_y, ticks, line_s3, s3_lbl, v_dots, unb_poly, unb_arr, unb_txt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Set Operations, De Morgan & Intersection vs Union Convexity
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Giao vs Hợp: Bảo toàn tính lồi & Luật De Morgan", color=LAVENDER, size=24, y=4.05)
        card3 = badge_box([
            ("Phép toán tập hợp trong bài toán ràng buộc:", GOLD, 23),
            ("• Giao A ∩ B = {3}: thỏa ĐỒNG THỜI → giao các tập lồi LUÔN lồi!", MINT, 21),
            ("• Hợp A ∪ B = {1,2,3,4,5}: hợp hai tập lồi thường KHÔNG lồi!", CORAL, 21),
            ("• Luật De Morgan:  (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ   |   (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ", CYAN, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.3)

        cA = Circle(radius=1.15, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=3.0).move_to([-0.85, 1.45, 0])
        cB = Circle(radius=1.15, color=PINK, fill_color=PINK, fill_opacity=0.18, stroke_width=3.0).move_to([0.85, 1.45, 0])
        tA = Text("A: {1, 2}", font=SANS, font_size=19, color=CYAN).move_to([-1.25, 1.45, 0])
        tAB = Text("{3}", font=SANS, font_size=22, color=GOLD).move_to([0.0, 1.45, 0])
        tB = Text("B: {4, 5}", font=SANS, font_size=19, color=PINK).move_to([1.25, 1.45, 0])
        venn_lbl = stage_text("Giao A ∩ B (luôn lồi!)", MINT, size=20).move_to([0.0, 2.95, 0])

        self.play(Create(cA), Create(cB), FadeIn(tA), FadeIn(tAB), FadeIn(tB), FadeIn(venn_lbl), run_time=2.2)
        self.wait(4.0)

        d1 = Circle(radius=0.84, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=2.6).move_to([-1.32, -1.02, 0])
        d2 = Circle(radius=0.84, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=2.6).move_to([1.32, -1.02, 0])
        p_left = Dot([-1.32, -1.02, 0], radius=0.08, color=GOLD)
        p_right = Dot([1.32, -1.02, 0], radius=0.08, color=GOLD)
        chord = Line([-1.32, -1.02, 0], [1.32, -1.02, 0], color=CORAL, stroke_width=4.0)
        mid_bad = Dot([0.0, -1.02, 0], radius=0.10, color=CORAL)
        bad_txt = stage_text("Hợp C₁ ∪ C₂: đoạn nối rơi ra ngoài (Không lồi!)", CORAL, size=18, max_w=5.2).move_to([0.0, -2.22, 0])

        self.play(FadeIn(d1), FadeIn(d2), FadeIn(p_left), FadeIn(p_right), run_time=2.0)
        self.play(Create(chord), GrowFromCenter(mid_bad), FadeIn(bad_txt), run_time=2.2)

        probe = Dot([-1.32, -1.02, 0], radius=0.11, color=WHITE)
        self.add(probe)
        self.play(probe.animate.move_to([1.32, -1.02, 0]), run_time=5.0, rate_func=smooth)
        self.play(probe.animate.move_to([0.0, -1.02, 0]), run_time=3.5, rate_func=smooth)
        self.wait(16.8)

        self.play(FadeOut(Group(cap3, card3, cA, cB, tA, tAB, tB, venn_lbl, d1, d2, p_left, p_right, chord, mid_bad, bad_txt, probe)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~42s): Sublevel Set f⁻¹((-∞, α]) & Epigraph in ℝ × ℝ
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Ảnh ngược (Tập mức dưới) & Epigraph trong ℝ × ℝ", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Ánh xạ f(x) = x² trên ℝ  (Tích Descartes ℝ × ℝ):", GOLD, 22),
            ("• Epigraph:  epi(f) = {(x, t) ∈ ℝ×ℝ : t ≥ x²}  (miền trên đồ thị)", CYAN, 20),
            ("• Tập mức dưới:  f⁻¹((−∞, α]) = [−√α, √α]  (ảnh ngược trên trục x)", MINT, 20),
            ("• f lồi ⇔ epi(f) là tập lồi ⇒ mọi tập mức dưới đều lồi!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.3)

        def pt_epi(x, t):
            return np.array([x * 1.12, -1.85 + t * 0.96, 0.0])

        ex_ax = Arrow(pt_epi(-2.25, 0), pt_epi(2.25, 0), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        et_ax = Arrow(pt_epi(0, -0.3), pt_epi(0, 4.3), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        lbl_ex = Text("x", font=SANS, font_size=20, color=WHITE).next_to(ex_ax.get_end(), DOWN, buff=0.12)
        lbl_et = Text("t", font=SANS, font_size=20, color=WHITE).next_to(et_ax.get_end(), RIGHT, buff=0.12)

        xs_par = np.linspace(-2.0, 2.0, 80)
        par_pts = [pt_epi(x, x * x) for x in xs_par]
        par_curve = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly(par_pts)
        epi_poly = Polygon(
            *[pt_epi(x, x * x) for x in xs_par],
            pt_epi(2.0, 4.10), pt_epi(-2.0, 4.10),
            fill_color=CYAN, fill_opacity=0.15, stroke_width=0,
        )
        epi_lbl = Text("epi(f): t ≥ x²", font=SANS, font_size=19, color=CYAN).move_to(pt_epi(0.0, 3.25))

        self.play(Create(ex_ax), Create(et_ax), FadeIn(lbl_ex), FadeIn(lbl_et), FadeIn(epi_poly), Create(par_curve), FadeIn(epi_lbl), run_time=2.2)

        alpha_tr = ValueTracker(0.5)

        def make_sublevel():
            a = alpha_tr.get_value()
            r = math.sqrt(a)
            g = VGroup()
            g.add(DashedLine(pt_epi(-2.15, a), pt_epi(2.15, a), color=GOLD, stroke_width=2.4))
            g.add(Dot(pt_epi(-r, a), radius=0.08, color=GOLD))
            g.add(Dot(pt_epi(r, a), radius=0.08, color=GOLD))
            g.add(DashedLine(pt_epi(-r, a), pt_epi(-r, 0), color=MINT, stroke_width=2.0, stroke_opacity=0.75))
            g.add(DashedLine(pt_epi(r, a), pt_epi(r, 0), color=MINT, stroke_width=2.0, stroke_opacity=0.75))
            g.add(Line(pt_epi(-r, 0), pt_epi(r, 0), color=MINT, stroke_width=7.5))
            g.add(Dot(pt_epi(-r, 0), radius=0.09, color=MINT))
            g.add(Dot(pt_epi(r, 0), radius=0.09, color=MINT))
            txt = stage_text(f"α = {a:.2f}  ⇒  f⁻¹((−∞, α]) = [−{r:.2f}, +{r:.2f}]", GOLD, size=19, max_w=5.2).move_to([0, 2.95, 0])
            g.add(txt)
            return g

        sub_dyn = always_redraw(make_sublevel)
        self.add(sub_dyn)
        self.play(alpha_tr.animate.set_value(3.6), run_time=10.0, rate_func=smooth)
        self.wait(4.5)
        self.play(alpha_tr.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(4.0)
        self.play(alpha_tr.animate.set_value(2.5), run_time=5.5, rate_func=smooth)
        self.wait(6.5)

        self.remove(sub_dyn)
        self.play(FadeOut(Group(cap4, card4, ex_ax, et_ax, lbl_ex, lbl_et, epi_poly, par_curve, epi_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ngữ pháp tập hợp trong Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Miền khả thi D = ⋂ Sᵢ là giao của tất cả các tập ràng buộc.", CYAN, 22),
            ("2. Giao của họ tập lồi LUÔN lồi; hợp hai tập lồi thường KHÔNG lồi.", GOLD, 22),
            ("3. Quy hoạch tuyến tính đạt cực trị tại đỉnh (E(0,4), f = −12).", MINT, 22),
            ("4. Epigraph (ℝⁿ×ℝ) & tập mức dưới f⁻¹((−∞,α]) định nghĩa hàm lồi.", LAVENDER, 21),
            ("• Bài học 00-03-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
