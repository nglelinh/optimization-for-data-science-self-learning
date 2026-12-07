"""Manim 3D-neon reel (>= 3 min): Probability & Statistics Overview — L2 Mean vs L1 Median, Outlier & Jensen.
Lesson: 00-04 Probability and Statistics (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-04 Probability & Statistics ──────────
DATA_Y = np.array([2.0, 4.0, 5.0, 9.0])


def L2_loss(th, y=DATA_Y):
    return float(np.mean((y - th) ** 2))


def L1_loss(th, y=DATA_Y):
    return float(np.mean(np.abs(y - th)))


TH2_STAR = float(np.mean(DATA_Y))
assert abs(TH2_STAR - 5.0) < 1e-12
assert abs(L1_loss(4.0) - 2.0) < 1e-12
assert abs(L1_loss(4.5) - 2.0) < 1e-12
assert abs(L1_loss(5.0) - 2.0) < 1e-12
assert abs(L1_loss(6.0) - 2.5) < 1e-12
# Even if 9 -> 900, median plateau [4, 5] is invariant!
DATA_OUT = np.array([2.0, 4.0, 5.0, 900.0])
assert abs(L1_loss(4.0, DATA_OUT) - L1_loss(5.0, DATA_OUT)) < 1e-12
assert L1_loss(4.5, DATA_OUT) < L1_loss(6.0, DATA_OUT)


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


class OptProbOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=104)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): Gauss vs Laplace Priors -> L2 Ridge vs L1 Lasso
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · 00-04 XÁC SUẤT & THỐNG KÊ", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Xác Suất & Thống Kê", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("MLE, MAP, ℓ₂/ℓ₁ & Jensen", size=44, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Phân phối tiên nghiệm sinh trực tiếp hàm điều chuẩn tối ưu", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Cầu nối vàng giữa Mô hình Xác suất và Hàm Mất mát:", GOLD, 23),
            ("• MLE = cực tiểu hóa âm log-hợp lý (−log L).", CYAN, 21),
            ("• Tiên nghiệm Gauss (trơn) ⇒ −log p ∝ θ² (MSE / Ridge ℓ₂).", MINT, 21),
            ("• Tiên nghiệm Laplace (đỉnh nhọn) ⇒ −log p ∝ |θ| (MAE / Lasso ℓ₁).", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=1.8)

        def pt1(x, y):
            return np.array([x * 0.78, -1.75 + y * 6.5, 0.0])

        ax1 = Line(pt1(-3.2, 0), pt1(3.2, 0), color=WHITE, stroke_opacity=0.28, stroke_width=1.6)
        self.play(Create(ax1), run_time=1.2)

        morph_tr = ValueTracker(0.0)  # 0 = Gauss, 1 = Laplace

        def make_density():
            u = morph_tr.get_value()
            xs = np.linspace(-3.0, 3.0, 140)
            # Generalized Gaussian beta = 2 - u (2 -> Gauss, 1 -> Laplace)
            g_y = (1.0 / math.sqrt(2 * math.pi)) * np.exp(-0.5 * xs ** 2)
            l_y = 0.5 * np.exp(-np.abs(xs))
            ys = (1 - u) * g_y + u * l_y
            pts = [pt1(x, y) for x, y in zip(xs, ys)]
            col = interpolate_color(ManimColor(CYAN), ManimColor(PINK), u)
            curve = VMobject(color=col, stroke_width=4.0).set_points_smoothly(pts)
            poly = Polygon(pt1(-3.0, 0), *pts, pt1(3.0, 0), fill_color=col, fill_opacity=0.18, stroke_width=0)
            name = "Phân phối Gauss  →  −log p ∝ θ² (ℓ₂)" if u < 0.5 else "Phân phối Laplace  →  −log p ∝ |θ| (ℓ₁)"
            lbl = Text(name, font=SANS, font_size=21, color=col).move_to([0, 3.00, 0])
            return VGroup(poly, curve, lbl)

        dens_dyn = always_redraw(make_density)
        self.add(dens_dyn)
        self.wait(3.5)
        self.play(morph_tr.animate.set_value(1.0), run_time=10.5, rate_func=smooth)
        self.wait(5.5)
        self.play(morph_tr.animate.set_value(0.0), run_time=6.5, rate_func=smooth)
        self.play(morph_tr.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(1.5)

        self.remove(dens_dyn)
        self.play(FadeOut(Group(cap1, card1, ax1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Example — y = (2, 4, 5, 9), L2 Mean vs L1 Median
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Dữ liệu y = (2, 4, 5, 9): L₂ ra Trung bình, L₁ ra Trung vị", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("Chọn đại diện θ cho 4 phép đo y = (2, 4, 5, 9):", GOLD, 23),
            ("• Sai số bình phương L₂(θ): đáy duy nhất θ₂* = 5 (Trung bình).", CYAN, 21),
            ("• Sai số tuyệt đối L₁(θ): đáy phẳng θ₁* ∈ [4, 5] (Trung vị), L₁ = 2.", PINK, 21),
            ("• Tại θ = 6: L₁(6) = 2.5 > 2 ⇒ đoạn [4, 5] tối ưu tuyệt đối!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(th, loss):
            # th in [1, 10] -> [-2.4, 2.4]; loss in [0, 14] -> [-2.0, 2.3]
            px = -2.4 + (th - 1.0) / 9.0 * 4.8
            py = -2.0 + (min(loss, 14.0) / 14.0) * 4.3
            return np.array([px, py, 0.0])

        ax2 = Line(pt2(1, 0), pt2(10, 0), color=WHITE, stroke_opacity=0.28, stroke_width=1.6)
        ticks2 = VGroup()
        for v in (2, 4, 5, 7, 9):
            p0 = pt2(v, 0)
            ticks2.add(Line(p0 + DOWN * 0.06, p0 + UP * 0.06, color=WHITE, stroke_opacity=0.45))
            ticks2.add(Text(str(v), font=SANS, font_size=16, color=WHITE).next_to(p0, DOWN, buff=0.08))
        # Data dots on x-axis
        data_dots = VGroup(*[Dot(pt2(v, 0), radius=0.09, color=GOLD) for v in DATA_Y])

        ths = np.linspace(1.2, 9.6, 120)
        c_l2 = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([pt2(t, L2_loss(t)) for t in ths])
        c_l1 = VMobject(color=PINK, stroke_width=3.8).set_points_as_corners([pt2(t, L1_loss(t)) for t in ths])
        plat = Line(pt2(4.0, 2.0), pt2(5.0, 2.0), color=MINT, stroke_width=7.0)
        l2_tag = Text("L₂ (MSE)", font=SANS, font_size=19, color=CYAN).move_to(pt2(8.5, 11.8))
        l1_tag = Text("L₁ (MAE)", font=SANS, font_size=19, color=PINK).move_to(pt2(8.7, 5.2))

        self.play(Create(ax2), FadeIn(ticks2), FadeIn(data_dots), Create(c_l2), Create(c_l1), Create(plat), FadeIn(l2_tag), FadeIn(l1_tag), run_time=2.8)

        th_tr = ValueTracker(2.0)

        def make_loss_probe():
            tv = th_tr.get_value()
            v2, v1 = L2_loss(tv), L1_loss(tv)
            d2 = Dot(pt2(tv, v2), radius=0.11, color=CYAN)
            d1 = Dot(pt2(tv, v1), radius=0.11, color=PINK)
            vl = DashedLine(pt2(tv, 0), pt2(tv, max(v2, v1)), color=WHITE, stroke_opacity=0.35, stroke_width=1.6)
            st = Text(f"θ = {tv:.2f}  ·  L₂ = {v2:.2f}  ·  L₁ = {v1:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 3.00, 0])
            return VGroup(vl, d2, d1, st)

        lp_dyn = always_redraw(make_loss_probe)
        self.add(lp_dyn)
        self.play(th_tr.animate.set_value(4.5), run_time=10.0, rate_func=smooth)
        self.wait(4.5)
        self.play(th_tr.animate.set_value(5.0), run_time=4.5, rate_func=smooth)
        self.wait(4.5)
        self.play(th_tr.animate.set_value(7.5), run_time=7.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(4.5), run_time=6.5, rate_func=smooth)
        self.wait(4.0)

        self.remove(lp_dyn)
        self.play(FadeOut(Group(cap2, card2, ax2, ticks2, data_dots, c_l2, c_l1, plat, l2_tag, l1_tag)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Outlier Stress Test (y₄: 9 -> 30 -> 900!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Thử nghiệm ngoại lai: kéo y₄ từ 9 → 900!", color=CORAL, size=24, y=4.05)
        card3 = badge_box([
            ("Điều gì xảy ra khi 1 phép đo nhiễu y₄ tăng vọt từ 9 lên 900?", GOLD, 22),
            ("• Trung bình θ₂* (ℓ₂) bị kéo tuột sang phải theo điểm ngoại lai!", CORAL, 21),
            ("• Trung vị θ₁* ∈ [4, 5] (ℓ₁) BẤT BIẾN 100% — không nhúc nhích!", MINT, 21),
            ("• Do đó mất mát ℓ₁ (MAE) kháng nhiễu ngoại lai cực kỳ bền vững.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        out_tr = ValueTracker(9.0)  # 9 -> 37 (display scale)

        def pt3(v):
            # v in [0, 40] -> [-2.4, 2.4]
            return np.array([-2.4 + (v / 40.0) * 4.8, 0.25, 0.0])

        num_line = Line(pt3(0), pt3(40), color=WHITE, stroke_opacity=0.35, stroke_width=2.5)
        self.play(Create(num_line), run_time=1.0)

        def make_outlier_sim():
            y4 = out_tr.get_value()
            mean_v = (2.0 + 4.0 + 5.0 + y4) / 4.0
            g = VGroup()
            for v in (2.0, 4.0, 5.0):
                g.add(Dot(pt3(v), radius=0.11, color=SKY))
            # Outlier dot
            p_out = pt3(y4)
            g.add(Dot(p_out, radius=0.15, color=CORAL))
            g.add(Text(f"y₄ = {y4:.1f}", font=SANS, font_size=18, color=CORAL).next_to(p_out, UP, buff=0.16))
            # L1 Median locked bar [4, 5]
            med_bar = Line(pt3(4.0), pt3(5.0), color=MINT, stroke_width=10.0)
            med_ptr = Arrow(pt3(4.5) + DOWN * 1.15, pt3(4.5) + DOWN * 0.12, buff=0, color=MINT, stroke_width=4.5)
            med_lbl = Text("Trung vị [4, 5] (BẤT BIẾN)", font=SANS, font_size=19, color=MINT).next_to(med_ptr, DOWN, buff=0.10)
            # L2 Mean dragged right!
            p_mean = pt3(mean_v)
            mean_ptr = Arrow(p_mean + UP * 1.25, p_mean + UP * 0.14, buff=0, color=GOLD, stroke_width=4.5)
            mean_lbl = Text(f"Trung bình = {mean_v:.2f}", font=SANS, font_size=19, color=GOLD).next_to(mean_ptr, UP, buff=0.10)
            st = Text(f"y₄ = {y4:.1f}  ⇒  θ₂* (Mean) = {mean_v:.2f}  vs  θ₁* ∈ [4, 5]", font=SANS, font_size=20, color=GOLD).move_to([0, 3.00, 0])
            if st.width > 5.5:
                st.scale_to_fit_width(5.5)
            g.add(med_bar, med_ptr, med_lbl, mean_ptr, mean_lbl, st)
            return g

        out_dyn = always_redraw(make_outlier_sim)
        self.add(out_dyn)
        self.wait(3.0)
        self.play(out_tr.animate.set_value(37.0), run_time=14.0, rate_func=smooth)
        self.wait(7.5)
        self.play(out_tr.animate.set_value(9.0), run_time=6.5, rate_func=smooth)
        self.play(out_tr.animate.set_value(37.0), run_time=5.5, rate_func=smooth)
        self.wait(2.5)

        self.remove(out_dyn)
        self.play(FadeOut(Group(cap3, card3, num_line)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~39s): Jensen's Inequality f(E[X]) ≤ E[f(X)]
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Bất đẳng thức Jensen: f(E[X]) ≤ E[f(X)]", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Cầu nối vàng giữa Xác suất và Tính lồi:", GOLD, 23),
            ("• Với mọi hàm lồi f: dây cung luôn nằm trên đồ thị f.", CYAN, 21),
            ("• Do đó E[f(X)] ≥ f(E[X]) với mọi trọng số xác suất p ∈ [0, 1].", MINT, 21),
            ("• Ứng dụng trực tiếp: phân kỳ KL ≥ 0, thuật toán EM & ELBO!", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        def pt4(x, y):
            return np.array([x * 0.95, -1.85 + y * 0.72, 0.0])

        xs4 = np.linspace(-2.3, 2.3, 90)
        f4 = lambda x: 0.75 * x ** 2 + 0.4
        c4_curve = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly([pt4(x, f4(x)) for x in xs4])
        xa, xb = -1.9, 2.0
        pa, pb = pt4(xa, f4(xa)), pt4(xb, f4(xb))
        chord = Line(pa, pb, color=GOLD, stroke_width=3.2)
        da, db = Dot(pa, radius=0.10, color=GOLD), Dot(pb, radius=0.10, color=GOLD)
        self.play(Create(c4_curve), Create(chord), FadeIn(da), FadeIn(db), run_time=2.2)

        w_tr = ValueTracker(0.15)

        def make_jensen():
            w = w_tr.get_value()
            ex = (1 - w) * xa + w * xb
            efx = (1 - w) * f4(xa) + w * f4(xb)
            fex = f4(ex)
            p_top = pt4(ex, efx)
            p_bot = pt4(ex, fex)
            gap = Line(p_bot, p_top, color=PINK, stroke_width=5.0)
            d_top = Dot(p_top, radius=0.11, color=GOLD)
            d_bot = Dot(p_bot, radius=0.11, color=MINT)
            st = Text(f"f(E[X]) = {fex:.2f}  ≤  E[f(X)] = {efx:.2f}  (chênh {efx - fex:.2f})", font=SANS, font_size=20, color=MINT).move_to([0, 3.00, 0])
            if st.width > 5.5:
                st.scale_to_fit_width(5.5)
            return VGroup(gap, d_top, d_bot, st)

        jen_dyn = always_redraw(make_jensen)
        self.add(jen_dyn)
        self.play(w_tr.animate.set_value(0.85), run_time=13.0, rate_func=smooth)
        self.play(w_tr.animate.set_value(0.50), run_time=8.5, rate_func=smooth)
        self.wait(6.0)
        self.play(w_tr.animate.set_value(0.20), run_time=5.5, rate_func=smooth)
        self.wait(1.5)

        self.remove(jen_dyn)
        self.play(FadeOut(Group(cap4, card4, c4_curve, chord, da, db)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 00-04 Xác suất & Thống kê", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. ERM & MLE biến học máy thành cực tiểu hóa trung bình mất mát.", CYAN, 22),
            ("2. L₂ (Gauss) cho Trung bình; L₁ (Laplace) cho Trung vị kháng nhiễu.", GOLD, 22),
            ("3. MAP = MLE + Prior: tiên nghiệm chính là số hạng điều chuẩn!", MINT, 22),
            ("4. Bất đẳng thức Jensen f(E[X]) ≤ E[f(X)] nối xác suất với tính lồi.", PINK, 21),
            ("• Bài học 00-04 Xác suất & Thống kê · Tối ưu hóa cho KHDL.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
