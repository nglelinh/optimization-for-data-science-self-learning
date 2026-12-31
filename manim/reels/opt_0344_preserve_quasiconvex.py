"""Manim 3D-neon reel (>= 3 min): Operations Preserving Quasiconvexity & Bisection.
Lesson: 03-04-04 Cac phep toan bao toan tinh gia loi (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-04-04 ────────────────────────────────
# Worked example: min_{x >= 0} f(x) = (x^2 + 1) / (x + 2)
# f(x) <= t  <=>  phi_t(x) = x^2 - t*x + (1 - 2t) <= 0  (convex quadratic, phi'' = 2 > 0)
f_ex = lambda x: (x ** 2 + 1.0) / (x + 2.0)
phi_t = lambda x, t: x ** 2 - t * x + (1.0 - 2.0 * t)
assert abs(phi_t(1.0, 1.0) - (-1.0)) < 1e-9          # t=1 feasible
assert abs(phi_t(0.0, 0.5) - 0.0) < 1e-9             # t=0.5 feasible
disc_04 = (-0.4) ** 2 - 4.0 * 1.0 * 0.2              # -0.64 < 0 infeasible
assert abs(disc_04 - (-0.64)) < 1e-9
X_STAR = math.sqrt(5.0) - 2.0
P_STAR = 2.0 * math.sqrt(5.0) - 4.0
assert abs(f_ex(X_STAR) - P_STAR) < 1e-9 and 0.4 < P_STAR < 0.5

# Counterexample for sum of quasiconvex functions:
# f1(x) = 1/(1 + exp(-4(x+1))), f2(x) = 1/(1 + exp(4(x-1)))
# Both are monotone -> quasiconvex, yet f1 + f2 peaks at x=0 (value ~1.964), drops to ~1 at |x|->inf -> NOT quasiconvex!
sig1 = lambda x: 1.0 / (1.0 + math.exp(-4.0 * (x + 1.0)))
sig2 = lambda x: 1.0 / (1.0 + math.exp(4.0 * (x - 1.0)))
assert sig1(0.0) + sig2(0.0) > 1.9 and sig1(2.2) + sig2(2.2) < 1.1


def badge_box(lines, y=-4.95, w=8.1, h=2.70, accent=CYAN):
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


class OptPreserveQuasiconvex(Scene):
    def construct(self):
        stars = make_starfield(90, seed=344)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · BẢO TOÀN TÍNH GIẢ LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Phép Toán & Thuật Toán Chia Đôi", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Max · Hợp Thành · Họ Hàm Lồi φₜ", size=36, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Trap of Sum (f1 + f2) vs Nonnegative Max
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Cảnh báo: Tổng f₁ + f₂ phá vỡ giả lồi — phải dùng max(wᵢfᵢ)!", color=CORAL, size=22, y=4.05)
        card1 = badge_box([
            ("So sánh Phép Cộng vs. Cực Đại Trọng Số Không Âm:", GOLD, 21),
            ("• f₁ tăng, f₂ giảm đều là hàm giả lồi đơn điệu.", WHITE, 20),
            ("• Nhưng f₁ + f₂ nhô đỉnh ở giữa → tập mức dưới tách 2 mảnh ✗!", CORAL, 20),
            ("• Còn max(f₁, f₂) giữ nguyên thung lũng → tập mức dưới lồi ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CORAL)

        def pt1(x, y):
            return O + np.array([x * 0.92, (y - 1.15) * 1.95, 0.0])

        ax_x1 = Arrow(pt1(-2.6, 0), pt1(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs1 = np.linspace(-2.5, 2.5, 110)
        c_f1 = VMobject(color=SKY, stroke_width=2.4, stroke_opacity=0.55).set_points_smoothly([pt1(x, sig1(x)) for x in xs1])
        c_f2 = VMobject(color=LAVENDER, stroke_width=2.4, stroke_opacity=0.55).set_points_smoothly([pt1(x, sig2(x)) for x in xs1])
        c_sum = VMobject(color=CORAL, stroke_width=4.0).set_points_smoothly([pt1(x, sig1(x) + sig2(x)) for x in xs1])
        c_max = VMobject(color=MINT, stroke_width=4.0).set_points_smoothly([pt1(x, max(sig1(x), sig2(x))) for x in xs1])
        l_sum = Text("f₁+f₂ (KHÔNG giả lồi ✗)", font=SANS, font_size=17, color=CORAL).move_to(pt1(0.0, 2.22))
        l_max = Text("max(f₁,f₂) (Giả lồi ✓)", font=SANS, font_size=17, color=MINT).move_to(pt1(0.0, 0.65))
        g1_base = VGroup(ax_x1, c_f1, c_f2, c_sum, c_max, l_sum, l_max)

        self.play(FadeIn(cap1), FadeIn(card1), FadeIn(g1_base), run_time=1.8)

        lv_tr = ValueTracker(1.65)

        def make_level_cut():
            lv = lv_tr.get_value()
            line = DashedLine(pt1(-2.5, lv), pt1(2.5, lv), color=GOLD, stroke_width=2.6)
            # Highlight on sum curve whether level cuts 2 disconnected pieces (1.05 < lv < 1.92)
            broken = 1.05 < lv < 1.92
            col = CORAL if broken else MINT
            msg = "Cắt f₁+f₂ thành 2 mảnh rời ✗!" if broken else "Mức α cắt max(f₁,f₂) đúng 1 đoạn lồi ✓"
            read = Text(f"Mức α = {lv:.2f}  →  {msg}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(line, read)

        cut1 = always_redraw(make_level_cut)
        self.add(cut1)
        self.play(lv_tr.animate.set_value(1.25), run_time=9.0, rate_func=smooth)
        self.wait(3.0)
        self.play(lv_tr.animate.set_value(1.85), run_time=7.0, rate_func=smooth)
        self.play(lv_tr.animate.set_value(0.92), run_time=10.0, rate_func=smooth)
        self.wait(4.5)
        self.remove(cut1)
        self.play(FadeOut(Group(cap1, card1, g1_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~36s): Monotone Non-Decreasing Composition h(g(x))
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Hợp thành h(g(x)): h không giảm bảo toàn mọi tập mức dưới!", color=CYAN, size=22, y=4.05)
        card2 = badge_box([
            ("Hợp thành với hàm đơn điệu không giảm h: ℝ → ℝ:", GOLD, 21),
            ("• g(x) = x² giả lồi; biến đổi h(u) = uᵖ (p từ 0.3 → 2.5).", WHITE, 20),
            ("• Hình dạng đồ thị đổi mạnh (lõm, nhọn, dốc đứng)...", CYAN, 20),
            ("• ...nhưng tập mức dưới {h(g(x)) ≤ α} LUÔN là đoạn lồi ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CYAN)

        def pt2(x, y):
            return O + np.array([x * 1.15, (y - 1.55) * 1.15, 0.0])

        ax_x2 = Arrow(pt2(-2.1, 0), pt2(2.1, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y2 = Arrow(pt2(0, -0.3), pt2(0, 3.6), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        lvl2 = DashedLine(pt2(-2.0, 1.4), pt2(2.0, 1.4), color=GOLD, stroke_width=2.4)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(ax_x2), FadeIn(ax_y2), FadeIn(lvl2), run_time=1.6)

        p_tr = ValueTracker(0.35)
        xs2 = np.linspace(-1.75, 1.75, 95)

        def make_comp_curve():
            pv = p_tr.get_value()
            pts = [pt2(x, min(3.5, (x ** 2) ** pv)) for x in xs2]
            crv = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly(pts)
            # Sublevel interval where (x^2)^p <= 1.4 => |x| <= 1.4^(1/(2p))
            r_int = min(1.85, 1.4 ** (1.0 / (2.0 * pv)))
            seg = Line(pt2(-r_int, 0.0), pt2(r_int, 0.0), color=MINT, stroke_width=8.0)
            read = Text(f"h(u) = u^{pv:.2f} (tăng)  |  Tập mức dưới = [{-r_int:+.2f}, {+r_int:+.2f}] (LỒI ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, seg, read)

        comp_obj = always_redraw(make_comp_curve)
        self.add(comp_obj)
        self.play(p_tr.animate.set_value(2.4), run_time=16.0, rate_func=smooth)
        self.play(p_tr.animate.set_value(0.35), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.remove(comp_obj)
        self.play(FadeOut(Group(cap2, card2, ax_x2, ax_y2, lvl2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Family of Convex Functions phi_t(x) for (x^2+1)/(x+2)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Ví dụ bài học: (x²+1)/(x+2) ≤ t  ⇔  φₜ(x) = x² − tx + (1−2t) ≤ 0", color=GOLD, size=21, y=4.05)
        card3 = badge_box([
            ("Biểu diễn tập mức dưới bằng họ hàm lồi φₜ(x):", GOLD, 22),
            ("• Bài toán giả lồi:  min_{x ≥ 0} f(x) = (x² + 1) / (x + 2).", WHITE, 20),
            ("• Nhân chéo (x + 2 > 0): φₜ(x) = x² − t·x + (1 − 2t) ≤ 0.", CYAN, 20),
            ("• Với mọi t cố định, φₜ''(x) = 2 > 0 ⇒ parabol LỒI hoàn hảo!", MINT, 20),
        ], y=-4.95, h=2.70, accent=GOLD)

        def pt3(x, y):
            return O + np.array([(x - 0.85) * 1.95, (y - 0.15) * 1.15, 0.0])

        ax_x3 = Arrow(pt3(-0.35, 0), pt3(2.15, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.2)
        ax_y3 = Arrow(pt3(0, -1.8), pt3(0, 2.2), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.2)
        lx3 = Text("x ≥ 0", font=SANS, font_size=18, color=WHITE).next_to(ax_x3.get_end(), DOWN, buff=0.08)
        ly3 = Text("φₜ(x)", font=SANS, font_size=18, color=CYAN).next_to(ax_y3.get_end(), RIGHT, buff=0.08)
        zero_lbl = Text("φₜ = 0", font=SANS, font_size=16, color=GOLD).next_to(pt3(2.05, 0.0), UP, buff=0.06)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(ax_x3), FadeIn(ax_y3), FadeIn(lx3), FadeIn(ly3), FadeIn(zero_lbl), run_time=1.8)

        t_tr = ValueTracker(1.20)
        xs3 = np.linspace(-0.20, 2.05, 90)

        def make_phi_sweep():
            tv = t_tr.get_value()
            pts = [pt3(x, max(-1.85, min(2.2, phi_t(x, tv)))) for x in xs3]
            crv = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly(pts)
            disc = tv ** 2 - 4.0 * (1.0 - 2.0 * tv)
            feasible = disc >= 0.0
            if feasible:
                r_hi = min(2.05, 0.5 * (tv + math.sqrt(disc)))
                r_lo = max(0.0, 0.5 * (tv - math.sqrt(disc)))
                seg = Line(pt3(r_lo, 0.0), pt3(r_hi, 0.0), color=MINT, stroke_width=8.5)
                col = MINT
                st = f"KHẢ THI [{r_lo:.2f}, {r_hi:.2f}] ✓"
            else:
                seg = Line(pt3(0.0, 0.0), pt3(0.05, 0.0), color=CORAL, stroke_width=8.5, stroke_opacity=0.0)
                col = CORAL
                st = f"VÔ NGHIỆM (Δ={disc:.2f} < 0) ✗"
            c_val = 1 - 2 * tv
            c_str = f"+ {c_val:.2f}" if c_val >= 0 else f"− {abs(c_val):.2f}"
            read = Text(f"t = {tv:.2f}  |  φₜ(x) = x² − {tv:.2f}x {c_str}  →  {st}", font=SANS, font_size=18, color=col).scale_to_fit_width(7.6).move_to([0, -2.95, 0])
            return VGroup(crv, seg, read)

        phi_obj = always_redraw(make_phi_sweep)
        self.add(phi_obj)
        self.play(t_tr.animate.set_value(0.30), run_time=19.0, rate_func=smooth)
        self.wait(3.0)
        self.play(t_tr.animate.set_value(1.00), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.remove(phi_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x3, ax_y3, lx3, ly3, zero_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): 3-Step Bisection Walkthrough on f(x) = (x^2+1)/(x+2)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("3 bước chia đôi kẹp nghiệm p* = 2√5 − 4 ≈ 0.4721", color=MINT, size=22, y=4.05)
        card4 = badge_box([
            ("Giải tay 3 bước chia đôi từ bài học 03-04-04:", GOLD, 22),
            ("• Bước 1 (t = 1.0): φ₁(1) = −1 ≤ 0 (khả thi) ⇒ p* ≤ 1.0.", CYAN, 20),
            ("• Bước 2 (t = 0.5): φ₀.₅(0) = 0 ≤ 0 (khả thi) ⇒ p* ≤ 0.5.", MINT, 20),
            ("• Bước 3 (t = 0.4): Δ = −0.64 < 0 (vô nghiệm) ⇒ p* ∈ (0.4, 0.5]!", PINK, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        def pt4(x, y):
            return O + np.array([(x - 0.75) * 2.25, (y - 0.75) * 3.8, 0.0])

        ax_x4 = Arrow(pt4(-0.15, 0.25), pt4(1.85, 0.25), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y4 = Arrow(pt4(0, 0.22), pt4(0, 1.32), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        xs4 = np.linspace(0.0, 1.80, 95)
        f_crv = VMobject(color=CYAN, stroke_width=4.2).set_points_smoothly([pt4(x, f_ex(x)) for x in xs4])
        opt_dot = Dot(pt4(X_STAR, P_STAR), radius=0.105, color=GOLD)
        opt_lbl = Text("x*≈0.236, p*≈0.472", font=SANS, font_size=17, color=GOLD).next_to(opt_dot, RIGHT, buff=0.14)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(ax_x4), FadeIn(ax_y4), FadeIn(f_crv), FadeIn(opt_dot), FadeIn(opt_lbl), run_time=1.8)

        # Animated horizontal bisection bar sweeping t = 1.0 -> 0.5 -> 0.4 -> 0.4721
        tb_tr = ValueTracker(1.15)

        def make_bisect_bar():
            tv = tb_tr.get_value()
            feas = tv >= P_STAR - 1e-4
            col = MINT if feas else CORAL
            ln = Line(pt4(0.0, tv), pt4(1.78, tv), color=col, stroke_width=3.6)
            tag_t = Text(f"t={tv:.3f}", font=SANS, font_size=18, color=col).next_to(ln.get_end(), UP, buff=0.06)
            st = "KHẢ THI ⇒ hạ cận trên ↓" if feas else "VÔ NGHIỆM ⇒ nâng cận dưới ↑"
            read = Text(f"Thử t = {tv:.3f}  |  {st}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(ln, tag_t, read)

        bi_obj = always_redraw(make_bisect_bar)
        self.add(bi_obj)
        self.play(tb_tr.animate.set_value(1.00), run_time=6.0, rate_func=smooth)
        self.wait(3.0)
        self.play(tb_tr.animate.set_value(0.50), run_time=7.0, rate_func=smooth)
        self.wait(3.5)
        self.play(tb_tr.animate.set_value(0.40), run_time=6.5, rate_func=smooth)
        self.wait(3.5)
        band = Rectangle(width=3.95, height=0.10 * 3.8, fill_color=GOLD, fill_opacity=0.20, stroke_color=GOLD, stroke_width=1.8).move_to(pt4(0.88, 0.45))
        self.play(FadeIn(band), tb_tr.animate.set_value(P_STAR), run_time=6.5, rate_func=smooth)
        self.wait(3.5)
        self.remove(bi_obj)
        self.play(FadeOut(Group(cap4, card4, ax_x4, ax_y4, f_crv, opt_dot, opt_lbl, band)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Closing Summary Card
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 4 Quy tắc bảo toàn & Chia đôi", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("1. Cực đại không âm:  max_i (wᵢ fᵢ) với wᵢ ≥ 0  (KHÔNG phải tổng!).", CYAN, 20),
            ("2. Hợp thành:  h(g(x)) với h không giảm; f(Ax+b); phân thức tuyến tính.", MINT, 20),
            ("3. Cực tiểu hóa từng phần:  g(x) = inf_{y∈C} f(x, y) (f giả lồi, C lồi).", SKY, 20),
            ("4. Họ hàm lồi φₜ(x):  f(x) ≤ t  ⇔  φₜ(x) ≤ 0  (lồng nhau theo t).", GOLD, 20),
            ("5. Thuật toán chia đôi giải tối ưu giả lồi bằng chuỗi bài toán lồi!", LAVENDER, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
