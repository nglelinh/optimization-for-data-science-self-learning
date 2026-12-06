"""Manim 3D-neon reel (>= 3 min): Common Probability Distributions & Loss Functions.
Lesson: 00-04-02 Các Phân Phối Xác Suất Thông Dụng (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-04-02 ────────────────────────────────
# Worked comparison on x = [1, 2, 6]:
DATA_X = np.array([1.0, 2.0, 6.0])
MU_GAUSS = float(np.mean(DATA_X))     # 3.0
MU_LAPLACE = float(np.median(DATA_X)) # 2.0
assert abs(MU_GAUSS - 3.0) < 1e-9
assert abs(MU_LAPLACE - 2.0) < 1e-9

def nll_gauss(mu):
    return 0.5 * float(np.sum((DATA_X - mu) ** 2))

def nll_laplace(mu):
    return float(np.sum(np.abs(DATA_X - mu)))

assert abs(nll_laplace(2.0) - 5.0) < 1e-9
assert abs(nll_laplace(3.0) - 6.0) < 1e-9
assert nll_gauss(3.0) < nll_gauss(2.0)
assert nll_laplace(2.0) < nll_laplace(3.0)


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


class OptProbDists(Scene):
    def construct(self):
        stars = make_starfield(90, seed=402)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Discrete Distributions in Motion (Binomial & Poisson)
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · PHÂN PHỐI XÁC SUẤT & HÀM MẤT MÁT", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Các Phân phối Thông dụng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Từ Phân phối đến Hàm mất mát", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Phân phối rời rạc: Nhị thức B(10, p) & Poisson(λ)", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Phân phối rời rạc cho dữ liệu đếm & phân loại:", GOLD, 23),
            ("• Nhị thức B(n, p): E[X] = np, Var = np(1−p)  (n = 10 phép thử)", CYAN, 21),
            ("• Poisson(λ): P(X=k) = λᵏe⁻λ / k!,  E[X] = Var(X) = λ", MINT, 21),
            ("• −log Bernoulli/Categorical ⇒ hàm mất mát Cross-Entropy lồi!", LAVENDER, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1), run_time=1.2)

        # Binomial B(10, p) bar chart sweeping p from 0.2 to 0.8
        p_tr = ValueTracker(0.2)
        base_y = -1.65

        def make_binom_bars():
            pv = p_tr.get_value()
            n = 10
            g = VGroup()
            g.add(Line([-2.4, base_y, 0], [2.4, base_y, 0], color=WHITE, stroke_opacity=0.45, stroke_width=2.0))
            for k in range(n + 1):
                prob = math.comb(n, k) * (pv ** k) * ((1.0 - pv) ** (n - k))
                h = max(0.03, prob * 7.8)
                x = -2.15 + k * 0.43
                bar = Rectangle(width=0.30, height=h, fill_color=CYAN, fill_opacity=0.78, stroke_color=WHITE, stroke_width=1.0)
                bar.move_to([x, base_y + h / 2.0, 0])
                g.add(bar)
                if k % 2 == 0:
                    g.add(Text(str(k), font=SANS, font_size=15, color=WHITE).move_to([x, base_y - 0.25, 0]))
            g.add(stage_text(f"Nhị thức B(10, p = {pv:.2f})  ·  E[X] = {10*pv:.1f}", CYAN, size=20).move_to([0, 2.95, 0]))
            return g

        bin_dyn = always_redraw(make_binom_bars)
        self.add(bin_dyn)
        self.play(p_tr.animate.set_value(0.8), run_time=11.0, rate_func=smooth)
        self.wait(3.0)
        self.remove(bin_dyn)

        # Poisson(lambda) bar chart sweeping lambda from 1.2 to 6.0
        lam_tr = ValueTracker(1.2)

        def make_pois_bars():
            lv = lam_tr.get_value()
            g = VGroup()
            g.add(Line([-2.4, base_y, 0], [2.4, base_y, 0], color=WHITE, stroke_opacity=0.45, stroke_width=2.0))
            for k in range(12):
                prob = (lv ** k) * math.exp(-lv) / math.factorial(k)
                h = max(0.03, prob * 7.8)
                x = -2.20 + k * 0.40
                bar = Rectangle(width=0.28, height=h, fill_color=MINT, fill_opacity=0.78, stroke_color=WHITE, stroke_width=1.0)
                bar.move_to([x, base_y + h / 2.0, 0])
                g.add(bar)
                if k % 2 == 0:
                    g.add(Text(str(k), font=SANS, font_size=15, color=WHITE).move_to([x, base_y - 0.25, 0]))
            g.add(stage_text(f"Poisson(λ = {lv:.1f})  ·  E[X] = Var(X) = {lv:.1f}", MINT, size=20).move_to([0, 2.95, 0]))
            return g

        pois_dyn = always_redraw(make_pois_bars)
        self.add(pois_dyn)
        self.play(lam_tr.animate.set_value(6.0), run_time=11.0, rate_func=smooth)
        self.wait(8.5)

        self.remove(pois_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Continuous PDFs (Gaussian vs Laplace) & Log-Concavity
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Gauss vs Laplace & Tính Log-Lõm (Log-Concavity)", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Mật độ p(x) ↔ Hàm mất mát âm log-hợp lý −log p(x):", GOLD, 22),
            ("• Gauss e^(−x²/2): đuôi nhẹ ⇒ phạt bình phương ℓ₂ (parabol trơn).", CYAN, 21),
            ("• Laplace ½e^(−|x|): đỉnh nhọn, đuôi dày ⇒ phạt ℓ₁ (hình chữ V).", PINK, 21),
            ("• Cả hai đều log-lõm ⇒ âm log-hợp lý là HÀM LỒI đẹp!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.3)

        # Top panel: PDFs p(x); Bottom panel: NLLs -log p(x) (convex!)
        xs = np.linspace(-3.2, 3.2, 120)
        def pt_pdf(x, y):
            return np.array([x * 0.72, 0.75 + y * 3.3, 0.0])

        def pt_nll(x, y):
            return np.array([x * 0.72, -1.95 + y * 0.36, 0.0])

        ax_p = Line(pt_pdf(-3.3, 0), pt_pdf(3.3, 0), color=WHITE, stroke_opacity=0.45, stroke_width=1.8)
        ax_n = Line(pt_nll(-3.3, 0), pt_nll(3.3, 0), color=WHITE, stroke_opacity=0.45, stroke_width=1.8)

        g_pdf = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt_pdf(x, math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)) for x in xs])
        l_pdf = VMobject(color=PINK, stroke_width=3.8).set_points_smoothly([pt_pdf(x, 0.5 * math.exp(-abs(x))) for x in xs])
        lbl_top = stage_text("Mật độ p(x): Gauss (xanh) vs Laplace (hồng)", SKY, size=19).move_to([0, 2.95, 0])

        g_nll = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt_nll(x, 0.5 * x * x) for x in xs])
        l_nll = VMobject(color=PINK, stroke_width=3.8).set_points_smoothly([pt_nll(x, abs(x)) for x in xs])
        lbl_bot = stage_text("−log p(x): ½x² (ℓ₂ lồi) vs |x| (ℓ₁ lồi)", GOLD, size=19).move_to([0, -0.05, 0])

        self.play(Create(ax_p), FadeIn(lbl_top), Create(g_pdf), Create(l_pdf), run_time=3.5)
        self.wait(4.5)
        self.play(Create(ax_n), FadeIn(lbl_bot), Create(g_nll), Create(l_nll), run_time=3.5)

        # Synchronized tracer x sweeping across both PDF and NLL
        x_tr = ValueTracker(-2.6)

        def make_pair_dot():
            xv = x_tr.get_value()
            g = VGroup()
            g.add(Dot(pt_pdf(xv, math.exp(-0.5 * xv * xv) / math.sqrt(2 * math.pi)), radius=0.085, color=CYAN))
            g.add(Dot(pt_pdf(xv, 0.5 * math.exp(-abs(xv))), radius=0.085, color=PINK))
            g.add(Dot(pt_nll(xv, 0.5 * xv * xv), radius=0.085, color=CYAN))
            g.add(Dot(pt_nll(xv, abs(xv)), radius=0.085, color=PINK))
            g.add(DashedLine(pt_pdf(xv, 0.55), pt_nll(xv, 0), color=GOLD, stroke_width=1.6, stroke_opacity=0.45))
            return g

        pair_dyn = always_redraw(make_pair_dot)
        self.add(pair_dyn)
        self.play(x_tr.animate.set_value(2.6), run_time=12.0, rate_func=smooth)
        self.wait(11.5)

        self.remove(pair_dyn)
        self.play(FadeOut(Group(cap2, card2, ax_p, ax_n, g_pdf, l_pdf, lbl_top, g_nll, l_nll, lbl_bot)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Worked Example on x = {1, 2, 6} — Gauss (μ̂=3) vs Laplace (μ̂=2)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Ví dụ x = {1, 2, 6}: ℓ₂ (Gauss) vs ℓ₁ (Laplace)", color=PINK, size=24, y=4.05)
        card3 = badge_box([
            ("Dữ liệu bài học:  x₁ = 1,  x₂ = 2,  x₃ = 6  (ngoại lai!)", GOLD, 22),
            ("• NLL Gauss (ℓ₂): ½∑(xᵢ−μ)² ⇒ min tại μ̂ = 3 (bị kéo bởi 6!)", CYAN, 21),
            ("• NLL Laplace (ℓ₁): ∑|xᵢ−μ| ⇒ tại μ=2 bằng 5 < tại μ=3 bằng 6!", PINK, 21),
            ("• Đổi giả thiết nhiễu ⇒ đổi bài toán từ ℓ₂ (trung bình) sang ℓ₁ (trung vị)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Plot mu in [0, 6.5], NLL in [0, 18]
        def pt_m(mu, val):
            return np.array([-2.25 + (mu / 6.5) * 4.5, -1.75 + (val / 18.0) * 3.85, 0.0])

        ax_m = Arrow(pt_m(-0.2, 0), pt_m(6.6, 0), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        lbl_m = Text("μ", font=SANS, font_size=20, color=WHITE).next_to(ax_m.get_end(), DOWN, buff=0.10)
        m_ticks = VGroup()
        for v in (1, 2, 3, 4, 5, 6):
            p = pt_m(v, 0)
            m_ticks.add(Line(p + DOWN * 0.07, p + UP * 0.07, color=WHITE, stroke_opacity=0.5))
            m_ticks.add(Text(str(v), font=SANS, font_size=16, color=GOLD if v in (1, 2, 6) else WHITE).next_to(p, DOWN, buff=0.14))
        # Highlight data points 1, 2, 6 on x-axis
        data_dots = VGroup(*[Dot(pt_m(xv, 0), radius=0.095, color=GOLD) for xv in DATA_X])

        mus = np.linspace(0.0, 6.2, 120)
        c_gauss = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt_m(m, min(17.5, nll_gauss(m))) for m in mus])
        c_lap = VMobject(color=PINK, stroke_width=3.8).set_points_as_corners([pt_m(m, min(17.5, nll_laplace(m))) for m in mus])

        self.play(Create(ax_m), FadeIn(lbl_m), FadeIn(m_ticks), FadeIn(data_dots), Create(c_gauss), Create(c_lap), run_time=2.8)

        mu_tr = ValueTracker(0.4)

        def make_mu_probe():
            mv = mu_tr.get_value()
            vg = nll_gauss(mv)
            vl = nll_laplace(mv)
            g = VGroup()
            g.add(DashedLine(pt_m(mv, 0), pt_m(mv, 17.5), color=WHITE, stroke_opacity=0.35, stroke_width=1.6))
            g.add(Dot(pt_m(mv, min(17.5, vg)), radius=0.095, color=CYAN))
            g.add(Dot(pt_m(mv, min(17.5, vl)), radius=0.095, color=PINK))
            st = f"μ = {mv:.2f}  ·  NLL_Gauss = {vg:.2f}  |  NLL_Lap = {vl:.2f}"
            g.add(stage_text(st, GOLD, size=19).move_to([0, 2.95, 0]))
            return g

        mu_dyn = always_redraw(make_mu_probe)
        self.add(mu_dyn)
        self.play(mu_tr.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        mark_lap = VGroup(
            Circle(radius=0.18, color=PINK, stroke_width=3.2).move_to(pt_m(2.0, nll_laplace(2.0))),
            Text("μ̂_Lap = 2 (NLL=5)", font=SANS, font_size=16, color=PINK).next_to(pt_m(2.0, nll_laplace(2.0)), DOWN, buff=0.26).shift(RIGHT * 0.35),
        )
        self.play(FadeIn(mark_lap), run_time=1.2)
        self.wait(4.0)

        self.play(mu_tr.animate.set_value(3.0), run_time=5.0, rate_func=smooth)
        mark_gau = VGroup(
            Circle(radius=0.18, color=CYAN, stroke_width=3.2).move_to(pt_m(3.0, nll_gauss(3.0))),
            Text("μ̂_Gauss = 3", font=SANS, font_size=16, color=CYAN).next_to(pt_m(3.0, nll_gauss(3.0)), UP, buff=0.28).shift(RIGHT * 0.35),
        )
        self.play(FadeIn(mark_gau), run_time=1.2)
        self.wait(5.0)
        self.play(mu_tr.animate.set_value(5.2), run_time=5.5, rate_func=smooth)
        self.play(mu_tr.animate.set_value(2.0), run_time=4.5, rate_func=smooth)
        self.wait(8.5)

        self.remove(mu_dyn)
        self.play(FadeOut(Group(cap3, card3, ax_m, lbl_m, m_ticks, data_dots, c_gauss, c_lap, mark_lap, mark_gau)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Multivariate Normal N(0, Σ) & Correlation Ellipsoids
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Phân phối chuẩn đa biến N(μ, Σ) & Ellipsoid lồi", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Mật độ:  f(x) ∝ exp(−½ (x−μ)ᵀ Σ⁻¹ (x−μ))   với Σ ≻ 0", GOLD, 22),
            ("• Đường đồng mức là các ELLIPSOID lồi trong ℝᵈ!", CYAN, 21),
            ("• Tương quan ρ xoay trục chính; det(Σ) = 1 − ρ² > 0.", MINT, 21),
            ("• Điều chuẩn: Tiên nghiệm Gauss ↔ L₂ (Ridge) | Laplace ↔ L₁ (Lasso)!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.3)

        orig = np.array([0.0, 0.25, 0.0])
        ths = np.linspace(0, 2 * math.pi, 90)
        rho_tr = ValueTracker(-0.8)

        def make_mvn():
            rho = rho_tr.get_value()
            S = np.array([[1.0, rho], [rho, 1.0]])
            evals, evecs = np.linalg.eigh(S)
            g = VGroup()
            for r_lv, op in ((0.65, 0.85), (1.15, 0.60), (1.65, 0.35)):
                y0 = r_lv * math.sqrt(evals[0]) * np.cos(ths)
                y1 = r_lv * math.sqrt(evals[1]) * np.sin(ths)
                xy = (evecs @ np.stack([y0, y1], axis=0)).T
                pts = [orig + np.array([q[0] * 1.1, q[1] * 1.1, 0]) for q in xy]
                col = MINT if abs(rho) < 0.08 else (CYAN if rho > 0 else CORAL)
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=op).set_points_smoothly(pts))
            g.add(Dot(orig, radius=0.08, color=GOLD))
            det_s = 1.0 - rho * rho
            st = f"ρ = {rho:+.2f}   |   det(Σ) = 1 − ρ² = {det_s:.2f}"
            g.add(stage_text(st, GOLD, size=20).move_to([0, 2.95, 0]))
            return g

        mvn_dyn = always_redraw(make_mvn)
        self.add(mvn_dyn)
        self.play(rho_tr.animate.set_value(0.0), run_time=7.5, rate_func=smooth)
        self.wait(3.5)
        self.play(rho_tr.animate.set_value(0.8), run_time=8.0, rate_func=smooth)
        self.wait(4.5)
        self.play(rho_tr.animate.set_value(-0.65), run_time=6.5, rate_func=smooth)
        self.wait(7.5)

        self.remove(mvn_dyn)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Phân phối xác suất & Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Bernoulli/Categorical ⇒ hàm mất mát Cross-Entropy lồi.", CYAN, 22),
            ("2. Gauss (ℓ₂) cho trung bình μ̂=3; Laplace (ℓ₁) cho trung vị μ̂=2.", PINK, 22),
            ("3. Phân phối log-lõm tự động tạo ra bài toán tối ưu hóa LỒI!", MINT, 22),
            ("4. Chuẩn đa biến N(μ, Σ) tạo đường mức ellipsoid & điều chuẩn L₂.", GOLD, 21),
            ("• Bài học 00-04-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
