"""Manim 3D-neon reel (>= 3 min): Log-Concave and Log-Convex Functions.
Lesson: 03-05 Ham log-lom va log-loi (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-05 ───────────────────────────────────
# 1) Gaussian f(x) = exp(-x^2/2): f''(x) = (x^2 - 1)exp(-x^2/2), (ln f)'' = -1 < 0
gauss = lambda x: math.exp(-0.5 * x * x)
assert abs((1.0 ** 2 - 1.0) * gauss(1.0)) < 1e-9  # inflection at x = +-1
# 2) g(x) = x^2 (x > 0): g'' = 2 > 0 (convex), (ln g)'' = -2/x^2 < 0 (log-concave!)
assert 2.0 > 0 and -2.0 / (2.0 ** 2) < 0
# 3) h(x) = exp(x^2): (ln h)'' = 2 > 0 (log-convex -> convex!)
# 4) Normal CDF Phi(x) = 0.5*(1 + erf(x/sqrt(2))): log-concave by Prekopa!
phi_cdf = lambda x: 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))
assert math.log(phi_cdf(0.0)) > 0.5 * (math.log(phi_cdf(-1.5)) + math.log(phi_cdf(1.5)))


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


class OptLogConcave(Scene):
    def construct(self):
        stars = make_starfield(90, seed=350)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · HÀM LOG-LÕM & LOG-LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Chiếc Kính Logarit", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Log-Lõm · Log-Lồi · Định Lý Prékopa", size=36, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Gaussian Bell Curve through the "Log Lens"
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ 1: Gauss f(x) = e^(−x²/2) → đeo kính ln biến thành parabol lõm!", color=CYAN, size=21, y=4.05)
        card1 = badge_box([
            ("Phân phối chuẩn Gauss f(x) = e^(−x²/2):", GOLD, 22),
            ("• f''(x) = (x²−1)e^(−x²/2) đổi dấu tại x = ±1 → không lồi, không lõm!", CORAL, 20),
            ("• Đeo kính logarit: ln f(x) = −½x² ⇒ (ln f)'' = −1 < 0!", CYAN, 20),
            ("• Kết luận: Gauss là hàm LOG-LÕM CHẶT trên toàn ℝ ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CYAN)

        def pt1(x, y):
            return O + np.array([x * 0.95, (y - 0.1) * 1.15, 0.0])

        ax_x1 = Arrow(pt1(-2.6, 0), pt1(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y1 = Arrow(pt1(0, -2.0), pt1(0, 2.0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(cap1), FadeIn(card1), FadeIn(ax_x1), FadeIn(ax_y1), run_time=1.8)

        # Morph alpha: 0 = f(x) = exp(-x^2/2), 1 = ln f(x) = -x^2/2
        lens_tr = ValueTracker(0.0)
        xs1 = np.linspace(-2.25, 2.25, 110)

        def make_gauss_lens():
            a = lens_tr.get_value()
            col = interpolate_color(ManimColor(GOLD), ManimColor(CYAN), a)
            pts = [pt1(x, (1.0 - a) * (1.6 * gauss(x)) + a * (-0.5 * x * x + 1.4)) for x in xs1]
            crv = VMobject(color=col, stroke_width=4.2).set_points_smoothly(pts)
            # Inflection markers at x = +-1 fade out as log-lens engages
            y_inf = (1.0 - a) * (1.6 * gauss(1.0)) + a * (-0.5 + 1.4)
            d_l = Dot(pt1(-1.0, y_inf), radius=0.09, color=CORAL).set_opacity(1.0 - 0.85 * a)
            d_r = Dot(pt1(1.0, y_inf), radius=0.09, color=CORAL).set_opacity(1.0 - 0.85 * a)
            lbl = "f(x) = e^(−x²/2) (uốn tại x = ±1)" if a < 0.35 else ("ln f(x) = −½x² (LÕM CHẶT, f'' = −1 ✓)" if a > 0.75 else "Đang chuyển qua trục Logarit...")
            read = Text(lbl, font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, d_l, d_r, read)

        g1_obj = always_redraw(make_gauss_lens)
        self.add(g1_obj)
        self.wait(4.5)
        self.play(lens_tr.animate.set_value(1.0), run_time=11.0, rate_func=smooth)
        self.wait(5.0)
        self.play(lens_tr.animate.set_value(0.0), run_time=6.5, rate_func=smooth)
        self.play(lens_tr.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(3.0)
        self.remove(g1_obj)
        self.play(FadeOut(Group(cap1, card1, ax_x1, ax_y1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Classic Trap g(x) = x^2 (x > 0): Convex AND Log-Concave!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Cẩn thận nhầm lẫn! g(x) = x² (x > 0) VỪA LỒI VỪA LOG-LÕM!", color=GOLD, size=21, y=4.05)
        card2 = badge_box([
            ("Ví dụ 2 trong bài học · g(x) = x² trên x > 0:", GOLD, 22),
            ("• g''(x) = +2 > 0 ⇒ g(x) là hàm LỒI CHẶT (cong lên).", MINT, 20),
            ("• Nhưng ln g(x) = 2 ln x ⇒ (ln g)''(x) = −2/x² < 0 ⇒ LOG-LÕM!", PINK, 20),
            ("• Bất đẳng thức kẹp: g(x)^θ g(y)^(1−θ) ≤ g(θx+(1−θ)y) ≤ θg(x)+(1−θ)g(y)!", WHITE, 19),
        ], y=-4.95, h=2.70, accent=GOLD)

        def pt2(x, y):
            return O + np.array([(x - 1.35) * 1.95, (y - 2.2) * 0.90, 0.0])

        ax_x2 = Arrow(pt2(0.1, 0), pt2(2.65, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y2 = Arrow(pt2(0.2, -0.3), pt2(0.2, 4.9), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs2 = np.linspace(0.35, 2.20, 90)
        g2_crv = VMobject(color=MINT, stroke_width=4.0).set_points_smoothly([pt2(x, x * x) for x in xs2])
        ln2_crv = VMobject(color=PINK, stroke_width=3.2, stroke_opacity=0.80).set_points_smoothly([pt2(x, 2.0 * math.log(x) + 1.8) for x in xs2])
        lg_lbl = Text("g(x)=x² (lồi)", font=SANS, font_size=17, color=MINT).move_to(pt2(1.85, 4.4))
        ll_lbl = Text("2 ln x (lõm!)", font=SANS, font_size=17, color=PINK).move_to(pt2(2.05, 2.55))
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(ax_x2), FadeIn(ax_y2), FadeIn(g2_crv), FadeIn(ln2_crv), FadeIn(lg_lbl), FadeIn(ll_lbl), run_time=1.8)

        th_tr = ValueTracker(0.1)
        x_a, x_b = 0.5, 2.1

        def make_sandwich():
            th = th_tr.get_value()
            xm = th * x_a + (1.0 - th) * x_b
            val = xm ** 2
            am = th * (x_a ** 2) + (1.0 - th) * (x_b ** 2)
            gm = ((x_a ** 2) ** th) * ((x_b ** 2) ** (1.0 - th))
            p_am = pt2(xm, am)
            p_val = pt2(xm, val)
            p_gm = pt2(xm, gm)
            chord = Line(pt2(x_a, x_a ** 2), pt2(x_b, x_b ** 2), color=GOLD, stroke_width=2.4)
            v_bar = Line(p_gm, p_am, color=WHITE, stroke_width=2.2, stroke_opacity=0.6)
            d_am = Dot(p_am, radius=0.08, color=GOLD)
            d_val = Dot(p_val, radius=0.10, color=MINT)
            d_gm = Dot(p_gm, radius=0.08, color=PINK)
            read = Text(f"θ={th:.2f}:  GM={gm:.2f} ≤ g(x)={val:.2f} ≤ AM={am:.2f}  (Vừa lồi vừa log-lõm ✓)", font=SANS, font_size=18, color=GOLD).scale_to_fit_width(7.6).move_to([0, -2.95, 0])
            return VGroup(chord, v_bar, d_am, d_val, d_gm, read)

        sw_obj = always_redraw(make_sandwich)
        self.add(sw_obj)
        self.play(th_tr.animate.set_value(0.9), run_time=15.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.5), run_time=9.0, rate_func=smooth)
        self.wait(4.0)
        self.play(th_tr.animate.set_value(0.15), run_time=6.5, rate_func=smooth)
        self.remove(sw_obj)
        self.play(FadeOut(Group(cap2, card2, ax_x2, ax_y2, g2_crv, ln2_crv, lg_lbl, ll_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~36s): Log-Convex h(x) = e^(x^2) & Reciprocal 1/h(x)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Ví dụ 3: h(x) = e^(x²) là Log-Lồi ⇔ 1/h(x) = e^(−x²) là Log-Lõm", color=LAVENDER, size=21, y=4.05)
        card3 = badge_box([
            ("Đối xứng hoàn hảo giữa Log-Lồi và Log-Lõm:", GOLD, 22),
            ("• h(x) = e^(x²) ⇒ ln h(x) = +x² (lồi) ⇒ h là LOG-LỒI (tự động lồi!).", LAVENDER, 20),
            ("• Nghịch đảo 1/h(x) = e^(−x²) ⇒ ln(1/h) = −x² (lõm) ⇒ LOG-LÕM.", CYAN, 20),
            ("• Đặc biệt: e^(ax) vừa log-lồi vừa log-lõm (vì ln e^(ax) = ax tuyến tính).", MINT, 20),
        ], y=-4.95, h=2.70, accent=LAVENDER)

        def pt3(x, y):
            return O + np.array([x * 1.45, (y - 0.9) * 1.05, 0.0])

        ax_x3 = Arrow(pt3(-1.7, 0), pt3(1.7, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y3 = Arrow(pt3(0, -1.2), pt3(0, 3.1), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(ax_x3), FadeIn(ax_y3), run_time=1.6)

        k_tr = ValueTracker(-1.0)  # sweep exponent k in exp(k * x^2) from -1 to +1
        xs3 = np.linspace(-1.28, 1.28, 95)

        def make_exp_sweep():
            kv = k_tr.get_value()
            col = interpolate_color(ManimColor(CYAN), ManimColor(LAVENDER), (kv + 1.0) / 2.0)
            pts_f = [pt3(x, min(3.0, math.exp(kv * x * x))) for x in xs3]
            pts_l = [pt3(x, kv * x * x) for x in xs3]
            cf = VMobject(color=col, stroke_width=4.2).set_points_smoothly(pts_f)
            cl = VMobject(color=GOLD, stroke_width=2.8, stroke_opacity=0.80).set_points_smoothly(pts_l)
            kind = "LOG-LÕM" if kv < -0.08 else ("LOG-LỒI (⇒ LỒI!)" if kv > 0.08 else "LOG-AFFINE (Cả hai!)")
            read = Text(f"f(x) = e^({kv:+.2f}x²)  |  ln f = {kv:+.2f}x²  →  {kind}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(cf, cl, read)

        exp_obj = always_redraw(make_exp_sweep)
        self.add(exp_obj)
        self.play(k_tr.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.wait(3.5)
        self.play(k_tr.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.wait(3.0)
        self.play(k_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.remove(exp_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x3, ax_y3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~42s): Prekopa's Theorem — Normal CDF Phi(x) & Product vs Sum
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Định lý Prékopa: Tích phân biên bảo toàn tính Log-Lõm → Φ(x)!", color=MINT, size=21, y=4.05)
        card4 = badge_box([
            ("Phép toán bảo toàn kỳ diệu của Log-Lõm:", GOLD, 22),
            ("• Tích f·g luôn log-lõm (vì ln(fg) = ln f + ln g); TỔNG chưa chắc!", CYAN, 20),
            ("• Prékopa: tích phân ∫ f(x,y)dy bảo toàn log-lõm → CDF chuẩn Φ(x)!", MINT, 20),
            ("• Nhờ đó ràng buộc xác suất P(aᵀx ≤ b) ≥ η hóa thành tập LỒI ✓!", PINK, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        def pt4(x, y):
            return O + np.array([x * 0.90, (y - 0.15) * 1.15, 0.0])

        ax_x4 = Arrow(pt4(-2.7, 0), pt4(2.7, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs4 = np.linspace(-2.5, 2.5, 100)
        pdf_crv = VMobject(color=SKY, stroke_width=2.6, stroke_opacity=0.60).set_points_smoothly([pt4(x, 1.5 * gauss(x)) for x in xs4])
        cdf_crv = VMobject(color=MINT, stroke_width=3.6).set_points_smoothly([pt4(x, 1.8 * phi_cdf(x)) for x in xs4])
        lncdf_crv = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([pt4(x, max(-2.0, 0.45 * math.log(phi_cdf(x)))) for x in xs4])
        lbl_cdf = Text("Φ(x) (CDF)", font=SANS, font_size=17, color=MINT).move_to(pt4(1.85, 2.02))
        lbl_ln = Text("ln Φ(x) (LÕM ✓)", font=SANS, font_size=17, color=GOLD).move_to(pt4(-1.55, -1.65))
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(ax_x4), FadeIn(pdf_crv), FadeIn(cdf_crv), FadeIn(lncdf_crv), FadeIn(lbl_cdf), FadeIn(lbl_ln), run_time=1.8)

        xc_tr = ValueTracker(-2.2)

        def make_cdf_sweep():
            xv = xc_tr.get_value()
            # Shaded integral area under PDF from -2.5 to xv (fixed 28-point polygon)
            sub_x = np.linspace(-2.5, xv, 28)
            poly_pts = [pt4(-2.5, 0.0)] + [pt4(t, 1.5 * gauss(t)) for t in sub_x] + [pt4(xv, 0.0)]
            area = Polygon(*poly_pts, fill_color=SKY, fill_opacity=0.28, stroke_width=0)
            p_cdf = pt4(xv, 1.8 * phi_cdf(xv))
            p_ln = pt4(xv, max(-2.0, 0.45 * math.log(phi_cdf(xv))))
            d1 = Dot(p_cdf, radius=0.09, color=MINT)
            d2 = Dot(p_ln, radius=0.09, color=GOLD)
            read = Text(f"x={xv:+.2f}  |  Φ(x)={phi_cdf(xv):.3f}  |  ln Φ(x)={math.log(phi_cdf(xv)):+.2f} (Lõm ✓)", font=SANS, font_size=19, color=GOLD).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(area, d1, d2, read)

        cdf_obj = always_redraw(make_cdf_sweep)
        self.add(cdf_obj)
        self.play(xc_tr.animate.set_value(2.2), run_time=19.0, rate_func=smooth)
        self.wait(3.5)
        self.play(xc_tr.animate.set_value(-1.5), run_time=10.0, rate_func=smooth)
        self.play(xc_tr.animate.set_value(1.2), run_time=6.0, rate_func=smooth)
        self.remove(cdf_obj)
        self.play(FadeOut(Group(cap4, card4, ax_x4, pdf_crv, cdf_crv, lncdf_crv, lbl_cdf, lbl_ln)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Formula Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hàm Log-Lõm & Log-Lồi", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("1. Định nghĩa (f > 0):  f log-lõm ⇔ ln f lõm;  f log-lồi ⇔ ln f lồi.", CYAN, 20),
            ("2. Bậc hai (1D):  Log-lõm ⇔ f·f'' ≤ (f')²;   Log-lồi ⇔ f·f'' ≥ (f')².", GOLD, 20),
            ("3. Quy tắc bảo toàn:  Tích giữ log-lõm;  Tổng giữ log-lồi.", MINT, 20),
            ("4. Prékopa:  Tích phân biên & tích chập bảo toàn log-lõm (Φ(x), det X).", PINK, 20),
            ("5. Mọi hàm log-lồi đều LỒI; mọi hàm log-lõm đều GIẢ LÕM (đơn đỉnh)!", LAVENDER, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
