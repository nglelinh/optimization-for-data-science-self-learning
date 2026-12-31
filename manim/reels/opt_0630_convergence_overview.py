"""Manim 3D-neon reel (>= 3 min): Lesson 06-03 — Convergence Analysis Overview.
Lesson: 06-03 Convergence Analysis (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03 ───────────────────────────────────
# L = 10, ||x0 - x*|| = 1, f(x0) - f* = 5
# 1. Convex + L-smooth: k ≈ L*||x0-x*||^2 / (2*eps) = 5 / eps
#    eps = 1e-2 -> 500; eps = 1e-4 -> 50,000; eps = 1e-6 -> 5,000,000
assert 5.0 / 1e-2 == 500.0
assert 5.0 / 1e-4 == 50000.0
assert 5.0 / 1e-6 == 5000000.0
# 2. Strongly convex m = 1, kappa = 10: k ≈ kappa * ln(5 / eps)
#    eps = 1e-2 -> ~62; eps = 1e-4 -> ~108; eps = 1e-6 -> ~154
assert round(10.0 * math.log(5.0 / 1e-2)) == 62
assert round(10.0 * math.log(5.0 / 1e-4)) == 108
assert round(10.0 * math.log(5.0 / 1e-6)) == 154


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


class OptConvOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=630)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-03 · PHÂN TÍCH HỘI TỤ", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tốc Độ Hội Tụ: O(1/k) vs O(cᵏ)", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("5.000.000 bước hay chỉ 154 bước cho sai số 10⁻⁶?", size=25, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Plot coordinates: k in [1, 50], error in [0, 5.2]
        def pt_k(k, err):
            px = -2.45 + (k - 1.0) / 49.0 * 4.90
            py = -1.65 + err * 0.72
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt_k(1, 0), pt_k(51, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt_k(1, -0.2), pt_k(1, 5.3), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lk = Text("k (vòng lặp)", font=SANS, font_size=16, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        le = Text("f(x⁽ᵏ⁾)−f*", font=SANS, font_size=16, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)
        axes_k = VGroup(ax_x, ax_y, lk, le)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Đua tốc độ O(1/k) vs O(c^k) với c = 0.9 (κ = 10)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Tầng 2 vs Tầng 3 · Lồi trơn O(1/k) vs Lồi mạnh O(0.9ᵏ)", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Với L = 10, ‖x⁽⁰⁾ − x*‖ = 1, f(x⁽⁰⁾) − f* = 5 (κ = 10 ⇒ c = 0.9):", GOLD, 20),
            ("• Lồi & L-trơn:  cận sai số giảm chậm như 5 / k  (đuôi dài!).", CORAL, 20),
            ("• Lồi mạnh (m=1):  sai số co lũy thừa 5 · (0.9)ᵏ  (tụt về 0 rất nhanh!).", MINT, 20),
            ("• Tại k = 45:  O(1/k) ≈ 0.111   vs   5·(0.9)⁴⁵ ≈ 0.044.", CYAN, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(axes_k), FadeIn(card1), run_time=2.2,
        )

        k_tr = ValueTracker(2.0)

        def make_race():
            kv = k_tr.get_value()
            ks = np.linspace(1.0, kv, 36)
            p_sub = [pt_k(k, min(5.0, 5.0 / k)) for k in ks]
            p_str = [pt_k(k, 5.0 * (0.9 ** k)) for k in ks]
            c_sub = VMobject(color=CORAL, stroke_width=3.6).set_points_smoothly(p_sub)
            c_str = VMobject(color=MINT, stroke_width=3.8).set_points_smoothly(p_str)
            d_sub = Dot(p_sub[-1], radius=0.095, color=CORAL)
            d_str = Dot(p_str[-1], radius=0.095, color=MINT)
            e1 = 5.0 / kv
            e2 = 5.0 * (0.9 ** kv)
            read = fit_readout(f"k = {kv:.0f}  ·  5/k = {e1:.3f} (cam)  vs  5·0.9ᵏ = {e2:.3f} (lục)", GOLD)
            return VGroup(c_sub, c_str, d_sub, d_str, read)

        race_obj = always_redraw(make_race)
        self.add(race_obj)
        self.play(k_tr.animate.set_value(50.0), run_time=18.0, rate_func=linear)
        self.wait(3.5)
        self.play(k_tr.animate.set_value(12.0), run_time=8.5, rate_func=smooth)
        self.play(k_tr.animate.set_value(50.0), run_time=8.8, rate_func=smooth)
        self.remove(race_obj)
        self.play(FadeOut(Group(cap1, card1, axes_k)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Cuộc đua số vòng lặp khi ε: 10^-2 → 10^-4 → 10^-6
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Ví dụ bài học · Muốn sai số ε = 10⁻⁶ cần bao nhiêu bước?", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("So sánh số vòng lặp khi thu nhỏ ε từ 10⁻² → 10⁻⁴ → 10⁻⁶:", GOLD, 20),
            ("• Chỉ L-trơn O(1/ε):   500  →  50.000  →  5.000.000 bước!", CORAL, 20),
            ("• Lồi mạnh O(log(1/ε)):  62   →   108   →   154 bước!", MINT, 20),
            ("• Thêm 2 chữ số chính xác: L-trơn tốn gấp 100×; Lồi mạnh chỉ +46 bước!", CYAN, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Log10 bar chart inside stage: log10(k) from 0 to 7
        exp_tr = ValueTracker(2.0)  # epsilon = 10^(-exp) from 2 to 6

        def make_bar_race():
            ex = exp_tr.get_value()
            eps = 10.0 ** (-ex)
            k_conv = 5.0 / eps
            k_str = 10.0 * math.log(5.0 / eps)
            h_c = min(4.2, math.log10(k_conv) * 0.60)
            h_s = min(4.2, math.log10(max(1.0, k_str)) * 0.60)
            b_conv = Rectangle(width=1.45, height=max(0.15, h_c), fill_color=CORAL, fill_opacity=0.80, stroke_color=CORAL, stroke_width=2.5)
            b_conv.move_to([-1.25, -1.60 + max(0.15, h_c) / 2.0, 0])
            b_str = Rectangle(width=1.45, height=max(0.15, h_s), fill_color=MINT, fill_opacity=0.85, stroke_color=MINT, stroke_width=2.5)
            b_str.move_to([1.25, -1.60 + max(0.15, h_s) / 2.0, 0])
            lbl_c = Text(f"O(1/ε)\n{int(round(k_conv)):,}", font=SANS, font_size=18, color=CORAL).next_to(b_conv, UP, buff=0.12)
            lbl_s = Text(f"O(log 1/ε)\n{int(round(k_str))}", font=SANS, font_size=18, color=MINT).next_to(b_str, UP, buff=0.12)
            read = fit_readout(f"Độ chính xác ε = 10^(−{ex:.1f})  ·  Tỷ lệ: {k_conv/k_str:,.0f}×", GOLD)
            return VGroup(b_conv, b_str, lbl_c, lbl_s, read)

        bar_obj = always_redraw(make_bar_race)
        self.add(bar_obj)
        self.play(exp_tr.animate.set_value(4.0), run_time=10.0, rate_func=smooth)
        self.wait(3.0)
        self.play(exp_tr.animate.set_value(6.0), run_time=11.0, rate_func=smooth)
        self.wait(4.5)
        self.play(exp_tr.animate.set_value(2.0), run_time=5.5, rate_func=smooth)
        self.play(exp_tr.animate.set_value(6.0), run_time=5.5, rate_func=smooth)
        self.remove(bar_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Bốn tầng lý thuyết & Ngưỡng Nesterov Ω(1/k²)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Tầng 4 · Giới hạn lý thuyết Ω(1/k²) & Tăng tốc Nesterov", color=LAVENDER, size=22, y=4.08)
        card3 = badge_box([
            ("Chuỗi suy luận 4 tầng của Mục 06-03:", GOLD, 20),
            ("1. Cận trên bậc hai (L-trơn) → Bổ đề Giảm f(x⁺) ≤ f(x) − (t/2)‖g‖².", CYAN, 19),
            ("2. Tổng lồng nhau (Lyapunov) → Tốc độ O(1/k) cho hàm lồi trơn.", MINT, 19),
            ("3. Bất đẳng thức PL (Lồi mạnh) → Nhảy vọt lên O(cᵏ) siêu tốc.", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(axes_k), run_time=1.4)

        k3_tr = ValueTracker(2.0)

        def make_nesterov():
            kv = k3_tr.get_value()
            ks = np.linspace(1.0, kv, 36)
            p_gd = [pt_k(k, min(5.0, 5.0 / k)) for k in ks]
            p_nes = [pt_k(k, min(5.0, 5.0 / (k * k))) for k in ks]
            p_sc = [pt_k(k, 5.0 * (0.9 ** k)) for k in ks]
            c_gd = VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly(p_gd)
            c_nes = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(p_nes)
            c_sc = VMobject(color=MINT, stroke_width=3.2).set_points_smoothly(p_sc)
            d_gd = Dot(p_gd[-1], radius=0.085, color=CORAL)
            d_nes = Dot(p_nes[-1], radius=0.095, color=GOLD)
            d_sc = Dot(p_sc[-1], radius=0.085, color=MINT)
            read = fit_readout(f"k={kv:.0f} · GD O(1/k)={5/kv:.3f} · Nesterov O(1/k²)={5/(kv*kv):.4f}", GOLD)
            return VGroup(c_gd, c_nes, c_sc, d_gd, d_nes, d_sc, read)

        nes_obj = always_redraw(make_nesterov)
        self.add(nes_obj)
        self.play(k3_tr.animate.set_value(50.0), run_time=18.0, rate_func=linear)
        self.wait(4.0)
        self.play(k3_tr.animate.set_value(10.0), run_time=8.5, rate_func=smooth)
        self.play(k3_tr.animate.set_value(50.0), run_time=8.5, rate_func=smooth)
        self.remove(nes_obj)
        self.play(FadeOut(Group(cap3, card3, axes_k)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon — Cộng Ridge (λ/2)‖x‖² nâng đáy phẳng thành lồi mạnh
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Điều chuẩn Ridge biến đáy phẳng thành lồi mạnh!", color=MINT, size=22, y=4.08)
        card4 = badge_box([
            ("Tại sao Ridge Regression chạy nhanh gấp hàng vạn lần?", GOLD, 21),
            ("• Cộng (λ/2)‖x‖₂² nâng độ cong đáy lên m ≥ λ > 0.", CYAN, 20),
            ("• Bài toán 5.000.000 bước rút gọn xuống còn 154 bước!", MINT, 20),
            ("• Cũng đúng cho hàm không lồi thỏa điều kiện Polyak–Łojasiewicz.", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)

        def make_3d_ridge():
            az = az_tr.get_value()
            lam = 0.15 + 0.85 * (0.5 - 0.5 * math.cos(az * 0.5))
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for r, col in zip((0.65, 1.25, 1.85), (MINT, CYAN, LAVENDER)):
                z_val = 0.22 * (r ** 4) + 0.35 * lam * (r ** 2) - 1.0
                pts3 = np.column_stack([r * np.cos(th_c), 0.72 * r * np.sin(th_c), np.full_like(th_c, min(1.2, z_val))])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.0, stroke_opacity=0.82).set_points_smoothly(pts2))
            return g

        r3d = always_redraw(make_3d_ridge)
        self.add(r3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(2.6)
        self.remove(r3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt 4 tầng · Phân tích Hội tụ 06-03", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• L-trơn (t ≤ 1/L):  f(x⁽ᵏ⁾) − f* ≤ ‖x⁽⁰⁾ − x*‖² / (2tk)  ⇒  O(1/k).", CYAN, 19),
            ("• Lồi mạnh (m > 0):  f(x⁽ᵏ⁾) − f* ≤ (1 − m/L)ᵏ (f(x⁽⁰⁾) − f*)  ⇒  O(cᵏ).", GOLD, 19),
            ("• Ví dụ L=10, ε=10⁻⁶:  5.000.000 bước (O(1/ε))  vs  154 bước (O(log 1/ε)).", MINT, 19),
            ("• Ngưỡng Nesterov:  Ω(1/k²) cho mọi phương pháp bậc nhất lồi trơn.", LAVENDER, 19),
            ("• Bài học 06-03 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
