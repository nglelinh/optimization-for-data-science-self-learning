"""Manim 3D-neon reel (>= 3 min): Likelihood & Maximum Likelihood Estimation (MLE).
Lesson: 00-04-03 Likelihood và Ước Lượng Hợp Lý Tối Đa (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-04-03 ────────────────────────────────
# Main worked example: n = 10 coin flips, k = 7 heads, 3 tails
N_FLIP, K_HEADS, K_TAILS = 10, 7, 3
P_HAT = K_HEADS / N_FLIP  # 0.7
assert abs(P_HAT - 0.7) < 1e-12

def log_lik(p):
    return K_HEADS * math.log(p) + K_TAILS * math.log(1.0 - p)

def d1_log_lik(p):
    return K_HEADS / p - K_TAILS / (1.0 - p)

def d2_log_lik(p):
    return -K_HEADS / (p * p) - K_TAILS / ((1.0 - p) ** 2)

assert abs(d1_log_lik(0.7)) < 1e-12
assert abs(d2_log_lik(0.7) - (-47.619047619)) < 1e-4
assert d2_log_lik(0.7) < 0

# Secondary example from lesson: n = 5, 3 heads, 2 tails
L5_06 = math.comb(5, 3) * (0.6 ** 3) * (0.4 ** 2)
L5_05 = math.comb(5, 3) * (0.5 ** 3) * (0.5 ** 2)
assert abs(L5_06 - 0.3456) < 1e-9
assert abs(L5_05 - 0.3125) < 1e-9

# Normal MLE sample data
NORM_DATA = np.array([0.8, 1.3, 1.7, 2.0, 2.2, 2.5, 2.8, 3.5])
X_BAR = float(np.mean(NORM_DATA))  # 2.1
SIGMA_MLE = float(np.sqrt(np.mean((NORM_DATA - X_BAR) ** 2)))
assert abs(X_BAR - 2.1) < 1e-9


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


class OptMLE(Scene):
    def construct(self):
        stars = make_starfield(90, seed=403)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): Probability vs Likelihood — Forward vs Inverse
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · SUY LUẬN THỐNG KÊ & TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Likelihood & Ước lượng MLE", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Từ Dữ liệu ngược về Tham số", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Xác suất (xuôi) vs Hàm hợp lý L(p | dữ liệu) (ngược)", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Tung đồng xu n = 10 lần, thấy k = 7 mặt ngửa, 3 mặt sấp:", GOLD, 22),
            ("• Xác suất: cố định p, dự đoán dữ liệu k (tổng xác suất = 1).", CYAN, 21),
            ("• Likelihood L(p) = C(10,7) p⁷(1−p)³: cố định dữ liệu, thay đổi p!", PINK, 21),
            ("• Lưu ý: L(p) KHÔNG phải phân phối xác suất theo p (∫L ≠ 1)!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1), run_time=1.2)

        # Plot L(p) = comb(10,7) p^7 (1-p)^3 on p in [0, 1]
        def pt_l(p, lv):
            return np.array([-2.2 + p * 4.4, -1.75 + (lv / 0.30) * 3.85, 0.0])

        ax_p = Arrow(pt_l(-0.04, 0), pt_l(1.05, 0), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        lbl_p = Text("p", font=SANS, font_size=20, color=WHITE).next_to(ax_p.get_end(), UP, buff=0.14)
        p_ticks = VGroup()
        for pv in (0.0, 0.2, 0.5, 0.7, 1.0):
            q = pt_l(pv, 0)
            p_ticks.add(Line(q + DOWN * 0.07, q + UP * 0.07, color=WHITE, stroke_opacity=0.5))
            p_ticks.add(Text(f"{pv:.1f}", font=SANS, font_size=15, color=GOLD if pv == 0.7 else WHITE).next_to(q, DOWN, buff=0.14))

        ps = np.linspace(0.01, 0.99, 120)
        l_pts = [pt_l(p, math.comb(10, 7) * (p ** 7) * ((1.0 - p) ** 3)) for p in ps]
        l_curve = VMobject(color=PINK, stroke_width=4.0).set_points_smoothly(l_pts)
        self.play(Create(ax_p), FadeIn(lbl_p), FadeIn(p_ticks), Create(l_curve), run_time=2.5)

        p_tr = ValueTracker(0.25)

        def make_lik_probe():
            pv = p_tr.get_value()
            lv = math.comb(10, 7) * (pv ** 7) * ((1.0 - pv) ** 3)
            peak = abs(pv - 0.7) < 0.025
            col = GOLD if peak else CYAN
            pos = pt_l(pv, lv)
            g = VGroup()
            g.add(DashedLine(pt_l(pv, 0), pos, color=col, stroke_width=2.2))
            g.add(Dot(pos, radius=0.10, color=col))
            st = f"p = {pv:.2f}  ·  L(p) = {lv:.4f}" + ("  ★ ĐỈNH MLE!" if peak else "")
            g.add(stage_text(st, col, size=20).move_to([0, 2.95, 0]))
            return g

        lik_dyn = always_redraw(make_lik_probe)
        self.add(lik_dyn)
        self.play(p_tr.animate.set_value(0.50), run_time=5.0, rate_func=smooth)
        self.wait(2.5)
        self.play(p_tr.animate.set_value(0.70), run_time=5.5, rate_func=smooth)
        self.wait(4.5)
        self.play(p_tr.animate.set_value(0.90), run_time=4.0, rate_func=smooth)
        self.play(p_tr.animate.set_value(0.70), run_time=4.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(lik_dyn)
        self.play(FadeOut(Group(cap1, card1, ax_p, lbl_p, p_ticks, l_curve)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Coin-Flip MLE — Log-Likelihood ℓ(p), Score & Curvature
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Log-Likelihood ℓ(p) = 7 ln p + 3 ln(1−p) lõm chặt!", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("Giải tay MLE cho n = 10, k = 7 (ví dụ bài học):", GOLD, 22),
            ("• Điểm dừng:  ℓ'(p) = 7/p − 3/(1−p) = 0  ⇒  p̂ = 0.7!", CYAN, 21),
            ("• Đạo hàm bậc hai:  ℓ''(p) = −7/p² − 3/(1−p)² < 0  ∀p ∈ (0,1).", MINT, 21),
            ("• Tại p̂ = 0.7:  ℓ''(0.7) ≈ −47.62 < 0 ⇒ Cực đại toàn cục duy nhất!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Plot log_lik(p) for p in [0.15, 0.96], range [-15, -5.5]
        def pt_ll(p, yv):
            return np.array([-2.2 + p * 4.4, -1.85 + ((yv + 15.0) / 10.0) * 4.1, 0.0])

        ax_ll = Arrow(pt_ll(0.05, -15.0), pt_ll(1.02, -15.0), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        ps2 = np.linspace(0.16, 0.95, 110)
        ll_curve = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly([pt_ll(p, log_lik(p)) for p in ps2])
        self.play(Create(ax_ll), Create(ll_curve), run_time=2.2)

        p2_tr = ValueTracker(0.28)

        def make_tangent():
            pv = p2_tr.get_value()
            yv = log_lik(pv)
            slope = d1_log_lik(pv)
            at_opt = abs(pv - 0.7) < 0.02
            col = MINT if at_opt else GOLD
            pos = pt_ll(pv, yv)
            # Tangent vector in screen space
            dp = 0.14
            p_l = max(0.12, pv - dp)
            p_r = min(0.96, pv + dp)
            y_l = yv + slope * (p_l - pv)
            y_r = yv + slope * (p_r - pv)
            # Clamp vertical ends
            y_l = max(-15.0, min(-5.0, y_l))
            y_r = max(-15.0, min(-5.0, y_r))
            g = VGroup()
            g.add(Line(pt_ll(p_l, y_l), pt_ll(p_r, y_r), color=col, stroke_width=4.2))
            g.add(Dot(pos, radius=0.10, color=WHITE))
            st = f"p = {pv:.2f}  ·  ℓ'(p) = {slope:+.2f}" + ("  ★ SCORE = 0!" if at_opt else "")
            g.add(stage_text(st, col, size=20).move_to([0, 2.95, 0]))
            g.add(stage_text(f"ℓ''({pv:.2f}) = {d2_log_lik(pv):.1f} < 0 (lõm chặt)", LAVENDER, size=18).move_to([0, -2.20, 0]))
            return g

        tan_dyn = always_redraw(make_tangent)
        self.add(tan_dyn)
        self.play(p2_tr.animate.set_value(0.70), run_time=11.0, rate_func=smooth)
        ring_opt = Circle(radius=0.20, color=MINT, stroke_width=3.2).move_to(pt_ll(0.70, log_lik(0.70)))
        self.play(Create(ring_opt), run_time=1.2)
        self.wait(6.0)
        self.play(p2_tr.animate.set_value(0.88), run_time=5.5, rate_func=smooth)
        self.wait(2.5)
        self.play(p2_tr.animate.set_value(0.70), run_time=5.5, rate_func=smooth)
        self.wait(9.7)

        self.remove(tan_dyn)
        self.play(FadeOut(Group(cap2, card2, ax_ll, ll_curve, ring_opt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Normal MLE — Sliding Bell Curve over Fixed Data
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · MLE cho Phân phối Chuẩn N(μ, σ²)", color=CYAN, size=24, y=4.05)
        card3 = badge_box([
            ("Cố định 8 quan sát x₁,…,x₈ (trung bình x̄ = 2.10):", GOLD, 22),
            ("• Trượt tâm μ của đường cong chuông N(μ, σ²) khớp dữ liệu.", CYAN, 21),
            ("• ∂ℓ/∂μ = 0  ⇒  μ̂_MLE = (1/n) ∑ xᵢ = x̄ = 2.10!", MINT, 21),
            ("• ∂ℓ/∂σ² = 0 ⇒  σ̂²_MLE = (1/n) ∑ (xᵢ − x̄)² (phương sai mẫu).", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.3)

        # Top: bell curve sliding over 8 data dots; Bottom: log-likelihood parabola ℓ(μ)
        def pt_bell(x, y):
            return np.array([-2.2 + (x / 4.5) * 4.4, 0.55 + y * 3.8, 0.0])

        def pt_nll_bot(mu, ll):
            # ll around [-25, -8]
            return np.array([-2.2 + (mu / 4.5) * 4.4, -2.05 + ((ll + 26.0) / 18.0) * 1.65, 0.0])

        ax_b1 = Line(pt_bell(-0.2, 0), pt_bell(4.6, 0), color=WHITE, stroke_opacity=0.45, stroke_width=1.8)
        ax_b2 = Line(pt_nll_bot(-0.2, -26), pt_nll_bot(4.6, -26), color=WHITE, stroke_opacity=0.45, stroke_width=1.8)
        obs_dots = VGroup(*[Dot(pt_bell(xv, 0), radius=0.085, color=GOLD) for xv in NORM_DATA])

        def norm_ll(mu):
            s = SIGMA_MLE
            n = len(NORM_DATA)
            return -0.5 * n * math.log(2 * math.pi * s * s) - float(np.sum((NORM_DATA - mu) ** 2)) / (2 * s * s)

        mus3 = np.linspace(0.3, 3.9, 90)
        ll_norm_curve = VMobject(color=LAVENDER, stroke_width=3.2).set_points_smoothly([pt_nll_bot(m, max(-26.0, norm_ll(m))) for m in mus3])
        lbl_bot3 = Text("ℓ(μ) đạt đỉnh tại μ̂ = x̄ = 2.10", font=SANS, font_size=18, color=LAVENDER).move_to([0, -0.15, 0])

        self.play(Create(ax_b1), Create(ax_b2), FadeIn(obs_dots), Create(ll_norm_curve), FadeIn(lbl_bot3), run_time=2.2)

        mu3_tr = ValueTracker(0.75)
        xs_b = np.linspace(0.0, 4.4, 90)

        def make_bell_slide():
            mv = mu3_tr.get_value()
            s = SIGMA_MLE
            at_mean = abs(mv - X_BAR) < 0.06
            col = MINT if at_mean else CYAN
            pts = [pt_bell(x, math.exp(-0.5 * ((x - mv) / s) ** 2) / (s * math.sqrt(2 * math.pi))) for x in xs_b]
            llv = norm_ll(mv)
            g = VGroup()
            g.add(VMobject(color=col, stroke_width=3.8).set_points_smoothly(pts))
            g.add(DashedLine(pt_bell(mv, 0), pt_bell(mv, 0.55), color=col, stroke_width=2.0))
            g.add(Dot(pt_nll_bot(mv, max(-26.0, llv)), radius=0.10, color=col))
            st = f"μ = {mv:.2f}  ·  ℓ(μ) = {llv:.2f}" + ("  ★ μ̂_MLE = x̄!" if at_mean else "")
            g.add(stage_text(st, col, size=20).move_to([0, 2.95, 0]))
            return g

        bell_dyn = always_redraw(make_bell_slide)
        self.add(bell_dyn)
        self.play(mu3_tr.animate.set_value(3.5), run_time=9.0, rate_func=smooth)
        self.wait(2.5)
        self.play(mu3_tr.animate.set_value(X_BAR), run_time=8.5, rate_func=smooth)
        self.wait(17.5)

        self.remove(bell_dyn)
        self.play(FadeOut(Group(cap3, card3, ax_b1, ax_b2, obs_dots, ll_norm_curve, lbl_bot3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): From MLE to MAP (Bayesian Regularization / Ridge)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Mở rộng sang MAP: Cộng tiên nghiệm ⇒ Điều chuẩn!", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("MAP:  max [ ℓ(θ) + log p(θ) ]  ↔  min [ NLL(θ) + ½λθ² ]", GOLD, 22),
            ("• λ = 0: chỉ tối ưu dữ liệu ⇒ nghiệm MLE (θ̂_MLE = 2.10).", CYAN, 21),
            ("• Tăng λ > 0 (tiên nghiệm Gauss): kéo θ̂_MAP về 0 (Ridge L₂)!", MINT, 21),
            ("• Giúp chống quá khớp (overfitting) khi số mẫu ít!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.3)

        # Plot concave objective J(theta) = -(theta - 2.1)^2 - lam * theta^2 on theta in [-1.5, 3.8]
        def pt_map(th, val):
            return np.array([-1.2 + th * 0.92, 1.95 + val * 0.42, 0.0])

        ax_map = Arrow(pt_map(-1.6, -9.0), pt_map(3.8, -9.0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=1.8)
        zero_ln = DashedLine(pt_map(0, -9.0), pt_map(0, 0.5), color=GOLD, stroke_opacity=0.45, stroke_width=1.8)
        lbl_zero = Text("θ = 0", font=SANS, font_size=17, color=GOLD).next_to(pt_map(0, -9.0), DOWN, buff=0.12)
        ths4 = np.linspace(-1.4, 3.6, 100)
        mle_ref = VMobject(color=CYAN, stroke_width=2.6, stroke_opacity=0.55).set_points_smoothly([pt_map(t, max(-9.0, -(t - 2.1) ** 2)) for t in ths4])
        self.play(Create(ax_map), Create(zero_ln), FadeIn(lbl_zero), Create(mle_ref), run_time=2.0)

        lam_tr = ValueTracker(0.0)

        def make_map_curve():
            lv = lam_tr.get_value()
            # max -(theta - 2.1)^2 - lv * theta^2 => theta_map = 2.1 / (1 + lv)
            th_star = 2.1 / (1.0 + lv)
            y_star = -(th_star - 2.1) ** 2 - lv * (th_star ** 2)
            pts = [pt_map(t, max(-9.0, -(t - 2.1) ** 2 - lv * (t ** 2))) for t in ths4]
            g = VGroup()
            g.add(VMobject(color=MINT, stroke_width=4.0).set_points_smoothly(pts))
            g.add(DashedLine(pt_map(th_star, -9.0), pt_map(th_star, y_star), color=MINT, stroke_width=2.2))
            g.add(Dot(pt_map(th_star, y_star), radius=0.10, color=GOLD))
            st = f"λ = {lv:.2f}  ⇒  θ̂_MAP = 2.1/(1+λ) = {th_star:.2f}"
            g.add(stage_text(st, MINT, size=20).move_to([0, 2.95, 0]))
            return g

        map_dyn = always_redraw(make_map_curve)
        self.add(map_dyn)
        self.play(lam_tr.animate.set_value(2.5), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(lam_tr.animate.set_value(0.5), run_time=7.0, rate_func=smooth)
        self.wait(10.2)

        self.remove(map_dyn)
        self.play(FadeOut(Group(cap4, card4, ax_map, zero_ln, lbl_zero, mle_ref)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · MLE & Cầu nối Tối ưu hóa Lồi", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Likelihood L(θ|x) cố định dữ liệu và tối ưu theo tham số θ.", CYAN, 22),
            ("2. Log-Likelihood ℓ(θ) biến tích thành tổng, giữ nguyên argmax.", GOLD, 22),
            ("3. Score ℓ'(θ) = 0 & ℓ''(θ) < 0 xác nhận cực đại toàn cục duy nhất.", MINT, 22),
            ("4. Cộng tiên nghiệm log p(θ) chuyển MLE thành MAP (điều chuẩn L₂/L₁).", LAVENDER, 21),
            ("• Bài học 00-04-03 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
