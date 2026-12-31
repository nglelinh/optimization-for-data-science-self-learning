"""Manim 3D-neon reel (>= 3 min): Modern Convex Sets Applications (Softmax Simplex, DRO, Fairness).
Lesson: 02-07 Applications and recent developments (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-07 ──────────────────────────────────
# Softmax on logits z = (2, 1, 0) with temperature tau
Z_LOGITS = np.array([2.0, 1.0, 0.0])


def softmax_tau(tau):
    s = Z_LOGITS / tau
    s = s - np.max(s)
    e = np.exp(s)
    return e / np.sum(e)


P_TAU1 = softmax_tau(1.0)
P_TAU05 = softmax_tau(0.5)
assert np.allclose(P_TAU1, np.array([0.66524096, 0.24472847, 0.09003057]), atol=1e-4)
assert np.allclose(P_TAU05, np.array([0.86681333, 0.11731043, 0.01587624]), atol=1e-4)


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


class OptCh02Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=270)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · ỨNG DỤNG AI & HỌC MÁY 2022–2026", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tập lồi trong AI hiện đại", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Softmax Δ₃ · Wasserstein DRO · Công bằng", size=32, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~46s): Probability Simplex Δ₃ & Softmax Temperature τ (Exact Example!)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Đơn hình xác suất Δ₃ & Nhiệt độ Softmax τ (Ví dụ bài học)", color=CYAN, size=22, y=4.05)
        card1 = badge_box([
            ("Logit 3 lớp z = (2, 1, 0)ᵀ chiếu qua Softmax pᵢ(τ) ∝ exp(zᵢ / τ) ∈ Δ₃:", GOLD, 20),
            ("• τ = 1.0 (chuẩn): p(1) ≈ (0.665, 0.245, 0.090) ∈ int(Δ₃).", CYAN, 20),
            ("• τ = 0.5 (hạ nhiệt): p(0.5) ≈ (0.867, 0.117, 0.016) tiến sát đỉnh e₁!", PINK, 20),
            ("• τ → 0⁺: đỉnh argmax (1,0,0)  |  τ → ∞: trọng tâm (1/3, 1/3, 1/3)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Equilateral triangle representing Δ_3 inside stage (top half of stage)
        v1 = orig + np.array([0.0, 1.85, 0.0])       # e1 = (1, 0, 0)
        v2 = orig + np.array([-1.75, -0.85, 0.0])    # e2 = (0, 1, 0)
        v3 = orig + np.array([1.75, -0.85, 0.0])     # e3 = (0, 0, 1)
        ctr_tri = (v1 + v2 + v3) / 3.0

        tri = Polygon(v1, v2, v3, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.6)
        l_v1 = Text("e₁ (1,0,0)", font=SANS, font_size=18, color=GOLD).next_to(v1, UP, buff=0.12)
        l_v2 = Text("e₂ (0,1,0)", font=SANS, font_size=18, color=SKY).next_to(v2, DL, buff=0.08)
        l_v3 = Text("e₃ (0,0,1)", font=SANS, font_size=18, color=PINK).next_to(v3, DR, buff=0.08)
        d_ctr = Dot(ctr_tri, radius=0.07, color=WHITE).set_opacity(0.6)
        l_ctr = Text("(1/3,1/3,1/3)", font=SANS, font_size=15, color=WHITE).next_to(d_ctr, DOWN, buff=0.1)

        # Precompute trajectory curve on Δ_3 for tau in [0.12, 6.0]
        taus_curve = np.geomspace(0.12, 6.0, 60)
        traj_pts = []
        for tv in taus_curve:
            pv = softmax_tau(tv)
            traj_pts.append(pv[0] * v1 + pv[1] * v2 + pv[2] * v3)
        traj = VMobject(color=GOLD, stroke_width=2.8, stroke_opacity=0.65).set_points_smoothly(traj_pts)

        self.play(Create(tri), FadeIn(l_v1), FadeIn(l_v2), FadeIn(l_v3), FadeIn(d_ctr), FadeIn(l_ctr), Create(traj), run_time=2.5)

        # Sweep log(tau) smoothly: tau = 5.0 -> 1.0 -> 0.5 -> 0.14 -> 1.0
        tau_tr = ValueTracker(5.0)

        def make_softmax_state():
            tv = tau_tr.get_value()
            pv = softmax_tau(tv)
            pos = pv[0] * v1 + pv[1] * v2 + pv[2] * v3
            dot_p = Dot(pos, radius=0.12, color=GOLD)
            ring = Circle(radius=0.22, color=PINK, stroke_width=3.0).move_to(pos)
            # 3 mini live probability bars at the bottom of stage (y = -1.85)
            bars = VGroup()
            xs_b = [-1.6, 0.0, 1.6]
            cols_b = [GOLD, SKY, PINK]
            for i in range(3):
                bw = max(0.05, pv[i] * 1.15)
                bg_b = Rectangle(width=1.2, height=0.22, color=WHITE, stroke_opacity=0.25, stroke_width=1.2).move_to([xs_b[i], -1.85, 0])
                fg_b = Rectangle(width=bw, height=0.20, fill_color=cols_b[i], fill_opacity=0.85, stroke_width=0)
                fg_b.move_to(bg_b.get_center()).align_to(bg_b, LEFT)
                lb = Text(f"p{i+1}={pv[i]:.3f}", font=SANS, font_size=16, color=cols_b[i]).next_to(bg_b, DOWN, buff=0.10)
                bars.add(bg_b, fg_b, lb)
            hdr = Text(f"τ = {tv:.2f}  ⇒  p(τ) = ({pv[0]:.3f}, {pv[1]:.3f}, {pv[2]:.3f})",
                       font=SANS, font_size=20, color=GOLD).move_to([0, 2.85, 0])
            return VGroup(ring, dot_p, bars, hdr)

        sm_dyn = always_redraw(make_softmax_state)
        self.add(sm_dyn)
        self.wait(1.5)
        self.play(tau_tr.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        self.wait(3.5)
        self.play(tau_tr.animate.set_value(0.5), run_time=7.0, rate_func=smooth)
        self.wait(3.5)
        self.play(tau_tr.animate.set_value(0.14), run_time=7.0, rate_func=smooth)
        self.wait(2.5)
        self.play(tau_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(1.0)

        self.remove(sm_dyn)
        self.play(FadeOut(Group(cap1, card1, tri, l_v1, l_v2, l_v3, d_ctr, l_ctr, traj)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Neural Collapse (Simplex ETF on the Unit Sphere)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Neural Collapse: Hội tụ về khung đơn hình đều góc (ETF)", color=LAVENDER, size=22, y=4.05)
        card2 = badge_box([
            ("Papyan, Han & Donoho (PNAS 2020) · Zhu et al. (NeurIPS 2021):", GOLD, 20),
            ("• Cuối quá trình huấn luyện sâu, trung bình các lớp tách xa tối đa.", WHITE, 20),
            ("• Chúng hội tụ về Simplex ETF: các vector đều góc 120° trên mặt cầu!", LAVENDER, 20),
            ("• Mọi cấu hình ETF đều là cực tiểu toàn cục của hàm mất mát CE!", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        circ_etf = Circle(radius=1.85, color=WHITE, stroke_opacity=0.35, stroke_width=2.2).move_to(orig)
        self.play(Create(circ_etf), run_time=1.4)

        # Animate 3 class-mean vectors evolving from clustered random angles -> exact 120° ETF!
        etf_tr = ValueTracker(0.0)
        init_angs = [math.radians(35.0), math.radians(78.0), math.radians(155.0)]
        targ_angs = [math.radians(90.0), math.radians(210.0), math.radians(330.0)]
        cols_etf = [CYAN, GOLD, PINK]

        def make_etf():
            s = etf_tr.get_value()  # 0..1
            # Add slow global rotation after settling
            spin = 0.45 * max(0.0, s - 1.0)
            f = min(1.0, s)
            g = VGroup()
            tips = []
            angs = []
            for i in range(3):
                a = (1.0 - f) * init_angs[i] + f * targ_angs[i] + spin
                angs.append(a)
                tip = orig + np.array([1.85 * math.cos(a), 1.85 * math.sin(a), 0])
                tips.append(tip)
                g.add(Arrow(orig, tip, buff=0, color=cols_etf[i], stroke_width=5.2))
                g.add(Dot(tip, radius=0.10, color=cols_etf[i]))
            g.add(Polygon(*tips, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.16, stroke_width=2.6))
            d12 = math.degrees((angs[1] - angs[0]) % (2 * math.pi))
            d23 = math.degrees((angs[2] - angs[1]) % (2 * math.pi))
            d31 = 360.0 - d12 - d23
            st = "Simplex ETF đạt chuẩn: 120° · 120° · 120° ✓" if f > 0.96 else f"Đang huấn luyện... Góc: {d12:.0f}° · {d23:.0f}° · {d31:.0f}°"
            g.add(Text(st, font=SANS, font_size=20, color=MINT if f > 0.96 else GOLD).move_to([0, 2.85, 0]))
            return g

        etf_dyn = always_redraw(make_etf)
        self.add(etf_dyn)
        self.wait(1.5)
        self.play(etf_tr.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.play(etf_tr.animate.set_value(3.0), run_time=15.0, rate_func=linear)
        self.wait(3.0)

        self.remove(etf_dyn)
        self.play(FadeOut(Group(cap2, card2, circ_etf)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Wasserstein Ball B_ε(P̂) for Distributionally Robust Opt (DRO)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Quả cầu Wasserstein B_ε(P̂) trong Tối ưu bền vững (DRO)", color=GOLD, size=22, y=4.05)
        card3 = badge_box([
            ("Gao & Kleywegt (2023) · Kuhn et al. (Acta Numerica 2025):", GOLD, 20),
            ("• Phân phối thực nghiệm P̂ có thể lệch so với phân phối thực Q.", WHITE, 20),
            ("• Quả cầu Wasserstein B_ε(P̂) = {Q : W_p(Q, P̂) ≤ ε} là TẬP LỒI!", CYAN, 20),
            ("• Tối ưu trường hợp xấu nhất Q* ∈ B_ε(P̂) quy về bài toán lồi!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Top: convex Wasserstein ball growing with radius epsilon; Bottom: discrete mass transport P_hat -> Q*
        ball_ctr = orig + np.array([0.0, 0.85, 0.0])
        eps_tr = ValueTracker(0.15)

        def make_dro_visual():
            eps = eps_tr.get_value()  # 0.15 .. 1.35
            ball = Circle(radius=eps, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=3.6).move_to(ball_ctr)
            d_phat = Dot(ball_ctr, radius=0.09, color=WHITE)
            l_phat = Text("P̂", font=SANS, font_size=20, color=WHITE).next_to(d_phat, DL, buff=0.08)
            # Worst-case distribution Q* on boundary of B_eps(P_hat)
            q_pos = ball_ctr + np.array([eps * 0.85, eps * 0.52, 0])
            d_q = Dot(q_pos, radius=0.11, color=CORAL)
            l_q = Text("Q* (xấu nhất)", font=SANS, font_size=18, color=CORAL).next_to(d_q, UR, buff=0.06)
            arr_w = Arrow(ball_ctr, q_pos, buff=0.06, color=GOLD, stroke_width=3.5)

            # Bottom mass transport bars (3 bins shifting mass rightward proportional to eps)
            shift = min(0.28, (eps - 0.15) * 0.22)
            p_masses = [0.45, 0.35, 0.20]
            q_masses = [0.45 - shift, 0.35, 0.20 + shift]
            bars_g = VGroup()
            xs = [-1.5, 0.0, 1.5]
            base_y = -2.05
            for i in range(3):
                h_p = p_masses[i] * 2.0
                h_q = q_masses[i] * 2.0
                bp = Rectangle(width=0.45, height=h_p, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.0)
                bp.move_to([xs[i] - 0.26, base_y + h_p / 2.0, 0])
                bq = Rectangle(width=0.45, height=h_q, color=CORAL, fill_color=CORAL, fill_opacity=0.55, stroke_width=2.2)
                bq.move_to([xs[i] + 0.26, base_y + h_q / 2.0, 0])
                bars_g.add(bp, bq)
            hdr = Text(f"Bán kính bền vững ε = {eps:.2f}  |  W_p(Q*, P̂) ≤ ε",
                       font=SANS, font_size=20, color=GOLD).move_to([0, 2.85, 0])
            return VGroup(ball, arr_w, d_phat, l_phat, d_q, l_q, bars_g, hdr)

        dro_dyn = always_redraw(make_dro_visual)
        self.add(dro_dyn)
        self.play(eps_tr.animate.set_value(1.30), run_time=14.0, rate_func=smooth)
        self.wait(3.5)
        self.play(eps_tr.animate.set_value(0.45), run_time=9.0, rate_func=smooth)
        self.play(eps_tr.animate.set_value(1.15), run_time=9.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(dro_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Fairness Polytope & Separating Hyperplane Certificate
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Polytope công bằng (Fairlearn) & Chứng chỉ vô nghiệm", color=MINT, size=22, y=4.05)
        card4 = badge_box([
            ("Ràng buộc ngang bằng nhân khẩu học |P(ŷ=1|A=0) − P(ŷ=1|A=1)| ≤ ε:", GOLD, 20),
            ("• Hai bất đẳng thức tuyến tính cắt hình vuông [0,1]² thành ĐA DIỆN LỒI!", MINT, 20),
            ("• Nghiệm ứng viên x₀ nằm ngoài polytope ⇒ Siêu phẳng tách chứng nhận!", CORAL, 20),
            ("• Công thức chung: C = Δⁿ⁻¹ ∩ {x : Fx ≤ g} (giao các tập lồi)!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Map [0, 1]^2 to stage square
        def pt_f(u, v):
            return orig + np.array([-1.65 + u * 3.3, -1.65 + v * 3.3, 0.0])

        box_f = Polygon(pt_f(0, 0), pt_f(1, 0), pt_f(1, 1), pt_f(0, 1),
                        color=WHITE, stroke_opacity=0.45, stroke_width=2.4)
        l_u = Text("P(ŷ=1 | Nhóm A)", font=SANS, font_size=18, color=WHITE).move_to(pt_f(0.5, -0.14))
        l_v = Text("Nhóm B", font=SANS, font_size=18, color=WHITE).move_to(pt_f(-0.18, 0.5))
        self.play(Create(box_f), FadeIn(l_u), FadeIn(l_v), run_time=1.6)

        # Sweep fairness tolerance eps from 0.55 down to 0.12 (tightening the diagonal band!)
        feps_tr = ValueTracker(0.55)
        cand_pt = pt_f(0.82, 0.25)  # unfair classifier outside band when eps < 0.57!

        def make_fair_band():
            e = feps_tr.get_value()
            # Band |u - v| <= e inside [0, 1]^2 -> 6-vertex hexagon
            verts = [
                pt_f(0, 0), pt_f(e, 0), pt_f(1, 1 - e),
                pt_f(1, 1), pt_f(1 - e, 1), pt_f(0, e),
            ]
            band = Polygon(*verts, color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=3.6)
            # Lower boundary line u - v = e acts as separating hyperplane from cand_pt (0.82, 0.25)!
            sep_ln = Line(pt_f(e, 0), pt_f(1, 1 - e), color=GOLD, stroke_width=4.6)
            d_cand = Dot(cand_pt, radius=0.11, color=CORAL)
            l_cand = Text("x₀ (Không công bằng ✗)", font=SANS, font_size=17, color=CORAL).next_to(d_cand, UP, buff=0.10)
            hdr = Text(f"Ngưỡng công bằng ε = {e:.2f}  ⇒  Polytope thu hẹp!",
                       font=SANS, font_size=20, color=MINT).move_to([0, 2.85, 0])
            return VGroup(band, sep_ln, d_cand, l_cand, hdr)

        fb_dyn = always_redraw(make_fair_band)
        self.add(fb_dyn)
        self.play(feps_tr.animate.set_value(0.14), run_time=14.0, rate_func=smooth)
        self.wait(3.5)
        self.play(feps_tr.animate.set_value(0.35), run_time=8.5, rate_func=smooth)
        self.play(feps_tr.animate.set_value(0.18), run_time=6.0, rate_func=smooth)
        self.wait(2.0)

        self.remove(fb_dyn)
        self.play(FadeOut(Group(cap4, card4, box_f, l_u, l_v)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Ba miền lồi dẫn dắt AI 2022–2026", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Đơn hình xác suất Δⁿ⁻¹: miền đầu ra Softmax, Attention & Neural Collapse.", CYAN, 20),
            ("2. Quả cầu Wasserstein B_ε(P̂): tập bất định lồi cho Tối ưu bền vững DRO.", GOLD, 20),
            ("3. Polytope công bằng: giao của đơn hình và bất đẳng thức tuyến tính Fx ≤ g.", MINT, 20),
            ("4. Công thức cốt lõi: C = Δⁿ⁻¹ ∩ {x : Fx ≤ g} hoặc B_ε(P̂) (đều lồi!).", PINK, 20),
            ("• Bài học 02-07 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
