"""Manim 3D-neon reel (>= 3 min): Periodic Table of Atomic Convex Functions & Log-Sum-Exp Sandwich.
Lesson: 03-01-02 Examples of Convex Functions (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-01-02 ────────────────────────────────
def lse(x1, x2):
    return math.log(math.exp(x1) + math.exp(x2))

assert abs(lse(0, 2) - 2.126928) < 1e-4
assert abs(lse(2, 0) - lse(0, 2)) < 1e-9
assert abs(lse(1, 1) - (1.0 + math.log(2))) < 1e-9
assert lse(1, 1) <= 0.5 * (lse(0, 2) + lse(2, 0))
assert 2.0 <= lse(0, 2) <= 2.0 + math.log(2)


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


class OptConvexFuncExamples(Scene):
    def construct(self):
        stars = make_starfield(90, seed=312)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-01-02 VÍ DỤ HÀM LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bảng Tuần Hoàn Hàm Lồi Nguyên Tử", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Lũy Thừa · Log-Sum-Exp · Chuẩn · Chỉ Thị", size=33, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Power Family x^p Morphing Convex <-> Concave on x > 0
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Họ hàm lũy thừa xᵖ trên ℝ₊₊ · Đổi trạng thái Lồi ↔ Lõm", color=CYAN, size=23, y=4.08)
        card1 = badge_box([
            ("Quy tắc số mũ p cho f(x) = xᵖ trên x > 0:", GOLD, 22),
            ("• p ≥ 1 hoặc p ≤ 0:  p(p − 1) ≥ 0  ⇒  HÀM LỒI (màu xanh ngọc).", MINT, 21),
            ("• 0 ≤ p ≤ 1:         p(p − 1) ≤ 0  ⇒  HÀM LÕM (màu san hô).", CORAL, 21),
            ("• p = 0 và p = 1:    Hàm hằng / tuyến tính — vừa lồi vừa lõm!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt_pw(x, y):
            return np.array([-2.25 + x * 1.45, -1.75 + y * 0.95, 0.0])

        ax_x1 = Arrow(pt_pw(0, 0), pt_pw(3.2, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y1 = Arrow(pt_pw(0, 0), pt_pw(0, 4.7), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        d11 = Dot(pt_pw(1.0, 1.0), radius=0.08, color=GOLD)
        l11 = Text("(1,1)", font=SANS, font_size=17, color=GOLD).next_to(d11, DOWN + RIGHT, buff=0.08)
        pw_base = VGroup(ax_x1, ax_y1, d11, l11)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(pw_base), FadeIn(card1), run_time=2.2,
        )

        p_tr = ValueTracker(-1.2)
        xs_pw = np.linspace(0.28, 2.85, 110)

        def make_power_curve():
            p = p_tr.get_value()
            is_concave = 0.04 < p < 0.96
            is_lin = abs(p) <= 0.04 or abs(p - 1.0) <= 0.04
            col = GOLD if is_lin else (CORAL if is_concave else MINT)
            pts = [pt_pw(x, min(4.5, x ** p)) for x in xs_pw]
            crv = VMobject(color=col, stroke_width=4.6).set_points_smoothly(pts)
            glw = VMobject(color=col, stroke_width=11.0, stroke_opacity=0.15).set_points_smoothly(pts)
            state = "VỪA LỒI VỪA LÕM" if is_lin else ("LÕM (0 < p < 1)" if is_concave else "LỒI (p ≤ 0 hoặc p ≥ 1)")
            read = Text(
                f"p = {p:+.2f}   ·   p(p−1) = {p*(p-1):+.2f}   ⇒   {state}",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(glw, crv, read)

        pw_obj = always_redraw(make_power_curve)
        self.add(pw_obj)
        self.play(p_tr.animate.set_value(0.5), run_time=12.0, rate_func=smooth)
        self.wait(3.0)
        self.play(p_tr.animate.set_value(2.2), run_time=12.0, rate_func=smooth)
        self.wait(2.5)
        self.play(p_tr.animate.set_value(-0.8), run_time=8.5, rate_func=smooth)
        self.wait(2.0)

        self.remove(pw_obj)
        self.play(FadeOut(Group(cap1, card1, pw_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Example — Log-Sum-Exp vs max(x1, x2) Sandwich
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Ví dụ bài học · Log-Sum-Exp mài tròn góc nhọn của hàm max", color=MINT, size=22, y=4.08)
        card2 = badge_box([
            ("Kiểm chứng f(x₁, x₂) = ln(eˣ¹ + eˣ²) dọc lát cắt x₁ + x₂ = 2:", GOLD, 21),
            ("• Tại (0,2) và (2,0):  f = ln(1 + e²) ≈ 2.127  (kẹp giữa 2 và 2.693).", CYAN, 20),
            ("• Trung điểm (1,1):    f(1,1) = 1 + ln 2 ≈ 1.693 ≤ 2.127 (Jensen ✓).", MINT, 20),
            ("• Luôn kẹp chặt:  max(xᵢ) ≤ lse(x) ≤ max(xᵢ) + ln 2!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)

        # Plot slice t in [-0.4, 2.4]: x1 = t, x2 = 2 - t
        def pt_lse(t, y):
            return np.array([-1.95 + t * 1.95, -2.15 + (y - 0.8) * 1.75, 0.0])

        ts_l = np.linspace(-0.25, 2.25, 120)
        pts_max = [pt_lse(t, max(t, 2.0 - t)) for t in ts_l]
        pts_up = [pt_lse(t, max(t, 2.0 - t) + math.log(2)) for t in ts_l]
        pts_lse = [pt_lse(t, lse(t, 2.0 - t)) for t in ts_l]

        c_max = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts_max)
        c_up = VMobject(color=LAVENDER, stroke_width=2.8, stroke_opacity=0.65).set_points_smoothly(pts_up)
        c_lse = VMobject(color=MINT, stroke_width=4.8).set_points_smoothly(pts_lse)
        chord_lse = DashedLine(pt_lse(0, lse(0, 2)), pt_lse(2, lse(2, 0)), color=PINK, stroke_width=3.0)
        l_max = Text("max(t, 2−t)", font=SANS, font_size=17, color=GOLD).move_to(pt_lse(1.0, 0.88))
        l_up = Text("max + ln 2", font=SANS, font_size=17, color=LAVENDER).move_to(pt_lse(0.35, 2.65))
        l_lse = Text("lse(t, 2−t)", font=SANS, font_size=18, color=MINT).move_to(pt_lse(1.0, 2.25))
        lse_base = VGroup(c_max, c_up, c_lse, chord_lse, l_max, l_up, l_lse)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(lse_base), run_time=1.8)

        t_lse = ValueTracker(0.0)

        def make_lse_probe():
            t = t_lse.get_value()
            x1, x2 = t, 2.0 - t
            fv = lse(x1, x2)
            mv = max(x1, x2)
            p_f = pt_lse(t, fv)
            p_m = pt_lse(t, mv)
            hit_mid = abs(t - 1.0) < 0.06
            col = GOLD if hit_mid else MINT
            bar = Line(p_m, p_f, color=PINK, stroke_width=4.0)
            df = Dot(p_f, radius=0.10, color=col)
            dm = Dot(p_m, radius=0.085, color=GOLD)
            read = Text(
                f"({x1:.2f},{x2:.2f})  ·  max={mv:.2f} ≤ lse={fv:.3f} ≤ {mv+math.log(2):.3f}",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.25).move_to([0, -2.30, 0])
            return VGroup(bar, df, dm, read)

        lse_obj = always_redraw(make_lse_probe)
        self.add(lse_obj)
        self.play(t_lse.animate.set_value(1.0), run_time=10.5, rate_func=smooth)
        mid_lbl = Text("(1,1): 1.693 ≤ 2.127 ✓", font=SANS, font_size=17, color=MINT).next_to(pt_lse(1.0, lse(1, 1)), DOWN, buff=0.22)
        self.play(FadeIn(mid_lbl), run_time=0.8)
        self.wait(4.5)
        self.play(t_lse.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        self.play(t_lse.animate.set_value(0.0), run_time=9.0, rate_func=smooth)
        self.play(t_lse.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(2.4)

        self.remove(lse_obj)
        self.play(FadeOut(Group(cap2, card2, lse_base, mid_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Norms ||x||_p Unit Ball Morph (p: 1 -> 2 -> 8)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Mọi chuẩn ‖x‖ₚ (p ≥ 1) đều là hàm lồi nhờ bất đẳng thức tam giác", color=LAVENDER, size=21, y=4.08)
        card3 = badge_box([
            ("Chuẩn trên ℝⁿ (ℓ₁, ℓ₂, ℓ∞):", GOLD, 22),
            ("• ‖θx + (1−θ)y‖ ≤ θ‖x‖ + (1−θ)‖y‖ nhờ tính thuần nhất + tam giác.", WHITE, 20),
            ("• Hình cầu đơn vị {x : ‖x‖ₚ ≤ 1} luôn là TẬP LỒI với mọi p ≥ 1!", LAVENDER, 20),
            ("• p = 1: hình thoi (Lasso) · p = 2: hình tròn (Ridge) · p = ∞: hình vuông.", CYAN, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        np_tr = ValueTracker(1.0)
        ang_n = np.linspace(0, 2 * math.pi, 140)
        O_n = np.array([0.0, 0.35, 0.0])
        R_n = 1.95

        def make_norm_ball():
            p = np_tr.get_value()
            pts = []
            for a in ang_n:
                ca, sa = math.cos(a), math.sin(a)
                r = (abs(ca) ** p + abs(sa) ** p) ** (-1.0 / p)
                pts.append(O_n + np.array([r * ca * R_n, r * sa * R_n, 0.0]))
            pts.append(pts[0])
            col = MINT if p < 1.3 else (CYAN if p < 3.0 else LAVENDER)
            poly = Polygon(*pts, fill_color=col, fill_opacity=0.22, stroke_color=col, stroke_width=4.2)
            # Show two points on boundary and their chord staying inside
            a1, a2 = 0.25, 1.32
            r1 = (abs(math.cos(a1)) ** p + abs(math.sin(a1)) ** p) ** (-1.0 / p)
            r2 = (abs(math.cos(a2)) ** p + abs(math.sin(a2)) ** p) ** (-1.0 / p)
            q1 = O_n + np.array([r1 * math.cos(a1) * R_n, r1 * math.sin(a1) * R_n, 0.0])
            q2 = O_n + np.array([r2 * math.cos(a2) * R_n, r2 * math.sin(a2) * R_n, 0.0])
            ch = Line(q1, q2, color=GOLD, stroke_width=3.6)
            d1, d2 = Dot(q1, radius=0.08, color=GOLD), Dot(q2, radius=0.08, color=GOLD)
            plbl = "∞" if p > 7.5 else f"{p:.2f}"
            read = Text(f"Chuẩn ℓₚ với p = {plbl}   ·   Dây cung luôn nằm trong hình cầu ✓", font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(poly, ch, d1, d2, read)

        norm_obj = always_redraw(make_norm_ball)
        self.add(norm_obj)
        self.play(np_tr.animate.set_value(2.0), run_time=10.5, rate_func=smooth)
        self.wait(2.5)
        self.play(np_tr.animate.set_value(8.0), run_time=11.0, rate_func=smooth)
        self.wait(2.5)
        self.play(np_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(1.6)

        self.remove(norm_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~36s): Indicator Function I_C(x) Barrier + Support Function
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hàm chỉ thị I_C(x) · Biến mọi ràng buộc x ∈ C thành tường +∞", color=GOLD, size=22, y=4.08)
        card4 = badge_box([
            ("Hàm chỉ thị của tập lồi C = [−1.5, 1.5]:", GOLD, 22),
            ("• I_C(x) = 0 nếu x ∈ C, và I_C(x) = +∞ nếu x ∉ C.", WHITE, 21),
            ("• I_C lồi ⇔ C là tập lồi → Nhúng thẳng vào min f(x) + I_C(x)!", MINT, 20),
            ("• Hàm hỗ trợ I_C*(x) = sup_{y∈C} xᵀy LUÔN lồi (kể cả khi C không lồi!).", CYAN, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        def pt_ind(x, y):
            return np.array([x * 0.95, -1.25 + y * 0.85, 0.0])

        ax_ix = Arrow(pt_ind(-2.7, 0), pt_ind(2.7, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        floor_c = Line(pt_ind(-1.5, 0), pt_ind(1.5, 0), color=MINT, stroke_width=7.0)
        wall_l = DashedLine(pt_ind(-1.5, 0), pt_ind(-1.5, 3.8), color=CORAL, stroke_width=4.0)
        wall_r = DashedLine(pt_ind(1.5, 0), pt_ind(1.5, 3.8), color=CORAL, stroke_width=4.0)
        shad_c = Rectangle(width=3.0 * 0.95, height=3.8 * 0.85, fill_color=MINT, fill_opacity=0.14, stroke_width=0).move_to(pt_ind(0, 1.9))
        lbl_epi = Text("epi(I_C) = C × [0, ∞)", font=SANS, font_size=20, color=MINT).move_to(pt_ind(0, 2.5))
        lbl_inf_l = Text("+∞", font=SANS, font_size=22, color=CORAL).move_to(pt_ind(-2.1, 2.2))
        lbl_inf_r = Text("+∞", font=SANS, font_size=22, color=CORAL).move_to(pt_ind(2.1, 2.2))
        ind_base = VGroup(ax_ix, shad_c, floor_c, wall_l, wall_r, lbl_epi, lbl_inf_l, lbl_inf_r)
        self.play(FadeIn(ind_base), run_time=1.5)

        xi_tr = ValueTracker(-2.2)

        def make_ind_probe():
            x = xi_tr.get_value()
            inside = -1.5 <= x <= 1.5
            col = MINT if inside else CORAL
            py = 0.0 if inside else 3.5
            dp = pt_ind(x, py)
            dot = Dot(dp, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.8).move_to(dp)
            val_s = "0  (hợp lệ: x ∈ C ✓)" if inside else "+∞  (BỊ CHẶN: x ∉ C ✗)"
            read = Text(f"x = {x:+.2f}   ⇒   I_C(x) = {val_s}", font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(dot, ring, read)

        ind_obj = always_redraw(make_ind_probe)
        self.add(ind_obj)
        self.play(xi_tr.animate.set_value(2.2), run_time=14.0, rate_func=smooth)
        self.play(xi_tr.animate.set_value(-2.2), run_time=11.0, rate_func=smooth)
        self.play(xi_tr.animate.set_value(0.0), run_time=5.5, rate_func=smooth)
        self.wait(2.0)

        self.remove(ind_obj)
        self.play(FadeOut(Group(cap4, card4, ind_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bảng tuần hoàn Hàm lồi Nguyên tử", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• 1D cốt lõi:    eᵃˣ, xᵖ (p≥1 hay p≤0), −log x, x log x.", CYAN, 21),
            ("• Bậc hai & LS:  ½xᵀPx + qᵀx + r (P ⪰ 0), ‖Ax − b‖₂².", GOLD, 21),
            ("• Chuẩn & LSE:   Mọi chuẩn ‖x‖ₚ (p≥1), log(Σ eˣⁱ) ≈ max xᵢ.", MINT, 21),
            ("• Chỉ thị & Hỗ trợ: I_C(x) (C lồi), I_C*(x) = sup xᵀy (luôn lồi).", LAVENDER, 20),
            ("• Bài học 03-01-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
