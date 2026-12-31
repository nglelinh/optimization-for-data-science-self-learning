"""Manim 3D-neon reel (>= 3 min): Basic Probability Theory for Optimization.
Lesson: 00-04-01 Lý Thuyết Xác Suất Cơ Bản (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-04-01 ────────────────────────────────
# Worked Bayes example: Rare defect sensor alert
P_D = 0.02
P_NOT_D = 0.98
P_POS_GIVEN_D = 0.95
P_POS_GIVEN_NOT_D = 0.05
P_D_AND_POS = P_D * P_POS_GIVEN_D          # 0.019
P_NOT_D_AND_POS = P_NOT_D * P_POS_GIVEN_NOT_D  # 0.049
P_POS = P_D_AND_POS + P_NOT_D_AND_POS      # 0.068
P_D_GIVEN_POS = P_D_AND_POS / P_POS        # 19/68 ≈ 0.27941176
assert abs(P_D_AND_POS - 0.019) < 1e-12
assert abs(P_NOT_D_AND_POS - 0.049) < 1e-12
assert abs(P_POS - 0.068) < 1e-12
assert abs(P_D_GIVEN_POS - 19.0 / 68.0) < 1e-12

# Conditional probability & independence example from lesson:
# P(A) = 0.4, P(B) = 0.5, P(A ∩ B) = 0.2 => P(A|B) = 0.4 = P(A)
PA, PB, PAB = 0.4, 0.5, 0.2
assert abs(PAB / PB - PA) < 1e-12
assert abs(PA + PB - PAB - 0.7) < 1e-12

# Underflow vs Log-sum check: p = 0.3, n = 20
PROD_20 = 0.3 ** 20
LOGSUM_20 = 20.0 * math.log(0.3)
assert PROD_20 < 1e-10 and abs(LOGSUM_20 - (-24.079456)) < 1e-4


def stage_text(txt, color, size=20, max_w=5.3):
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


class OptProbBasics(Scene):
    def construct(self):
        stars = make_starfield(90, seed=401)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): Kolmogorov's 3 Axioms & Probability Simplex
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · XÁC SUẤT CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Lý thuyết Xác suất Cơ bản", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Kolmogorov, Bayes & Log-Tích", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Tiên đề Kolmogorov & Đơn hình xác suất (Simplex)", color=SKY, size=25, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Ba tiên đề Kolmogorov (1933) định nghĩa đơn hình Δ:", GOLD, 23),
            ("• Tiên đề 1:  P(A) ≥ 0   (không âm)", CYAN, 21),
            ("• Tiên đề 2:  P(Ω) = 1   (tổng xác suất bằng đúng 1)", MINT, 21),
            ("• Tiên đề 3:  Xung khắc ⇒ P(A₁ ∪ A₂) = P(A₁) + P(A₂)", LAVENDER, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1), run_time=1.2)

        # Equilateral triangle simplex in upper stage + 3 live bars in lower stage
        v1 = np.array([-1.55, 0.20, 0.0])
        v2 = np.array([1.55, 0.20, 0.0])
        v3 = np.array([0.0, 2.48, 0.0])
        tri = Polygon(v1, v2, v3, fill_color=CYAN, fill_opacity=0.14, stroke_color=CYAN, stroke_width=3.2)
        lv1 = Text("e₁(1,0,0)", font=SANS, font_size=17, color=CYAN).next_to(v1, DL, buff=0.08)
        lv2 = Text("e₂(0,1,0)", font=SANS, font_size=17, color=GOLD).next_to(v2, DR, buff=0.08)
        lv3 = Text("e₃(0,0,1)", font=SANS, font_size=17, color=PINK).next_to(v3, UP, buff=0.10)
        self.play(Create(tri), FadeIn(lv1), FadeIn(lv2), FadeIn(lv3), run_time=2.0)

        t_tr = ValueTracker(0.0)

        def make_simplex_pt():
            tv = t_tr.get_value()
            # Smooth path inside simplex keeping p1, p2, p3 > 0 and sum = 1
            p1 = 0.33 + 0.26 * math.cos(tv)
            p2 = 0.33 + 0.24 * math.sin(tv * 1.2)
            p3 = max(0.05, 1.0 - p1 - p2)
            s = p1 + p2 + p3
            p1, p2, p3 = p1 / s, p2 / s, p3 / s
            pos = p1 * v1 + p2 * v2 + p3 * v3
            g = VGroup()
            g.add(Dot(pos, radius=0.11, color=WHITE))
            g.add(Circle(radius=0.20, color=MINT, stroke_width=2.6).move_to(pos))
            # 3 horizontal gauge bars below triangle
            bar_specs = [("p₁", p1, CYAN, -0.75), ("p₂", p2, GOLD, -1.28), ("p₃", p3, PINK, -1.81)]
            for name, val, col, yb in bar_specs:
                g.add(Text(f"{name}={val:.2f}", font=SANS, font_size=18, color=col).move_to([-1.85, yb, 0]))
                bg = RoundedRectangle(width=3.1, height=0.26, corner_radius=0.08, fill_color="#0e262e", fill_opacity=0.9, stroke_width=0).move_to([0.45, yb, 0])
                fw = max(0.08, 3.1 * val)
                fg = RoundedRectangle(width=fw, height=0.26, corner_radius=0.08, fill_color=col, fill_opacity=0.85, stroke_width=0)
                fg.move_to(bg.get_center()).align_to(bg, LEFT)
                g.add(bg, fg)
            g.add(stage_text(f"p₁ + p₂ + p₃ = {p1+p2+p3:.2f}  (luôn thuộc Δ!)", MINT, size=19).move_to([0, 2.95, 0]))
            return g

        simp_dyn = always_redraw(make_simplex_pt)
        self.add(simp_dyn)
        self.play(t_tr.animate.set_value(2.0 * math.pi), run_time=15.0, rate_func=linear)
        self.wait(14.5)

        self.remove(simp_dyn)
        self.play(FadeOut(Group(cap1, card1, tri, lv1, lv2, lv3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Conditional Probability & Independence (Venn Sweep)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Xác suất có điều kiện P(A|B) & Tính độc lập", color=LAVENDER, size=24, y=4.05)
        card2 = badge_box([
            ("Công thức:  P(A|B) = P(A ∩ B) / P(B)  (thu hẹp mẫu về B)", GOLD, 22),
            ("• P(A) = 0.40,  P(B) = 0.50  (ví dụ bài học)", CYAN, 21),
            ("• Khi P(A ∩ B) = 0.20 = P(A)·P(B) ⇒ P(A|B) = 0.40 = P(A)!", MINT, 21),
            ("• Biết B xảy ra KHÔNG đổi khả năng của A ⇒ A, B độc lập!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.3)

        ov_tr = ValueTracker(0.05)

        def make_venn():
            ov = ov_tr.get_value()  # P(A ∩ B) in [0.05, 0.35]
            p_ab = ov
            p_a_given_b = p_ab / 0.5
            indep = abs(p_ab - 0.20) < 0.015
            # Circle separation decreases as overlap increases
            sep = 1.65 - 2.6 * ov
            c1 = Circle(radius=1.18, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.2).move_to([-sep, 0.45, 0])
            c2 = Circle(radius=1.32, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3.2).move_to([sep, 0.45, 0])
            g = VGroup(c1, c2)
            g.add(Text("A (0.40)", font=SANS, font_size=19, color=CYAN).move_to([-sep - 0.45, 1.85, 0]))
            g.add(Text("B (0.50)", font=SANS, font_size=19, color=PINK).move_to([sep + 0.45, 1.85, 0]))
            col = MINT if indep else GOLD
            g.add(Text(f"P(A∩B) = {p_ab:.2f}", font=SANS, font_size=20, color=col).move_to([0, -1.25, 0]))
            st = f"P(A|B) = {p_a_given_b:.2f}" + ("  = P(A) ★ ĐỘC LẬP!" if indep else "  ≠ P(A) = 0.40")
            g.add(stage_text(st, col, size=20).move_to([0, 2.95, 0]))
            g.add(stage_text(f"P(A∪B) = 0.40 + 0.50 − {p_ab:.2f} = {0.90 - p_ab:.2f}", SKY, size=19).move_to([0, -1.80, 0]))
            return g

        venn_dyn = always_redraw(make_venn)
        self.add(venn_dyn)
        self.play(ov_tr.animate.set_value(0.20), run_time=8.0, rate_func=smooth)
        self.wait(6.0)
        self.play(ov_tr.animate.set_value(0.35), run_time=6.5, rate_func=smooth)
        self.wait(3.0)
        self.play(ov_tr.animate.set_value(0.20), run_time=6.5, rate_func=smooth)
        self.wait(9.5)

        self.remove(venn_dyn)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Worked Bayes Example — Rare Defect Sensor (1000 units)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Định lý Bayes: Cảm biến báo lỗi hiếm (P(D) = 2%)", color=CORAL, size=23, y=4.05)
        card3 = badge_box([
            ("Ví dụ bài học:  P(D)=2%, P(+|D)=95%, P(+|¬D)=5%", GOLD, 22),
            ("• Lỗi thật & báo đúng:  0.02 × 0.95 = 0.019  (19 / 1000 sp)", MINT, 21),
            ("• Không lỗi & báo giả:  0.98 × 0.05 = 0.049  (49 / 1000 sp)", CORAL, 21),
            ("• P(D|+) = 19 / (19 + 49) = 19/68 ≈ 27.94% (>72% báo giả!)", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Visual 10x10 grid where each dot = 10 products (100 dots = 1000 products)
        # 2 dots defective (top-left), 98 dots good; 2 true-positive dots (~19/1000), 5 false-positive dots (~49/1000)
        grid_dots = VGroup()
        cols_x = np.linspace(-2.05, 2.05, 10)
        rows_y = np.linspace(2.20, -1.15, 10)
        dot_list = []
        for r in range(10):
            for c in range(10):
                idx = r * 10 + c
                d = Dot([cols_x[c], rows_y[r], 0], radius=0.11, color=TEAL).set_opacity(0.45)
                grid_dots.add(d)
                dot_list.append(d)

        hdr3 = stage_text("1000 sản phẩm (mỗi chấm = 10 sp): 20 lỗi, 980 đạt", SKY, size=19).move_to([0, 2.95, 0])
        self.play(FadeIn(grid_dots), FadeIn(hdr3), run_time=2.2)
        self.wait(2.5)

        # Highlight 2 defective dots (20 products = 2%)
        self.play(
            dot_list[0].animate.set_color(GOLD).set_opacity(1.0).scale(1.2),
            dot_list[1].animate.set_color(GOLD).set_opacity(1.0).scale(1.2),
            run_time=2.0,
        )
        self.wait(2.5)

        # Sensor fires red alert (+): ~19 true positives (2 gold->mint rings) & ~49 false positives (5 coral dots)
        tp_rings = VGroup(*[Circle(radius=0.17, color=MINT, stroke_width=3.2).move_to(dot_list[i]) for i in (0, 1)])
        fp_indices = [10, 11, 12, 13, 14]
        fp_rings = VGroup(*[Circle(radius=0.17, color=CORAL, stroke_width=3.2).move_to(dot_list[i]) for i in fp_indices])
        hdr3b = stage_text("Đèn đỏ (+): 19 lỗi thật (xanh) vs 49 báo giả (đỏ)!", CORAL, size=19).move_to([0, 2.95, 0])

        self.play(
            *[dot_list[i].animate.set_color(CORAL).set_opacity(1.0).scale(1.15) for i in fp_indices],
            Create(tp_rings), Create(fp_rings),
            ReplacementTransform(hdr3, hdr3b),
            run_time=2.8,
        )
        self.wait(3.5)

        # Posterior bar breakdown at bottom of stage: 19/68 = 27.94% vs 49/68 = 72.06%
        bar_bg = RoundedRectangle(width=4.8, height=0.44, corner_radius=0.10, fill_color=CORAL, fill_opacity=0.80, stroke_width=0).move_to([0, -1.85, 0])
        tp_w = 4.8 * P_D_GIVEN_POS
        bar_tp = RoundedRectangle(width=tp_w, height=0.44, corner_radius=0.10, fill_color=MINT, fill_opacity=0.95, stroke_width=0)
        bar_tp.move_to(bar_bg.get_center()).align_to(bar_bg, LEFT)
        lbl_bar = stage_text("P(D|+) = 27.94% lỗi thật   |   72.06% báo giả!", GOLD, size=19).move_to([0, -2.35, 0])

        self.play(FadeIn(bar_bg), GrowFromEdge(bar_tp, LEFT), FadeIn(lbl_bar), run_time=2.5)
        self.wait(25.5)

        self.play(FadeOut(Group(cap3, card3, grid_dots, tp_rings, fp_rings, hdr3b, bar_bg, bar_tp, lbl_bar)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Independence & Log-Product Trick (Underflow vs Smooth Sum)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Độc lập ⇒ Biến tích thành tổng bằng Logarit", color=MINT, size=24, y=4.05)
        card4 = badge_box([
            ("Khi dữ liệu x₁, …, xₙ độc lập:  P(x₁,…,xₙ) = ∏ P(xᵢ)", GOLD, 22),
            ("• Nhân 20 xác suất p = 0.3:  0.3²⁰ ≈ 3.5×10⁻¹¹ (tràn số dưới!)", CORAL, 20),
            ("• Lấy log:  ∑ ln P(xᵢ) = 20·ln(0.3) ≈ −24.08 (tuyến tính, ổn định!)", MINT, 20),
            ("• Nền tảng của MLE & tối ưu rủi ro kỳ vọng min E[L(Y, f(X;θ))].", CYAN, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.3)

        # Top sub-plot: product 0.3^n collapsing to 0; Bottom sub-plot: n*ln(0.3) linear & clean
        def pt_top(n_val, y_val):
            return np.array([-2.1 + (n_val / 20.0) * 4.2, 0.75 + y_val * 1.55, 0.0])

        def pt_bot(n_val, y_val):
            # y_val in [-25, 0] -> mapped to [-2.05, -0.35]
            return np.array([-2.1 + (n_val / 20.0) * 4.2, -0.35 + (y_val / 25.0) * 1.70, 0.0])

        ax1 = Line(pt_top(0, 0), pt_top(20, 0), color=WHITE, stroke_opacity=0.45, stroke_width=1.8)
        ax2 = Line(pt_bot(0, 0), pt_bot(20, 0), color=WHITE, stroke_opacity=0.45, stroke_width=1.8)
        lbl1 = Text("Tích ∏ pᵢ = 0.3ⁿ (sụp về 0!)", font=SANS, font_size=18, color=CORAL).move_to([0, 2.55, 0])
        lbl2 = Text("Tổng log ∑ ln pᵢ = n·ln(0.3) (ổn định!)", font=SANS, font_size=18, color=MINT).move_to([0, -0.05, 0])
        self.play(Create(ax1), Create(ax2), FadeIn(lbl1), FadeIn(lbl2), run_time=1.8)

        n_tr = ValueTracker(1.0)

        def make_log_race():
            nv = n_tr.get_value()
            ns = np.linspace(0.0, nv, max(2, int(nv * 4)))
            p_pts = [pt_top(x, 0.3 ** x) for x in ns]
            l_pts = [pt_bot(x, x * math.log(0.3)) for x in ns]
            g = VGroup()
            g.add(VMobject(color=CORAL, stroke_width=3.8).set_points_smoothly(p_pts))
            g.add(Dot(p_pts[-1], radius=0.09, color=CORAL))
            g.add(VMobject(color=MINT, stroke_width=3.8).set_points_smoothly(l_pts))
            g.add(Dot(l_pts[-1], radius=0.09, color=MINT))
            val_p = 0.3 ** nv
            val_l = nv * math.log(0.3)
            st = f"n = {int(round(nv))}  ·  ∏ = {val_p:.2e}  |  ∑ln = {val_l:.2f}"
            g.add(stage_text(st, GOLD, size=19).move_to([0, 2.95, 0]))
            return g

        race_dyn = always_redraw(make_log_race)
        self.add(race_dyn)
        self.play(n_tr.animate.set_value(20.0), run_time=14.0, rate_func=linear)
        self.wait(19.5)

        self.remove(race_dyn)
        self.play(FadeOut(Group(cap4, card4, ax1, ax2, lbl1, lbl2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Xác suất nền tảng cho Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Ba tiên đề Kolmogorov đặt phân phối xác suất lên đơn hình Δ.", CYAN, 22),
            ("2. Định lý Bayes cập nhật niềm tin: P(D|+) = 19/68 ≈ 27.94%.", CORAL, 22),
            ("3. Độc lập + logarit biến tích ∏P(xᵢ) thành tổng ∑ln P(xᵢ).", MINT, 22),
            ("4. Rủi ro kỳ vọng E[L] & ma trận Σ ⪰ 0 là đầu vào trực tiếp của tối ưu.", GOLD, 21),
            ("• Bài học 00-04-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
