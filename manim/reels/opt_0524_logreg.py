"""Manim 3D-neon reel (>= 3 min): Logistic Regression — Sigmoid, Convex Cross-Entropy & Newton Step.
Lesson: 05-02-04 Logistic Regression (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-02-04 ────────────────────────────────
# Example: (x1, y1) = (1, 1), (x2, y2) = (-1, 0), no intercept
# L(w) = -0.5 * [log(sigma(w)) + log(1 - sigma(-w))] = log(1 + exp(-w))
# At w = 0: p1 = p2 = 0.5, L(0) = log(2) = 0.6931, grad = -0.5, H = 0.25
# 1 Newton step: w1 = 0 - (-0.5)/0.25 = 2.0 => p1 = 0.8808, p2 = 0.1192, L(2) = 0.1269
def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-max(-30.0, min(30.0, z))))


assert abs(math.log(1.0 + math.exp(0.0)) - math.log(2.0)) < 1e-12
assert abs(sigmoid(2.0) - 1.0 / (1.0 + math.exp(-2.0))) < 1e-12
assert abs(math.log(1.0 + math.exp(-2.0)) - 0.1269280110429726) < 1e-12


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


class OptLogReg(Scene):
    def construct(self):
        stars = make_starfield(90, seed=524)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-02-04", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hồi Quy Logistic", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Sigmoid · Cross-Entropy Lồi · Bước Newton", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Linear Regression Failure vs Sigmoid σ(z) ∈ (0, 1)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Tại sao cần Sigmoid σ(z) = 1/(1 + e⁻ᶻ) ∈ (0, 1)?", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Phân loại nhị phân y ∈ {0, 1} với dữ liệu có điểm lệch:", GOLD, 20),
            ("• Hồi quy tuyến tính vượt khỏi [0, 1] và bị điểm xa làm lệch ngưỡng!", CORAL, 20),
            ("• Hàm Sigmoid σ(wx) luôn bị chặn trong (0, 1) — xác suất hợp lệ.", CYAN, 20),
            ("• Tăng độ dốc w làm đường cong S chuyển pha sắc nét tại ngưỡng 0.5.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([-0.15 + x * 0.72, -0.75 + y * 2.25, 0.0])

        ax1_x = Arrow(pt1(-3.2, 0), pt1(3.4, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -0.25), pt1(0, 1.35), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        y1_line = DashedLine(pt1(-3.0, 1.0), pt1(3.2, 1.0), color=WHITE, stroke_opacity=0.25, stroke_width=1.5)
        y05_line = DashedLine(pt1(-3.0, 0.5), pt1(3.2, 0.5), color=GOLD, stroke_opacity=0.35, stroke_width=1.5)
        cls0 = VGroup(*[Dot(pt1(xi, 0.0), radius=0.085, color=CORAL) for xi in [-2.4, -1.6, -0.9]])
        cls1 = VGroup(*[Dot(pt1(xi, 1.0), radius=0.085, color=MINT) for xi in [0.7, 1.4, 2.8]])
        # Linear fit fails (goes < 0 and > 1)
        lin_fail = Line(pt1(-2.8, -0.18), pt1(3.1, 1.24), color=CORAL, stroke_width=2.6, stroke_opacity=0.65)
        lbl_lin = Text("Tuyến tính (lệch!)", font=SANS, font_size=14, color=CORAL).move_to(pt1(2.2, 1.22))
        base1 = VGroup(ax1_x, ax1_y, y1_line, y05_line, cls0, cls1, lin_fail, lbl_lin)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        w1_tr = ValueTracker(0.5)

        def make_sig_sweep():
            w = w1_tr.get_value()
            pts = [pt1(x, sigmoid(w * x)) for x in np.linspace(-3.0, 3.1, 60)]
            curve = VMobject(color=CYAN, stroke_width=4.0)
            curve.set_points_as_corners(pts)
            p_mid = Dot(pt1(0.0, 0.5), radius=0.08, color=GOLD)
            read = fit_readout(f"Độ dốc w = {w:.2f}  ·  σ(wx) ∈ (0, 1)  ·  Ngưỡng p = 0.5", CYAN)
            return VGroup(curve, p_mid, read)

        sig_obj = always_redraw(make_sig_sweep)
        self.add(sig_obj)
        self.play(w1_tr.animate.set_value(3.8), run_time=14.0, rate_func=smooth)
        self.play(w1_tr.animate.set_value(1.1), run_time=11.0, rate_func=smooth)
        self.play(w1_tr.animate.set_value(2.4), run_time=12.5, rate_func=smooth)
        self.wait(1.0)
        self.remove(sig_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Worked Example & 1-Step Newton (w=0 -> w=2)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Ví dụ bài học: (1, 1), (−1, 0) & Bước Newton w⁽¹⁾ = 2", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Ví dụ bài học · w⁽⁰⁾ = 0 ⇒ p̂₁ = p̂₂ = 0.50,  L(0) = log 2 ≈ 0.693:", GOLD, 20),
            ("• Gradient: ∇L(0) = −0.50;  Hessian: H(0) = 0.25 > 0 (Lồi chặt!).", WHITE, 20),
            ("• 1 bước Newton: w⁽¹⁾ = 0 − (−0.50)/0.25 = 2.00!", CYAN, 20),
            ("• Tại w = 2: p̂₁ = σ(2) ≈ 0.881, p̂₂ = 0.119, L giảm 0.693 → 0.127 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt2(x, y):
            return np.array([0.0 + x * 1.15, -0.80 + y * 2.30, 0.0])

        ax2_x = Arrow(pt2(-2.1, 0), pt2(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -0.2), pt2(0, 1.25), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        d_pos = Dot(pt2(1.0, 1.0), radius=0.10, color=MINT)
        d_neg = Dot(pt2(-1.0, 0.0), radius=0.10, color=CORAL)
        l_pos = Text("(1, 1)", font=SANS, font_size=15, color=MINT).next_to(pt2(1.0, 1.0), UP, buff=0.06)
        l_neg = Text("(−1, 0)", font=SANS, font_size=15, color=CORAL).next_to(pt2(-1.0, 0.0), DOWN, buff=0.06)
        base2 = VGroup(ax2_x, ax2_y, d_pos, d_neg, l_pos, l_neg)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base2), run_time=1.4)

        w2_tr = ValueTracker(0.0)

        def make_newton_sig():
            w = w2_tr.get_value()
            p1 = sigmoid(w)
            p2 = sigmoid(-w)
            loss = math.log(1.0 + math.exp(-w))
            at_newt = abs(w - 2.0) < 0.06
            col = GOLD if at_newt else CYAN
            pts = [pt2(x, sigmoid(w * x)) for x in np.linspace(-1.95, 1.95, 56)]
            curve = VMobject(color=col, stroke_width=3.8)
            curve.set_points_as_corners(pts)
            err1 = Line(pt2(1.0, 1.0), pt2(1.0, p1), color=MINT, stroke_width=2.5)
            err2 = Line(pt2(-1.0, 0.0), pt2(-1.0, p2), color=CORAL, stroke_width=2.5)
            h1 = Dot(pt2(1.0, p1), radius=0.075, color=col)
            h2 = Dot(pt2(-1.0, p2), radius=0.075, color=col)
            read = fit_readout(
                f"w={w:.2f}  ·  p̂₁={p1:.3f}, p̂₂={p2:.3f}  ·  L={loss:.3f}  {'✓ NEWTON' if at_newt else ''}",
                col,
            )
            return VGroup(curve, err1, err2, h1, h2, read)

        newt_obj = always_redraw(make_newton_sig)
        self.add(newt_obj)
        self.wait(1.5)
        self.play(w2_tr.animate.set_value(2.0), run_time=14.0, rate_func=smooth)
        self.wait(2.0)
        self.play(w2_tr.animate.set_value(4.2), run_time=11.0, rate_func=smooth)
        self.play(w2_tr.animate.set_value(2.0), run_time=10.5, rate_func=smooth)
        self.wait(1.0)
        self.remove(newt_obj)
        self.play(FadeOut(Group(cap2, card2, base2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Convex Cross-Entropy vs Non-Convex MSE on Sigmoid
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Cross-Entropy (Lồi chặt) vs MSE trên Sigmoid (Phi lồi)", color=PINK, size=21, y=4.08)
        card3 = badge_box([
            ("Tại sao KHÔNG dùng MSE (‖σ(Xw) − y‖₂²) cho Hồi quy Logistic?", PINK, 20),
            ("• Đường đỏ (MSE): có vùng phẳng bão hòa & điểm uốn → phi lồi!", CORAL, 20),
            ("• Đường xanh (Cross-Entropy): H(w) = p(1−p)x² ≥ 0 → LỒI CHẶT!", MINT, 20),
            ("• Gradient luôn sắc nét → Newton & Gradient Descent hội tụ toàn cục.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=PINK)

        def pt3(w, val):
            return np.array([0.0 + w * 0.72, -1.60 + val * 1.15, 0.0])

        ax3_x = Arrow(pt3(-3.4, 0), pt3(3.4, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -0.2), pt3(0, 3.2), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ce_pts = [pt3(w, math.log(1.0 + math.exp(-w))) for w in np.linspace(-2.9, 3.1, 60)]
        mse_pts = [pt3(w, 2.2 * (sigmoid(w) - 1.0) ** 2) for w in np.linspace(-2.9, 3.1, 60)]
        ce_curve = VMobject(color=MINT, stroke_width=3.6)
        ce_curve.set_points_as_corners(ce_pts)
        mse_curve = VMobject(color=CORAL, stroke_width=3.2)
        mse_curve.set_points_as_corners(mse_pts)
        lbl_ce = Text("Cross-Entropy (Lồi)", font=SANS, font_size=15, color=MINT).move_to(pt3(-1.5, 2.85))
        lbl_mse = Text("MSE (Phi lồi!)", font=SANS, font_size=15, color=CORAL).move_to(pt3(-2.1, 1.35))
        base3 = VGroup(ax3_x, ax3_y, ce_curve, mse_curve, lbl_ce, lbl_mse)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base3), run_time=1.4)

        w3_tr = ValueTracker(-2.6)

        def make_loss_balls():
            w = w3_tr.get_value()
            ce_v = math.log(1.0 + math.exp(-w))
            mse_v = 2.2 * (sigmoid(w) - 1.0) ** 2
            p_ce = pt3(w, ce_v)
            p_mse = pt3(w, mse_v)
            b_ce = Dot(p_ce, radius=0.095, color=MINT)
            b_mse = Dot(p_mse, radius=0.095, color=CORAL)
            g_ce = -sigmoid(-w)
            read = fit_readout(f"w={w:+.2f}  ·  CE={ce_v:.2f} (∇={g_ce:.2f})  |  MSE={mse_v:.2f}", WHITE)
            return VGroup(b_ce, b_mse, read)

        balls_obj = always_redraw(make_loss_balls)
        self.add(balls_obj)
        self.play(w3_tr.animate.set_value(2.9), run_time=16.0, rate_func=smooth)
        self.play(w3_tr.animate.set_value(-2.2), run_time=10.0, rate_func=smooth)
        self.play(w3_tr.animate.set_value(2.0), run_time=12.5, rate_func=smooth)
        self.wait(0.6)
        self.remove(balls_obj)
        self.play(FadeOut(Group(cap3, card3, base3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Loss Surface & L2 Regularization vs Separation
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Phân tách hoàn hảo & Chính quy hóa ℓ₂ (λ/2 ‖w‖₂²)", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Khi dữ liệu phân tách tuyến tính hoàn hảo:", LAVENDER, 20),
            ("• Nếu λ = 0: hàm mất mát giảm mãi khi ‖w‖ → ∞ (không có nghiệm hữu hạn!).", CORAL, 20),
            ("• Thêm chuẩn ℓ₂: (λ/2)‖w‖₂² bẻ cong mặt mất mát thành chén lồi chặt.", CYAN, 20),
            ("• Nghiệm tối ưu w* hữu hạn, duy nhất và tổng quát hóa tốt hơn ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        ang = ValueTracker(0.35)
        lam_tr = ValueTracker(0.0)
        c3 = np.array([0.0, 0.35, 0.0])

        def p3(x, y, z):
            R = rot_matrix(elev=0.66, azim=ang.get_value())
            return c3 + (R @ np.array([x, y, z])) * 0.90

        def make_logreg3d():
            lam = lam_tr.get_value()
            g = VGroup()
            g.add(Line(p3(-2.3, 0, 0), p3(2.3, 0, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.4))
            g.add(Line(p3(0, -2.3, 0), p3(0, 2.3, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.4))
            # Draw contour curves of f(w1, w2) = log(1 + exp(-(w1 + w2))) + 0.5 * lam * (w1^2 + w2^2)
            for lvl, col in [(0.35, GOLD), (0.75, CYAN), (1.25, LAVENDER), (1.85, PINK)]:
                pts = []
                for t in np.linspace(0, TAU, 54):
                    if lam < 0.05:
                        # Open valley extending along (1,1) direction
                        u = 0.8 * lvl * math.cos(t) + (1.2 - lvl * 0.4)
                        v = 0.55 * lvl * math.sin(t)
                    else:
                        r = math.sqrt(max(0.15, lvl / (0.4 + lam * 1.4)))
                        u = r * math.cos(t) + 0.65 / (1.0 + lam)
                        v = 0.72 * r * math.sin(t)
                    wx = u * 0.707 - v * 0.707
                    wy = u * 0.707 + v * 0.707
                    pts.append(p3(wx, wy, lvl * 0.75))
                ring = VMobject(color=col, stroke_width=2.4, stroke_opacity=0.85)
                ring.set_points_as_corners(pts)
                g.add(ring)
            opt_r = 1.45 if lam < 0.05 else 0.75 / (1.0 + lam * 0.8)
            p_opt = p3(opt_r * 0.707, opt_r * 0.707, 0.18)
            g.add(Dot(p_opt, radius=0.095, color=GOLD if lam > 0.1 else CORAL))
            msg = "λ = 0.00  ·  Thung lũng mở → w → ∞!" if lam < 0.05 else f"λ = {lam:.2f}  ·  Chén lồi chặt → w* hữu hạn ✓"
            g.add(fit_readout(msg, GOLD if lam > 0.1 else CORAL))
            return g

        lr3_obj = always_redraw(make_logreg3d)
        self.add(lr3_obj)
        self.play(ang.animate.set_value(0.35 + TAU * 0.55), lam_tr.animate.set_value(0.60), run_time=17.0, rate_func=linear)
        self.play(ang.animate.set_value(0.35 + TAU * 1.05), lam_tr.animate.set_value(0.0), run_time=11.0, rate_func=linear)
        self.play(ang.animate.set_value(0.35 + TAU * 1.30), lam_tr.animate.set_value(0.55), run_time=10.0, rate_func=smooth)
        self.remove(lr3_obj)
        self.play(FadeOut(Group(cap4, card4)), FadeOut(stage), run_time=1.5)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~21s): Summary Formula Card (Formulas at the end)
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hồi quy Logistic", color=GOLD, size=24, y=4.05)
        summary = badge_box([
            ("• Mô hình xác suất: P(y=1 | x) = σ(wᵀx + b) = 1 / (1 + e⁻ᶻ).", CYAN, 21),
            ("• Cross-Entropy âm hợp lý: L(w) = −∑[yᵢ log p̂ᵢ + (1−yᵢ) log(1−p̂ᵢ)].", GOLD, 21),
            ("• Hessian H(w) = XᵀDX ≽ 0 ⇒ Bài toán tối ưu LỒI (tổng quát toàn cục).", MINT, 21),
            ("• Ví dụ (1,1),(−1,0): w⁽⁰⁾=0 → Newton w⁽¹⁾=2, L giảm 0.693 → 0.127.", PINK, 21),
            ("• Phạt ℓ₂ (λ/2)‖w‖₂² giúp chống phân tách hoàn hảo (w → ∞).", LAVENDER, 21),
            ("• Bài học 05-02-04 · Tối ưu hóa cho Khoa học Dữ liệu.", TEAL, 20),
        ], y=0.25, w=8.2, h=5.0, accent=GOLD)

        self.play(FadeIn(cap5), FadeIn(summary), run_time=1.8)
        self.play(summary[1].animate.scale(1.02), run_time=5.0, rate_func=there_and_back)
        self.play(summary[0].animate.set_stroke(color=CYAN, width=2.8), run_time=5.0, rate_func=there_and_back)
        self.play(summary[1].animate.scale(1.015), run_time=5.0, rate_func=there_and_back)
        self.wait(1.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.5)
        self.wait(0.3)
