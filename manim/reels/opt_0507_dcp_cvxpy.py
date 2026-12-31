"""Manim 3D-neon reel (>= 3 min): Disciplined Convex Programming (DCP) & CVXPY.
Lesson: 05-07 Mo Hinh Hoa Voi DCP Va CVXPY (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 05-07 ───────────────────────────────────
# 1) f(x) = sqrt(x^2 + 4): f'(x) = x / sqrt(x^2+4), f''(x) = 4 / (x^2+4)^(3/2) > 0
#    Optimal: x* = 0, f(0) = 2.
#    cp.sqrt(cp.square(x) + 4) -> DCPError (concave(convex))
#    cp.norm2(cp.hstack([x, 2])) -> DCP valid (convex(affine)) -> 1 SOCP cone.
assert abs(math.sqrt(0.0**2 + 4.0) - 2.0) < 1e-12
assert abs(4.0 / ((0.0**2 + 4.0) ** 1.5) - 0.5) < 1e-12

# 2) Lasso x_true[:5] = [1.2, -0.8, 0.4, 0.0, -1.1]
X_TRUE = [1.2, -0.8, 0.4, 0.0, -1.1]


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


def fit_readout(txt, color, y=-2.22, max_w=5.35, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


def clear_vgroup(grp):
    for m in list(grp.submobjects):
        for sub in m.family_members_with_points():
            sub.points = np.zeros((0, 3))
        grp.remove(m)


def make_node(label, sublabel, pos, border_col, fill_col="#0c1d28", w=2.25, h=0.78):
    box = RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fill_col, fill_opacity=0.95,
        stroke_color=border_col, stroke_width=2.2,
    ).move_to(pos)
    t1 = Text(label, font=SANS, font_size=19, color=WHITE)
    t2 = Text(sublabel, font=SANS, font_size=14, color=border_col)
    if t1.width > w - 0.25:
        t1.scale_to_fit_width(w - 0.25)
    if t2.width > w - 0.25:
        t2.scale_to_fit_width(w - 0.25)
    txt = VGroup(t1, t2).arrange(DOWN, buff=0.05).move_to(pos)
    return VGroup(box, txt)


class OptDcpCvxpy(Scene):
    def construct(self):
        stars = make_starfield(90, seed=507)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · DCP & CVXPY", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Lập Trình Lồi Có Kỷ Luật (DCP)", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Cây Biểu Thức · Quy Tắc Hợp · Lasso & SVM", size=29, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Expression Tree & DCPError vs Valid Rewrite
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Cây biểu thức DCP:  √(x² + 4)  vs.  ‖[x, 2]‖₂", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Quy tắc hợp DCP h(g(x)) lồi khi:", GOLD, 20),
            ("• h lồi không giảm & g lồi, HOẶC h lồi không tăng & g lõm, HOẶC g afin.", CYAN, 19),
            ("• cp.sqrt(x² + 4) → lõm(lồi) → DCPError ❌ dù f''(x) > 0!", CORAL, 19),
            ("• Viết lại: cp.norm2([x, 2]) → lồi(afin) → HỢP LỆ ✓ (1 nón SOCP).", MINT, 19),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        # Tree 1 (Bad): x -> square(x)+4 -> sqrt(...)
        bad_n0 = make_node("x", "afin (biến)", [0.0, -1.15, 0], TEAL, w=2.3, h=0.72)
        bad_n1 = make_node("x² + 4", "lồi (convex)", [0.0, 0.20, 0], GOLD, w=2.5, h=0.76)
        bad_n2 = make_node("sqrt(x² + 4)", "lõm tăng (concave)", [0.0, 1.60, 0], CORAL, w=2.85, h=0.80)
        e01 = Line([0.0, -0.79, 0], [0.0, -0.18, 0], color=TEAL, stroke_width=2.8)
        e12 = Line([0.0, 0.58, 0], [0.0, 1.20, 0], color=CORAL, stroke_width=2.8)
        bad_badge = fit_readout("lõm(lồi) → DCPError ❌  (CVXPY từ chối)", CORAL, y=2.50, sz=20)
        bad_tree = VGroup(bad_n0, bad_n1, bad_n2, e01, e12, bad_badge)

        self.play(FadeIn(bad_n0), run_time=1.8)
        self.play(Create(e01), FadeIn(bad_n1), run_time=2.5)
        self.play(Create(e12), FadeIn(bad_n2), run_time=2.5)
        self.play(FadeIn(bad_badge), Indicate(bad_n2, color=CORAL, scale_factor=1.08), run_time=3.0)
        self.wait(3.0)

        # Pulse warning ring then morph to Valid Tree
        pulse_tr = ValueTracker(0.0)
        ring_grp = VGroup()

        def redraw_pulse():
            clear_vgroup(ring_grp)
            p = pulse_tr.get_value()
            r = 0.6 + 1.4 * p
            op = max(0.0, 0.85 * (1.0 - p))
            ring_grp.add(Circle(radius=r, color=CORAL, stroke_width=3.0, stroke_opacity=op).move_to([0.0, 1.60, 0]))

        ring_grp.add_updater(lambda m: redraw_pulse())
        self.add(ring_grp)
        self.play(pulse_tr.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        ring_grp.clear_updaters()
        clear_vgroup(ring_grp)
        self.remove(ring_grp)

        # Tree 2 (Good): [x, 2] -> norm2([x, 2])
        good_n0 = make_node("hstack([x, 2])", "afin (affine)", [0.0, -1.05, 0], TEAL, w=2.7, h=0.76)
        good_n1 = make_node("norm2([x, 2])", "lồi (convex)", [0.0, 0.45, 0], CYAN, w=2.7, h=0.80)
        good_n2 = make_node("1 nón SOCP Q³", "‖[x, 2]‖₂ ≤ t", [0.0, 1.80, 0], MINT, w=2.7, h=0.76)
        g01 = Line([0.0, -0.67, 0], [0.0, 0.05, 0], color=TEAL, stroke_width=2.8)
        g12 = Line([0.0, 0.85, 0], [0.0, 1.42, 0], color=MINT, stroke_width=2.8)
        good_badge = fit_readout("lồi(afin) → HỢP LỆ DCP ✓  (f* = 2 tại x* = 0)", MINT, y=-2.15, sz=19)
        good_tree = VGroup(good_n0, good_n1, good_n2, g01, g12, good_badge)

        self.play(ReplacementTransform(bad_tree, good_tree), run_time=3.5)
        self.play(Indicate(good_n1, color=MINT, scale_factor=1.08), run_time=3.0)

        # Animate value propagation x -> norm2([x, 2])
        x_val_tr = ValueTracker(-2.5)
        prop_grp = VGroup()

        def redraw_prop():
            clear_vgroup(prop_grp)
            xv = x_val_tr.get_value()
            fv = math.hypot(xv, 2.0)
            lbl = fit_readout(f"x = {xv:+.2f}  →  ‖[x, 2]‖₂ = {fv:.3f}", GOLD, y=-2.15, sz=19)
            prop_grp.add(lbl)
            # Highlight dot traveling along tree
            t_pos = -1.05 + 2.85 * ((xv + 2.5) / 5.0)
            prop_grp.add(Dot([1.65, t_pos, 0], radius=0.09, color=GOLD))

        self.remove(good_badge)
        prop_grp.add_updater(lambda m: redraw_prop())
        self.add(prop_grp)
        self.play(x_val_tr.animate.set_value(2.5), run_time=9.0, rate_func=there_and_back)
        self.play(x_val_tr.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        prop_grp.clear_updaters()
        clear_vgroup(prop_grp)
        self.remove(prop_grp)
        self.wait(2.5)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Curve f(x)=sqrt(x^2+4) & 3D SOCP Slice Visualization
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Hình học:  f(x) = √(x² + 4) là lát cắt nón Q³", color=LAVENDER, size=22, y=4.08)
        card2 = badge_box([
            ("Chứng minh giải tích vs. Hình học nón:", GOLD, 20),
            ("• f''(x) = 4 / (x² + 4)^(3/2) > 0 ∀x → f(x) lồi chặt!", CYAN, 20),
            ("• Đặt (t, x, 2) ∈ Q³  ⟺  √(x² + 2²) ≤ t (lát cắt phẳng của nón).", MINT, 19),
            ("• Cực tiểu toàn cục duy nhất: x* = 0,  f* = 2.000.", PINK, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(
            FadeOut(good_tree),
            Transform(cap1, cap2), Transform(card1, card2),
            run_time=2.0,
        )

        # 2D Axes on stage: x in [-3.2, 3.2], y in [0, 4.5]
        # Map (x, y) -> [0.75 * x, -1.65 + 0.85 * y, 0]
        def pt2d(xv, yv):
            return np.array([0.75 * xv, -1.65 + 0.85 * yv, 0.0])

        ax_x = Arrow(pt2d(-3.3, 0), pt2d(3.3, 0), buff=0, color=WHITE, stroke_width=2.0, tip_length=0.16)
        ax_y = Arrow(pt2d(0, -0.2), pt2d(0, 4.4), buff=0, color=WHITE, stroke_width=2.0, tip_length=0.16)
        lbl_x = Text("x", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.08)
        lbl_y = Text("t", font=SANS, font_size=18, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.08)

        xs_curve = np.linspace(-3.0, 3.0, 80)
        hyper_pts = [pt2d(xv, math.hypot(xv, 2.0)) for xv in xs_curve]
        hyper_curve = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly(hyper_pts)
        # Asymptote lines t = |x|
        asym_l = DashedLine(pt2d(0, 0), pt2d(-3.0, 3.0), color=TEAL, stroke_width=2.0, dash_length=0.1)
        asym_r = DashedLine(pt2d(0, 0), pt2d(3.0, 3.0), color=TEAL, stroke_width=2.0, dash_length=0.1)
        # Epigraph fill polygon above curve up to y=4.2
        epi_pts = [pt2d(xv, math.hypot(xv, 2.0)) for xv in xs_curve] + [pt2d(3.0, 4.2), pt2d(-3.0, 4.2)]
        epi_poly = Polygon(*epi_pts, fill_color=CYAN, fill_opacity=0.18, stroke_width=0)

        act2_static = VGroup(epi_poly, ax_x, ax_y, lbl_x, lbl_y, asym_l, asym_r, hyper_curve)
        self.play(FadeIn(act2_static), run_time=2.5)

        x_sweep = ValueTracker(-2.8)
        sweep_grp = VGroup()

        def redraw_sweep():
            clear_vgroup(sweep_grp)
            xv = x_sweep.get_value()
            fv = math.hypot(xv, 2.0)
            slope = xv / fv
            fpp = 4.0 / (fv ** 3)
            p_cur = pt2d(xv, fv)
            # Tangent line segment
            dx = 0.95
            p_a = pt2d(xv - dx, fv - slope * dx)
            p_b = pt2d(xv + dx, fv + slope * dx)
            sweep_grp.add(Line(p_a, p_b, color=GOLD, stroke_width=2.6))
            # Projection drop & dot
            sweep_grp.add(DashedLine(p_cur, pt2d(xv, 0), color=PINK, stroke_width=1.8))
            sweep_grp.add(Dot(p_cur, radius=0.11, color=GOLD))
            status = "CỰC TIỂU x*=0 ✓" if abs(xv) < 0.08 else "ĐANG QUÉT"
            col = MINT if abs(xv) < 0.08 else GOLD
            sweep_grp.add(fit_readout(f"x={xv:+.2f} · f={fv:.3f} · f''={fpp:.3f}>0 · {status}", col, y=-2.22, sz=18))

        sweep_grp.add_updater(lambda m: redraw_sweep())
        self.add(sweep_grp)
        self.play(x_sweep.animate.set_value(2.8), run_time=17.0, rate_func=smooth)
        self.play(x_sweep.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(2.5)
        sweep_grp.clear_updaters()
        clear_vgroup(sweep_grp)
        self.remove(sweep_grp)

        # Highlight minimum (0, 2)
        min_dot = Dot(pt2d(0.0, 2.0), radius=0.13, color=MINT)
        min_ring = Circle(radius=0.25, color=MINT, stroke_width=3.0).move_to(pt2d(0.0, 2.0))
        self.play(FadeIn(min_dot), Create(min_ring), run_time=3.0)
        self.wait(3.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~48s): Mini-Lab A — Lasso Recovery vs Regularization λ
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Mini-Lab Lasso:  min ½‖Ax − b‖₂² + λ‖x‖₁", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Hồi quy thưa Lasso trong CVXPY (m = 80, n = 40):", GOLD, 20),
            ("• x_true[:5] = [1.2, −0.8, 0.4, 0.0, −1.1] (các hệ số khác = 0).", CYAN, 19),
            ("• λ = 0 (OLS): nhiễu tràn vào các thành phần 0.", CORAL, 19),
            ("• λ = 0.20: chuẩn ℓ₁ ép nhiễu về 0, khôi phục đúng cấu trúc thưa ✓.", MINT, 19),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeOut(act2_static), FadeOut(min_dot), FadeOut(min_ring),
            Transform(cap1, cap3), Transform(card1, card3),
            run_time=2.0,
        )

        # 6 bars: x1..x5 + noise index x6
        base_y = 0.20
        x_cols = [-2.0, -1.2, -0.4, 0.4, 1.2, 2.0]
        bar_labels = ["x₁", "x₂", "x₃", "x₄", "x₅", "nhiễu"]
        zero_axis = Line([-2.55, base_y, 0], [2.55, base_y, 0], color=WHITE, stroke_width=2.0)
        target_vals = [1.2, -0.8, 0.4, 0.0, -1.1, 0.0]
        ols_vals = [1.29, -0.91, 0.49, 0.28, -1.18, -0.34]

        # Target ghost markers
        ghost_marks = VGroup()
        lbls_x = VGroup()
        for idx, (cx, tv, bl) in enumerate(zip(x_cols, target_vals, bar_labels)):
            gy = base_y + tv * 1.15
            ghost_marks.add(Line([cx - 0.26, gy, 0], [cx + 0.26, gy, 0], color=GOLD, stroke_width=2.5, stroke_opacity=0.75))
            lbls_x.add(Text(bl, font=SANS, font_size=16, color=WHITE).move_to([cx, -1.55, 0]))

        legend_lasso = Text("Vạch vàng: x_true  ·  Cột màu: nghiệm x̂(λ)", font=SANS, font_size=17, color=GOLD).move_to([0, 2.45, 0])
        self.play(FadeIn(zero_axis), FadeIn(ghost_marks), FadeIn(lbls_x), FadeIn(legend_lasso), run_time=2.2)

        lam_tr = ValueTracker(0.0)
        bars_grp = VGroup()

        def soft_thresh(v, th):
            if abs(v) <= th:
                return 0.0
            return v - math.copysign(th, v)

        def redraw_lasso():
            clear_vgroup(bars_grp)
            lam = lam_tr.get_value()
            # Effective shrinkage threshold ~ 1.75 * lam
            th = 1.75 * lam
            vals = [soft_thresh(ov, th) for ov in ols_vals]
            l1 = sum(abs(v) for v in vals)
            nnz = sum(1 for v in vals if abs(v) > 0.03)
            for idx, (cx, v) in enumerate(zip(x_cols, vals)):
                h = max(0.04, abs(v) * 1.15)
                col = CYAN if v >= 0 else PINK
                if abs(v) <= 0.03:
                    col = TEAL
                cy = base_y + (h / 2.0 if v >= 0 else -h / 2.0)
                bars_grp.add(Rectangle(width=0.46, height=h, fill_color=col, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.2).move_to([cx, cy, 0]))
                val_t = Text(f"{v:+.2f}", font=SANS, font_size=14, color=col).move_to([cx, base_y + (h + 0.22 if v >= 0 else -h - 0.22), 0])
                bars_grp.add(val_t)
            tag_col = MINT if 0.16 <= lam <= 0.25 else (CORAL if lam < 0.08 else GOLD)
            status = "KHÔI PHỤC THƯA ✓" if 0.16 <= lam <= 0.25 else ("NHIỄU OLS" if lam < 0.08 else "CO RÚT QUÁ MỨC")
            bars_grp.add(fit_readout(f"λ = {lam:.2f} · ‖x‖₁ = {l1:.2f} · nnz = {nnz}/6 · {status}", tag_col, y=-2.22, sz=18))

        bars_grp.add_updater(lambda m: redraw_lasso())
        self.add(bars_grp)
        self.play(lam_tr.animate.set_value(0.20), run_time=16.0, rate_func=smooth)
        self.wait(3.0)
        self.play(lam_tr.animate.set_value(0.55), run_time=12.0, rate_func=smooth)
        self.play(lam_tr.animate.set_value(0.20), run_time=10.0, rate_func=smooth)
        self.wait(2.5)
        bars_grp.clear_updaters()
        clear_vgroup(bars_grp)
        self.remove(bars_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~44s): Mini-Lab B — Hard-Margin SVM Margin Maximization
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Mini-Lab SVM:  min ½‖w‖₂²  s.t.  yᵢ(wᵀaᵢ + b) ≥ 1", color=MINT, size=22, y=4.08)
        card4 = badge_box([
            ("Máy vectơ hỗ trợ (SVM) biên cứng dạng QP:", GOLD, 20),
            ("• Lớp +1 (lam) và −1 (hồng) tách biệt tuyến tính trên ℝ².", CYAN, 19),
            ("• Tối thiểu hóa ½‖w‖₂² tương đương tối đa hóa lề 2 / ‖w‖₂.", MINT, 19),
            ("• Các điểm chạm biên yᵢ(wᵀaᵢ + b) = 1 chính là Support Vectors ★.", PINK, 19),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeOut(zero_axis), FadeOut(ghost_marks), FadeOut(lbls_x), FadeOut(legend_lasso),
            Transform(cap1, cap4), Transform(card1, card4),
            run_time=2.0,
        )

        # Two separable clusters centered around (+1.3, +1.0) and (-1.3, -1.0)
        # Optimal separating line: x + y = 0 (slope -1, angle -45 deg)
        pos_pts = [(1.1, 0.6), (0.6, 1.1), (1.7, 1.3), (1.4, 2.0), (2.1, 0.8), (1.9, 1.8)]
        neg_pts = [(-1.1, -0.6), (-0.6, -1.1), (-1.7, -1.3), (-1.4, -2.0), (-2.1, -0.8), (-1.9, -1.8)]

        def sv_pt(px, py):
            return np.array([px * 0.95, 0.35 + py * 0.95, 0.0])

        dots_pos = VGroup(*[Dot(sv_pt(x, y), radius=0.095, color=CYAN) for x, y in pos_pts])
        dots_neg = VGroup(*[Dot(sv_pt(x, y), radius=0.095, color=PINK) for x, y in neg_pts])
        self.play(FadeIn(dots_pos), FadeIn(dots_neg), run_time=2.2)

        # Animate angle theta from 0.25 rad (poor margin) to pi/4 = 0.7854 (optimal!)
        ang_tr = ValueTracker(0.20)
        svm_grp = VGroup()

        def redraw_svm():
            clear_vgroup(svm_grp)
            th = ang_tr.get_value()
            nx, ny = math.cos(th), math.sin(th)
            tx, ty = -ny, nx
            # Compute min signed projection for +1 and max for -1
            m_pos = min(nx * px + ny * py for px, py in pos_pts)
            m_neg = max(nx * px + ny * py for px, py in neg_pts)
            half_margin = 0.5 * (m_pos - m_neg)
            center_off = 0.5 * (m_pos + m_neg)

            def make_line(offset, col, dashed=False, sw=2.6):
                p1 = sv_pt(offset * nx - 2.6 * tx, offset * ny - 2.6 * ty)
                p2 = sv_pt(offset * nx + 2.6 * tx, offset * ny + 2.6 * ty)
                if dashed:
                    return DashedLine(p1, p2, color=col, stroke_width=sw, dash_length=0.12)
                return Line(p1, p2, color=col, stroke_width=sw)

            svm_grp.add(make_line(center_off, GOLD, dashed=False, sw=3.2))
            svm_grp.add(make_line(center_off + half_margin, CYAN, dashed=True, sw=2.2))
            svm_grp.add(make_line(center_off - half_margin, PINK, dashed=True, sw=2.2))

            # Highlight support vectors within 0.05 of margin
            for px, py in pos_pts:
                if abs((nx * px + ny * py) - (center_off + half_margin)) < 0.06:
                    svm_grp.add(Circle(radius=0.18, color=GOLD, stroke_width=2.5).move_to(sv_pt(px, py)))
            for px, py in neg_pts:
                if abs((nx * px + ny * py) - (center_off - half_margin)) < 0.06:
                    svm_grp.add(Circle(radius=0.18, color=GOLD, stroke_width=2.5).move_to(sv_pt(px, py)))

            margin_val = 2.0 * half_margin
            w_norm = 2.0 / max(margin_val, 1e-4)
            is_opt = abs(th - math.pi / 4.0) < 0.04
            col = MINT if is_opt else GOLD
            st = "LỀ CỰC ĐẠI ✓" if is_opt else "ĐANG XOAY MẶT PHÂN CÁCH"
            svm_grp.add(fit_readout(f"Lề 2/‖w‖₂ = {margin_val:.3f} · ½‖w‖₂² = {0.5*w_norm*w_norm:.3f} · {st}", col, y=-2.22, sz=18))

        svm_grp.add_updater(lambda m: redraw_svm())
        self.add(svm_grp)
        self.play(ang_tr.animate.set_value(1.22), run_time=16.0, rate_func=smooth)
        self.play(ang_tr.animate.set_value(math.pi / 4.0), run_time=15.0, rate_func=smooth)
        self.wait(4.0)
        svm_grp.clear_updaters()
        clear_vgroup(svm_grp)
        self.remove(svm_grp)

        # ══════════════════════════════════════════════════════════════════
        # SUMMARY (~10s): Formulas & Key Takeaways at the End
        # ══════════════════════════════════════════════════════════════════
        self.play(FadeOut(dots_pos), FadeOut(dots_neg), FadeOut(stage), FadeOut(cap1), FadeOut(card1), run_time=1.4)

        sum_cap = view_caption("Tóm tắt cốt lõi · Ba nguyên tắc vàng với DCP & CVXPY", color=GOLD, size=24, y=3.75)
        sum_box = badge_box([
            ("1. Kiểm tra DCP:  h(g(x)) cần hợp chuẩn (convex(affine) là an toàn nhất).", CYAN, 20),
            ("2. Sửa DCPError:  √(x² + 4) → cp.norm2(cp.hstack([x, 2]))  (1 nón SOCP).", MINT, 20),
            ("3. Chuẩn hóa tự động:  Lasso → QP/SOCP,  SVM → QP; CVXPY tự gọi Clarabel/SCS.", PINK, 20),
            ("4. Ghi nhớ:  DCP là điều kiện ĐỦ để lồi, không phải điều kiện CẦN!", GOLD, 20),
        ], y=0.45, w=8.3, h=3.85, accent=GOLD)

        self.play(FadeIn(sum_cap), FadeIn(sum_box), run_time=2.5)
        self.wait(6.0)
