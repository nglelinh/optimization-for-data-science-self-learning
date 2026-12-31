"""Manim 3D-neon reel (>= 3 min): Linear Regression (Statistical View) — MLE, Gauss-Markov & MAP.
Lesson: 05-02-03 Linear Regression Statistical View (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-02-03 ────────────────────────────────
# Model: y_i = beta * x_i + eps_i, eps_i ~ N(0, sigma^2 = 4)
# Data: (1, 2), (2, 5)
# S(beta) = (2 - beta)^2 + (5 - 2*beta)^2 = 5*beta^2 - 24*beta + 29
# S'(beta) = 10*beta - 24 = 0 => beta_mle = 2.4, S_min = 0.2
# Var(beta_mle) = sigma^2 / (1^2 + 2^2) = 4 / 5 = 0.8, std = sqrt(0.8) = 0.8944
DATA_X = np.array([1.0, 2.0])
DATA_Y = np.array([2.0, 5.0])
SIGMA2 = 4.0
BETA_MLE = 2.4
VAR_BETA = 0.8
STD_BETA = math.sqrt(VAR_BETA)
assert abs(5 * BETA_MLE**2 - 24 * BETA_MLE + 29 - 0.2) < 1e-12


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


def fit_readout(txt, color, y=-2.22, max_w=5.30, sz=18):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptLinRegStat(Scene):
    def construct(self):
        stars = make_starfield(90, seed=523)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-02-03", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hồi Quy Tuyến Tính · Thống Kê", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("MLE · Gauss–Markov BLUE · MAP (Ridge & Lasso)", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt2(x, y):
            return np.array([-1.75 + x * 1.35, -1.65 + y * 0.62, 0.0])

        ax_x = Arrow(pt2(-0.3, 0), pt2(3.1, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.4), pt2(0, 6.4), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx = Text("x", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.05)
        ly = Text("y", font=SANS, font_size=18, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.05)
        dots_d = VGroup(*[Dot(pt2(xi, yi), radius=0.095, color=GOLD) for xi, yi in zip(DATA_X, DATA_Y)])
        lbls_d = VGroup(
            Text("(1,2)", font=SANS, font_size=15, color=GOLD).next_to(pt2(1, 2), LEFT, buff=0.08),
            Text("(2,5)", font=SANS, font_size=15, color=GOLD).next_to(pt2(2, 5), UP, buff=0.08),
        )
        base_mle = VGroup(ax_x, ax_y, lx, ly, dots_d, lbls_d)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): MLE with Gaussian Error Bells around y = beta * x
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Tối đa hợp lý (MLE) dưới nhiễu Gaussian ε ~ N(0, 4)", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · Mô hình y = βx + ε,  ε ~ N(0, σ²=4):", GOLD, 20),
            ("• Hai quan sát: (x₁,y₁) = (1, 2) và (x₂,y₂) = (2, 5).", WHITE, 20),
            ("• Tối đa hóa hợp lý ⇔ tối thiểu hóa −ℓ(β) = log(8π) + S(β)/8.", CYAN, 20),
            ("• Nghiệm MLE duy nhất: β̂_MLE = 24/10 = 2.40  (S* = 0.20) ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_mle), FadeIn(card1), run_time=2.2,
        )

        beta_tr = ValueTracker(1.0)

        def make_mle_anim():
            b = beta_tr.get_value()
            at_opt = abs(b - BETA_MLE) < 0.04
            col = GOLD if at_opt else CYAN
            line = Line(pt2(-0.2, -0.2 * b), pt2(2.6, 2.6 * b), color=col, stroke_width=3.6)
            g = VGroup(line)
            sse = 0.0
            for xi, yi in zip(DATA_X, DATA_Y):
                yhat = b * xi
                sse += (yi - yhat) ** 2
                p_obs = pt2(xi, yi)
                p_hat = pt2(xi, yhat)
                g.add(Line(p_obs, p_hat, color=CORAL, stroke_width=2.8))
                # Draw sideways Gaussian bell centered at yhat (std = 2 in y-units)
                bell_pts = []
                for dy in np.linspace(-2.2, 2.2, 24):
                    dens = math.exp(-0.5 * (dy ** 2) / SIGMA2)
                    p = pt2(xi + 0.34 * dens, yhat + dy)
                    bell_pts.append(p)
                bell = VMobject(color=LAVENDER, stroke_width=2.2, stroke_opacity=0.82)
                bell.set_points_as_corners(bell_pts)
                g.add(bell)
                g.add(Dot(p_hat, radius=0.065, color=col))
            nll = math.log(8.0 * math.pi) + sse / 8.0
            read = fit_readout(
                f"β={b:.2f}  ·  S(β)={sse:.2f}  ·  −ℓ(β)={nll:.2f}  {'✓ MLE (2.40)' if at_opt else ''}",
                col,
            )
            g.add(read)
            return g

        mle_obj = always_redraw(make_mle_anim)
        self.add(mle_obj)
        self.play(beta_tr.animate.set_value(3.2), run_time=14.0, rate_func=smooth)
        self.play(beta_tr.animate.set_value(2.4), run_time=12.0, rate_func=smooth)
        self.play(beta_tr.animate.set_value(1.75), run_time=7.0, rate_func=smooth)
        self.play(beta_tr.animate.set_value(2.4), run_time=7.0, rate_func=smooth)
        self.wait(1.0)
        self.remove(mle_obj)
        self.play(FadeOut(Group(cap1, card1, base_mle)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Negative Log-Likelihood Parabola & Variance Band
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Đường cong −ℓ(β) & Phương sai ước lượng Var(β̂) = 0.8", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Định lý Gauss–Markov & Phân phối mẫu của β̂_MLE:", GOLD, 20),
            ("• S(β) = 5β² − 24β + 29 là parabol lồi chặt (đạo hàm 10β − 24 = 0).", WHITE, 20),
            ("• XᵀX = 1² + 2² = 5  ⇒  Var(β̂) = σ²/(XᵀX) = 4/5 = 0.80 (σ ≈ 0.894).", CYAN, 20),
            ("• Với mọi ước lượng tuyến tính không chệch, OLS có phương sai nhỏ nhất!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt_nll(b, val):
            return np.array([-2.2 + (b - 0.8) * 1.45, -1.65 + (val - 3.0) * 0.65, 0.0])

        ax_b = Arrow(pt_nll(0.7, 3.0), pt_nll(3.9, 3.0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_l = Arrow(pt_nll(0.8, 2.8), pt_nll(0.8, 8.2), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lb = Text("β", font=SANS, font_size=18, color=WHITE).next_to(ax_b.get_end(), DOWN, buff=0.05)
        ll = Text("−ℓ(β)", font=SANS, font_size=17, color=WHITE).next_to(ax_l.get_end(), RIGHT, buff=0.05)

        nll_pts = [pt_nll(b, math.log(8.0 * math.pi) + (5 * b**2 - 24 * b + 29) / 8.0) for b in np.linspace(0.85, 3.80, 50)]
        nll_curve = VMobject(color=CYAN, stroke_width=3.6)
        nll_curve.set_points_as_corners(nll_pts)

        # Sampling distribution N(2.4, 0.8) scaled nicely along bottom
        gauss_pts = [
            pt_nll(b, 3.0 + 1.65 * math.exp(-0.5 * ((b - BETA_MLE) ** 2) / VAR_BETA))
            for b in np.linspace(0.85, 3.80, 55)
        ]
        gauss_curve = VMobject(color=LAVENDER, stroke_width=2.8)
        gauss_curve.set_points_as_corners(gauss_pts)
        ci_left = DashedLine(pt_nll(BETA_MLE - STD_BETA, 3.0), pt_nll(BETA_MLE - STD_BETA, 4.7), color=MINT, stroke_width=2.0)
        ci_right = DashedLine(pt_nll(BETA_MLE + STD_BETA, 3.0), pt_nll(BETA_MLE + STD_BETA, 4.7), color=MINT, stroke_width=2.0)
        ci_lbl = Text("β̂ ± 1σ = [1.51, 3.29]", font=SANS, font_size=15, color=MINT).move_to(pt_nll(2.4, 5.15))

        base_nll = VGroup(ax_b, ax_l, lb, ll, nll_curve, gauss_curve, ci_left, ci_right, ci_lbl)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base_nll), run_time=1.4)

        b2_tr = ValueTracker(0.95)

        def make_tangent():
            b = b2_tr.get_value()
            val = math.log(8.0 * math.pi) + (5 * b**2 - 24 * b + 29) / 8.0
            grad = (10.0 * b - 24.0) / 8.0
            p0 = pt_nll(b, val)
            p_l = pt_nll(b - 0.55, val - 0.55 * grad)
            p_r = pt_nll(b + 0.55, val + 0.55 * grad)
            at_opt = abs(b - BETA_MLE) < 0.05
            col = GOLD if at_opt else CORAL
            tan = Line(p_l, p_r, color=col, stroke_width=3.0)
            dot = Dot(p0, radius=0.095, color=col)
            vdrop = DashedLine(p0, pt_nll(b, 3.0), color=col, stroke_width=1.8)
            read = fit_readout(f"β={b:.2f}  ·  Đạo hàm ℓ'(β)={-grad:+.2f}  {'✓ CỰC TIỂU' if at_opt else ''}", col)
            return VGroup(vdrop, tan, dot, read)

        tan_obj = always_redraw(make_tangent)
        self.add(tan_obj)
        self.play(b2_tr.animate.set_value(3.65), run_time=14.0, rate_func=smooth)
        self.play(b2_tr.animate.set_value(BETA_MLE), run_time=12.0, rate_func=smooth)
        self.play(b2_tr.animate.set_value(1.55), run_time=5.0, rate_func=smooth)
        self.play(b2_tr.animate.set_value(BETA_MLE), run_time=6.0, rate_func=smooth)
        self.wait(0.8)
        self.remove(tan_obj)
        self.play(FadeOut(Group(cap2, card2, base_nll)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Gaussian (L2) vs Laplace (L1) Outlier Robustness
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Nhiễu Gaussian (ℓ₂) vs Nhiễu Laplace (ℓ₁) trước ngoại lai", color=PINK, size=21, y=4.08)
        card3 = badge_box([
            ("So sánh giả định nhiễu trên dữ liệu có điểm ngoại lai:", PINK, 20),
            ("• Nhiễu Gaussian ⇒ Tối thiểu ∑rᵢ² (ℓ₂): phạt bình phương, bị kéo mạnh!", CORAL, 20),
            ("• Nhiễu Laplace ⇒ Tối thiểu ∑|rᵢ| (ℓ₁): phạt tuyến tính, giữ chặt xu hướng!", MINT, 20),
            ("• Khi điểm thứ 3 bật cao, ℓ₁ (Laplace) gần như miễn nhiễm ngoại lai.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=PINK)

        def pt3(x, y):
            return np.array([-1.75 + x * 1.15, -1.75 + y * 0.38, 0.0])

        ax3_x = Arrow(pt3(-0.3, 0), pt3(3.3, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -0.5), pt3(0, 10.5), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        inliers = VGroup(
            Dot(pt3(1.0, 2.0), radius=0.095, color=GOLD),
            Dot(pt3(2.0, 5.0), radius=0.095, color=GOLD),
            Text("(1,2)", font=SANS, font_size=14, color=GOLD).next_to(pt3(1, 2), LEFT, buff=0.06),
            Text("(2,5)", font=SANS, font_size=14, color=GOLD).next_to(pt3(2, 5), LEFT, buff=0.06),
        )
        base_out = VGroup(ax3_x, ax3_y, inliers)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base_out), run_time=1.4)

        y_out_tr = ValueTracker(5.5)

        def make_outlier_cmp():
            yo = y_out_tr.get_value()
            xo = 2.5
            # L2 slope for y = b*x with (1,2), (2,5), (2.5, yo):
            # b_l2 = (1*2 + 2*5 + 2.5*yo) / (1 + 4 + 6.25)
            b_l2 = (12.0 + 2.5 * yo) / 11.25
            # L1 slope minimizing |2 - b| + |5 - 2b| + |yo - 2.5b|:
            # Weighted median of {2/1=2.0 (w=1), 5/2=2.5 (w=2), yo/2.5 (w=2.5)}
            # Total weight = 5.5 -> half = 2.75.
            # If yo/2.5 >= 2.5 (yo >= 6.25): cum_w at 2.0 is 1, at 2.5 is 3 >= 2.75 => b_l1 = 2.5!
            if yo / xo >= 2.5:
                b_l1 = 2.5
            elif yo / xo >= 2.0:
                b_l1 = yo / xo
            else:
                b_l1 = 2.0

            line_l2 = Line(pt3(-0.1, -0.1 * b_l2), pt3(2.8, 2.8 * b_l2), color=CORAL, stroke_width=3.4)
            line_l1 = Line(pt3(-0.1, -0.1 * b_l1), pt3(2.8, 2.8 * b_l1), color=MINT, stroke_width=3.4)
            dot_out = Dot(pt3(xo, yo), radius=0.11, color=PINK)
            lbl_out = Text(f"Ngoại lai (2.5, {yo:.1f})", font=SANS, font_size=14, color=PINK).next_to(pt3(xo, yo), LEFT, buff=0.08)
            leg = Text(f"ℓ₂ (Gaussian): β={b_l2:.2f}   |   ℓ₁ (Laplace): β={b_l1:.2f}", font=SANS, font_size=17, color=WHITE)
            if leg.width > 5.25:
                leg.scale_to_fit_width(5.25)
            leg.move_to([0, -2.22, 0])
            return VGroup(line_l2, line_l1, dot_out, lbl_out, leg)

        out_obj = always_redraw(make_outlier_cmp)
        self.add(out_obj)
        self.play(y_out_tr.animate.set_value(10.0), run_time=15.0, rate_func=smooth)
        self.wait(2.5)
        self.play(y_out_tr.animate.set_value(5.5), run_time=11.0, rate_func=smooth)
        self.play(y_out_tr.animate.set_value(9.5), run_time=9.0, rate_func=smooth)
        self.wait(0.8)
        self.remove(out_obj)
        self.play(FadeOut(Group(cap3, card3, base_out)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D MAP View — Ridge (L2 Ball) vs Lasso (L1 Diamond)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Ước lượng MAP: Ridge (ℓ₂) vs Lasso (ℓ₁, thưa)", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Góc nhìn Bayes (MAP) = Hợp lý + Tiên nghiệm:", LAVENDER, 20),
            ("• Tiên nghiệm Gaussian  p(β) ∝ exp(−λ‖β‖₂²) ⇒ Ridge (hình cầu trơn).", CYAN, 20),
            ("• Tiên nghiệm Laplace   p(β) ∝ exp(−λ‖β‖₁)  ⇒ Lasso (hình thoi nhọn).", GOLD, 20),
            ("• Đỉnh nhọn của ℓ₁ ép các hệ số nhỏ về đúng 0 → chọn đặc trưng tự động!", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        ang = ValueTracker(0.35)
        lam_tr = ValueTracker(0.0)
        c3 = np.array([0.0, 0.35, 0.0])

        def p3(x, y, z):
            R = rot_matrix(elev=0.68, azim=ang.get_value())
            return c3 + (R @ np.array([x, y, z])) * 0.90

        def make_map3d():
            lam = lam_tr.get_value()
            g = VGroup()
            # 3D axes
            g.add(Line(p3(-2.3, 0, 0), p3(2.3, 0, 0), color=WHITE, stroke_opacity=0.28, stroke_width=1.5))
            g.add(Line(p3(0, -2.3, 0), p3(0, 2.3, 0), color=WHITE, stroke_opacity=0.28, stroke_width=1.5))
            # L2 Ridge circle and L1 Lasso diamond at z=0
            r_ball = 1.35 - 0.35 * lam
            circ_pts = [p3(r_ball * math.cos(t), r_ball * math.sin(t), 0) for t in np.linspace(0, TAU, 48)]
            c_l2 = VMobject(color=CYAN, stroke_width=2.6)
            c_l2.set_points_as_corners(circ_pts)
            g.add(c_l2)

            diam_pts = [p3(r_ball, 0, 0), p3(0, r_ball, 0), p3(-r_ball, 0, 0), p3(0, -r_ball, 0), p3(r_ball, 0, 0)]
            c_l1 = VMobject(color=GOLD, stroke_width=2.8)
            c_l1.set_points_as_corners(diam_pts)
            g.add(c_l1)

            # Elliptical NLL bowls centered at OLS (1.45, 0.70)
            cx, cy = 1.45, 0.70
            for k, col in [(0.35, PINK), (0.70, LAVENDER), (1.05, TEAL)]:
                pts = []
                for t in np.linspace(0, TAU, 48):
                    u = k * 0.95 * math.cos(t)
                    v = k * 0.55 * math.sin(t)
                    # rotated 30 deg
                    rx = cx + u * 0.866 - v * 0.5
                    ry = cy + u * 0.5 + v * 0.866
                    pts.append(p3(rx, ry, k * 0.85))
                ell = VMobject(color=col, stroke_width=2.2, stroke_opacity=0.80)
                ell.set_points_as_corners(pts)
                g.add(ell)

            # OLS point and Lasso sparse point on axis (r_ball, 0)
            p_ols = p3(cx, cy, 0.0)
            p_lasso = p3(r_ball, 0.0, 0.0)
            p_ridge = p3(r_ball * 0.88, r_ball * 0.47, 0.0)
            g.add(Dot(p_ols, radius=0.075, color=PINK))
            g.add(Dot(p_ridge, radius=0.075, color=CYAN))
            g.add(Dot(p_lasso, radius=0.095, color=GOLD))
            g.add(Line(p_ols, p_lasso, color=GOLD, stroke_width=2.0, stroke_opacity=0.65))
            g.add(fit_readout(f"λ={lam:.2f}  ·  Lasso chạm trục (β₂=0 → Thưa!)  |  Ridge co đều", GOLD))
            return g

        map_obj = always_redraw(make_map3d)
        self.add(map_obj)
        self.play(ang.animate.set_value(0.35 + TAU * 0.6), lam_tr.animate.set_value(1.0), run_time=18.0, rate_func=linear)
        self.play(ang.animate.set_value(0.35 + TAU * 1.15), lam_tr.animate.set_value(0.25), run_time=14.0, rate_func=linear)
        self.play(ang.animate.set_value(0.35 + TAU * 1.35), lam_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.remove(map_obj)
        self.play(FadeOut(Group(cap4, card4)), FadeOut(stage), run_time=1.5)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~18s): Summary Formula Card (Formulas at the end)
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hồi quy Tuyến tính (Thống kê)", color=GOLD, size=24, y=4.05)
        summary = badge_box([
            ("• Nhiễu Gaussian N(0, σ²)  ⇒  MLE ≡ Bình phương tối thiểu (ℓ₂).", CYAN, 21),
            ("• Ví dụ (1,2), (2,5), σ²=4  ⇒  β̂_MLE = 2.4,  Var(β̂) = 4/5 = 0.8.", GOLD, 21),
            ("• Gauss–Markov: β̂_OLS là ước lượng tuyến tính không chệch tốt nhất (BLUE).", MINT, 21),
            ("• Nhiễu Laplace  ⇒  Hồi quy LAD (ℓ₁) bền vững trước ngoại lai.", PINK, 21),
            ("• MAP: Tiên nghiệm Gaussian ⇒ Ridge (ℓ₂);  Laplace ⇒ Lasso (ℓ₁, thưa).", LAVENDER, 21),
            ("• Bài học 05-02-03 · Tối ưu hóa cho Khoa học Dữ liệu.", TEAL, 20),
        ], y=0.25, w=8.2, h=5.0, accent=GOLD)

        self.play(FadeIn(cap5), FadeIn(summary), run_time=1.8)
        self.play(summary[1].animate.scale(1.02), run_time=5.2, rate_func=there_and_back)
        self.play(summary[0].animate.set_stroke(color=CYAN, width=2.8), run_time=5.2, rate_func=there_and_back)
        self.play(summary[1].animate.scale(1.015), run_time=5.2, rate_func=there_and_back)
        self.wait(1.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.5)
        self.wait(0.3)
