"""Manim 3D-neon reel (>= 3 min): Quasiconvex Definition & Examples — Linear-Fractional, log, ceil & Distance Ratio.
Lesson: 03-04-01 Quasiconvex Functions Definition and Examples (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-04-01 ────────────────────────────────
def f_lf(x):
    return (2.0 * x + 1.0) / (x + 1.0)

assert abs(f_lf(1.0) - 1.5) < 1e-9
assert abs(f_lf(0.0) - 1.0) < 1e-9
# f'(x) = 1/(x+1)^2 > 0, f''(x) = -2/(x+1)^3 < 0 for x > -1
for xv in (0.0, 1.0, 3.0):
    assert 1.0 / (xv + 1.0) ** 2 > 0
    assert -2.0 / (xv + 1.0) ** 3 < 0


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


class OptQuasiconvexDef(Scene):
    def construct(self):
        stars = make_starfield(90, seed=341)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-04-01 ĐỊNH NGHĨA & VÍ DỤ GIẢ LỒI", font=SANS, font_size=20, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bốn Họ Ví Dụ Hàm Giả Lồi", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Phân Thức · Log · Làm Tròn · Tỉ Số Khoảng Cách", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~48s): Worked Example — Linear-Fractional f(x)=(2x+1)/(x+1)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · Phân thức tuyến tính f(x) = (2x+1)/(x+1) trên x > −1", color=CYAN, size=20, y=4.08)
        card1 = badge_box([
            ("Kiểm chứng tập mức dưới S_α = {x > −1 : (2x+1)/(x+1) ≤ α}:", GOLD, 21),
            ("• Nhân chéo (x+1 > 0):  (2 − α)x ≤ α − 1  (bất đẳng thức tuyến tính!).", CYAN, 20),
            ("• Tại α = 1.5:  0.5x ≤ 0.5 ⇔ x ≤ 1  ⇒  S_{1.5} = (−1, 1] (lồi ✓).", MINT, 20),
            ("• Dù f''(x) = −2/(x+1)³ < 0 (LÕM CHẶT), f vẫn GIẢ TUYẾN TÍNH!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([-1.25 + x * 0.82, -0.55 + y * 1.40, 0.0])

        ax1_x = Arrow(pt1(-1.4, 0), pt1(4.4, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -1.0), pt1(0, 2.3), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        asym_v = DashedLine(pt1(-1.0, -1.0), pt1(-1.0, 2.3), color=CORAL, stroke_width=2.6, stroke_opacity=0.7)
        asym_h = DashedLine(pt1(-1.0, 2.0), pt1(4.3, 2.0), color=LAVENDER, stroke_width=2.2, stroke_opacity=0.5)
        xs1 = np.linspace(-0.62, 4.2, 140)
        c_lf = VMobject(color=CYAN, stroke_width=4.6).set_points_smoothly([pt1(x, f_lf(x)) for x in xs1])
        l_lf = Text("f(x)=(2x+1)/(x+1)", font=SANS, font_size=17, color=CYAN).move_to(pt1(2.6, 2.2))
        base1 = VGroup(ax1_x, ax1_y, asym_v, asym_h, c_lf, l_lf)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        a1_tr = ValueTracker(0.4)

        def make_lf_scan():
            a = a1_tr.get_value()
            x_end = (a - 1.0) / (2.0 - a)
            x_clamp = min(4.2, max(-0.98, x_end))
            hl = DashedLine(pt1(-1.0, a), pt1(4.3, a), color=GOLD, stroke_width=3.2)
            seg = Line(pt1(-0.98, 0), pt1(x_clamp, 0), color=MINT, stroke_width=8.0)
            dot = Dot(pt1(x_clamp, a), radius=0.10, color=GOLD if abs(a - 1.5) < 0.05 else MINT)
            hit = "  ★ S_{1.5} = (−1, 1] ✓" if abs(a - 1.5) < 0.05 else ""
            read = Text(f"α = {a:.2f}  ⇒  S_α = (−1, {x_end:+.2f}]{hit}", font=SANS, font_size=19, color=GOLD if hit else MINT).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(hl, seg, dot, read)

        lf_obj = always_redraw(make_lf_scan)
        self.add(lf_obj)
        self.play(a1_tr.animate.set_value(1.5), run_time=14.0, rate_func=smooth)
        l15 = Text("α=1.5 ⇒ x≤1 ✓", font=SANS, font_size=18, color=GOLD).next_to(pt1(1.0, 1.5), DOWN + RIGHT, buff=0.12)
        self.play(FadeIn(l15), run_time=0.8)
        self.wait(5.0)
        self.play(a1_tr.animate.set_value(1.8), run_time=10.0, rate_func=smooth)
        self.play(a1_tr.animate.set_value(0.6), run_time=9.0, rate_func=smooth)
        self.play(a1_tr.animate.set_value(1.5), run_time=5.5, rate_func=smooth)
        self.wait(1.5)

        self.remove(lf_obj)
        self.play(FadeOut(Group(cap1, card1, base1, l15)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Quasilinear Example — log(x) (Both Sublevel & Superlevel Convex)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Hàm giả tuyến tính · ln(x) vừa giả lồi vừa giả lõm trên ℝ₊₊", color=MINT, size=21, y=4.08)
        card2 = badge_box([
            ("Phân biệt Giả lồi, Giả lõm & Giả tuyến tính trên ln(x):", GOLD, 22),
            ("• Tập mức dưới  S_α⁻ = {x : ln x ≤ α} = (0, eᵅ]  (lồi → giả lồi).", MINT, 20),
            ("• Tập mức trên  S_α⁺ = {x : ln x ≥ α} = [eᵅ, ∞)  (lồi → giả lõm).", PINK, 20),
            ("• Cả hai đều lồi ⇒ ln(x) là hàm GIẢ TUYẾN TÍNH (quasilinear)!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt2(x, y):
            return np.array([-2.25 + x * 0.85, 0.25 + y * 1.15, 0.0])

        ax2_x = Arrow(pt2(0, 0), pt2(5.4, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -1.7), pt2(0, 2.0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs2 = np.linspace(0.22, 5.2, 120)
        c_ln = VMobject(color=SKY, stroke_width=4.6).set_points_smoothly([pt2(x, math.log(x)) for x in xs2])
        lln = Text("f(x) = ln x", font=SANS, font_size=19, color=SKY).move_to(pt2(4.1, 1.75))
        base2 = VGroup(ax2_x, ax2_y, c_ln, lln)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base2), run_time=1.4)

        a2_tr = ValueTracker(-0.8)

        def make_ln_scan():
            a = a2_tr.get_value()
            xc = math.exp(a)
            hl = DashedLine(pt2(0, a), pt2(5.3, a), color=GOLD, stroke_width=3.0)
            s_lo = Line(pt2(0.05, 0), pt2(xc, 0), color=MINT, stroke_width=8.0)
            s_hi = Line(pt2(xc, 0), pt2(5.2, 0), color=PINK, stroke_width=8.0)
            dot = Dot(pt2(xc, a), radius=0.10, color=GOLD)
            read = Text(f"α={a:+.2f} · Dưới=(0,{xc:.2f}] (lồi) · Trên=[{xc:.2f},∞) (lồi)", font=SANS, font_size=18, color=GOLD).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(hl, s_lo, s_hi, dot, read)

        ln_obj = always_redraw(make_ln_scan)
        self.add(ln_obj)
        self.play(a2_tr.animate.set_value(1.5), run_time=17.0, rate_func=smooth)
        self.play(a2_tr.animate.set_value(-0.7), run_time=15.0, rate_func=smooth)
        self.wait(3.2)

        self.remove(ln_obj)
        self.play(FadeOut(Group(cap2, card2, base2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Discontinuous Step Function ceil(x)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Hàm bậc thang ⌈x⌉ · Không liên tục nhưng vẫn giả tuyến tính!", color=GOLD, size=21, y=4.08)
        card3 = badge_box([
            ("Ví dụ bài học · Hàm làm tròn lên ceil(x) = ⌈x⌉:", GOLD, 22),
            ("• Dù có vô số bước nhảy rời rạc tại các số nguyên...", WHITE, 21),
            ("• Tập mức dưới S_α = {x : ⌈x⌉ ≤ α} = (−∞, ⌊α⌋] LUÔN là tia lồi!", MINT, 20),
            ("• Tương tự, bậc đa thức / độ dài vector max{i : xᵢ ≠ 0} cũng giả lồi!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt3(x, y):
            return np.array([x * 0.95, -0.85 + y * 0.95, 0.0])

        ax3_x = Arrow(pt3(-2.4, 0), pt3(2.8, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -1.2), pt3(0, 3.6), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        steps_g = VGroup()
        for k in range(-1, 4):
            steps_g.add(Line(pt3(k - 1, k), pt3(k, k), color=GOLD, stroke_width=4.6))
            steps_g.add(Dot(pt3(k, k), radius=0.075, color=GOLD))
        base3 = VGroup(ax3_x, ax3_y, steps_g)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base3), run_time=1.4)

        a3_tr = ValueTracker(-0.5)

        def make_ceil_scan():
            a = a3_tr.get_value()
            fl = math.floor(a)
            hl = DashedLine(pt3(-2.3, a), pt3(2.7, a), color=CYAN, stroke_width=3.0)
            seg = Line(pt3(-2.3, 0), pt3(min(2.6, max(-2.2, fl)), 0), color=MINT, stroke_width=8.0)
            dot = Dot(pt3(min(2.6, max(-2.2, fl)), 0), radius=0.095, color=MINT)
            read = Text(f"α = {a:+.2f}   ⇒   S_α = (−∞, {fl}]   (nửa khoảng lồi ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(hl, seg, dot, read)

        cl_obj = always_redraw(make_ceil_scan)
        self.add(cl_obj)
        self.play(a3_tr.animate.set_value(3.2), run_time=17.0, rate_func=linear)
        self.play(a3_tr.animate.set_value(-0.4), run_time=15.0, rate_func=linear)
        self.wait(3.2)

        self.remove(cl_obj)
        self.play(FadeOut(Group(cap3, card3, base3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Distance Ratio ||x-a|| / ||x-b|| -> Apollonius Disks
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Tỉ số khoảng cách ‖x−a‖₂ / ‖x−b‖₂ · Tập mức dưới là hình cầu!", color=LAVENDER, size=20, y=4.08)
        card4 = badge_box([
            ("Ví dụ bài học · f(x) = ‖x − a‖₂ / ‖x − b‖₂ trên {x : ‖x−a‖ ≤ ‖x−b‖}:", GOLD, 20),
            ("• Bất đẳng thức ‖x − a‖₂ ≤ α ‖x − b‖₂ (0 < α < 1) là HÌNH CẦU EUCLID!", LAVENDER, 20),
            ("• Khi α → 1: hình cầu phình to thành nửa không gian bên phía a!", CYAN, 20),
            ("• Mọi hình cầu và nửa không gian đều lồi ⇒ f là hàm GIẢ LỒI ✓", MINT, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        pa = np.array([-1.25, 0.35, 0.0])
        pb = np.array([1.25, 0.35, 0.0])
        da = Dot(pa, radius=0.10, color=MINT)
        db = Dot(pb, radius=0.10, color=CORAL)
        la = Text("a", font=SANS, font_size=21, color=MINT).next_to(da, DOWN, buff=0.12)
        lb = Text("b", font=SANS, font_size=21, color=CORAL).next_to(db, DOWN, buff=0.12)
        mid_l = DashedLine([0, -2.0, 0], [0, 2.7, 0], color=WHITE, stroke_opacity=0.35, stroke_width=2.4)
        base4 = VGroup(mid_l, da, db, la, lb)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(base4), run_time=1.4)

        al_d = ValueTracker(0.25)

        def make_apollonius():
            a = al_d.get_value()
            # ||x - a_pt||^2 <= a^2 ||x - b_pt||^2 with a_pt=(-d,0), b_pt=(d,0), d=1.25
            d = 1.25
            a2 = a * a
            cx = -d * (1.0 + a2) / (1.0 - a2)
            rad = 2.0 * d * a / (1.0 - a2)
            # Clip circle visually inside stage width by clamping radius
            rad_draw = min(2.35, rad)
            cx_draw = max(-2.5, cx) if rad <= 2.35 else -2.35
            circ = Circle(radius=rad_draw, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.22, stroke_width=4.0).move_to([cx_draw, 0.35, 0.0])
            read = Text(f"α = {a:.2f} < 1  ⇒  S_α là hình cầu bán kính R = {rad:.2f} (tập lồi ✓)", font=SANS, font_size=18, color=LAVENDER).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(circ, read)

        ap_obj = always_redraw(make_apollonius)
        self.add(ap_obj)
        self.play(al_d.animate.set_value(0.76), run_time=16.0, rate_func=smooth)
        self.wait(3.0)
        self.play(al_d.animate.set_value(0.25), run_time=14.0, rate_func=smooth)
        self.wait(2.2)

        self.remove(ap_obj)
        self.play(FadeOut(Group(cap4, card4, base4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bốn họ ví dụ Hàm Giả Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Phân thức tuyến tính: (aᵀx+b)/(cᵀx+d) trên cᵀx+d > 0 (giả tuyến tính).", CYAN, 20),
            ("• Đơn điệu trên ℝ:      ln x, x³, ⌈x⌉ (kể cả không liên tục!).", MINT, 21),
            ("• Độ dài vector:        max{i : xᵢ ≠ 0} (tập mức dưới là không gian con).", GOLD, 20),
            ("• Tỉ số khoảng cách:    ‖x−a‖₂ / ‖x−b‖₂ (tập mức dưới là hình cầu).", LAVENDER, 20),
            ("• Bài học 03-04-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
