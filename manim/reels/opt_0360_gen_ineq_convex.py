"""Manim 3D-neon reel (>= 3 min): Convexity with Respect to Generalized Inequalities.
Lesson: 03-06 Tinh loi doi voi bat dang thuc tong quat (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-06 ───────────────────────────────────
# Worked example: f(X) = X^2 on S^2 with cone K = S_+^2
# A = diag(2, 0), B = diag(0, 2), theta = 0.5
A_DIAG = np.array([2.0, 0.0])
B_DIAG = np.array([0.0, 2.0])
M_DIAG = 0.5 * A_DIAG + 0.5 * B_DIAG          # (1, 1)
FM_DIAG = M_DIAG ** 2                         # (1, 1)
AVG_F = 0.5 * (A_DIAG ** 2) + 0.5 * (B_DIAG ** 2)  # (2, 2)
DIFF_DIAG = AVG_F - FM_DIAG                   # (1, 1) >= 0 -> I >= 0 in S_+^2!
assert np.allclose(FM_DIAG, [1.0, 1.0])
assert np.allclose(AVG_F, [2.0, 2.0])
assert np.allclose(DIFF_DIAG, [1.0, 1.0]) and np.all(DIFF_DIAG >= 0.0)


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


class OptGenIneqConvex(Scene):
    def construct(self):
        stars = make_starfield(90, seed=360)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · TÍNH LỒI THEO HÌNH NÓN K", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bất Đẳng Thức Tổng Quát", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("K-Đơn Điệu · K-Lồi · Ma Trận X²", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Proper Cone K, Generalized Order ⪯_K & K-Monotonicity
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Thứ tự Hình Nón: x ⪯_K y  ⇔  y − x ∈ K  (nằm trong nón dịch chuyển)", color=CYAN, size=21, y=4.05)
        card1 = badge_box([
            ("Tính đơn điệu theo Hình Nón thích hợp K = ℝ₊²:", GOLD, 22),
            ("• y ⪰_K x nghĩa là y rơi vào hình nón x + K (góc phần tư dịch tới x).", CYAN, 20),
            ("• f không giảm theo K ⇔ x ⪯_K y ⇒ f(x) ≤ f(y).", WHITE, 20),
            ("• Điều kiện gradient: ∇f(x) ⪰_{K*} 0 với mọi x ∈ dom f!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CYAN)

        def pt1(x, y):
            return O + np.array([(x - 1.2) * 1.15, (y - 1.2) * 1.15, 0.0])

        ax_x1 = Arrow(pt1(-0.8, 0), pt1(3.4, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y1 = Arrow(pt1(0, -0.8), pt1(0, 3.4), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        x0 = np.array([0.6, 0.7])
        cone_x = Polygon(pt1(0.6, 0.7), pt1(3.2, 0.7), pt1(3.2, 3.2), pt1(0.6, 3.2), fill_color=CYAN, fill_opacity=0.18, stroke_color=CYAN, stroke_width=2.6)
        dx0 = Dot(pt1(*x0), radius=0.095, color=GOLD)
        lx0 = Text("x", font=SANS, font_size=19, color=GOLD).next_to(dx0, DL, buff=0.08)
        lk0 = Text("x + K", font=SANS, font_size=19, color=CYAN).move_to(pt1(2.3, 2.5))
        self.play(FadeIn(cap1), FadeIn(card1), FadeIn(ax_x1), FadeIn(ax_y1), FadeIn(cone_x), FadeIn(dx0), FadeIn(lx0), FadeIn(lk0), run_time=1.8)

        ang_y = ValueTracker(0.0)

        def make_order_probe():
            a = ang_y.get_value()
            yx = 1.45 + 1.35 * math.cos(a)
            yy = 1.45 + 1.35 * math.sin(a)
            in_k = (yx >= x0[0]) and (yy >= x0[1])
            col = MINT if in_k else CORAL
            arr = Arrow(pt1(*x0), pt1(yx, yy), buff=0, color=col, stroke_width=3.6, max_tip_length_to_length_ratio=0.16)
            dy = Dot(pt1(yx, yy), radius=0.095, color=col)
            # Scalar f(u) = u1 + 0.8*u2 (gradient (1, 0.8) in K*)
            fx = x0[0] + 0.8 * x0[1]
            fy = yx + 0.8 * yy
            st = "y − x ∈ K ⇒ f(y) ≥ f(x) ✓" if in_k else "y − x ∉ K (không so sánh được)"
            read = Text(f"y=({yx:.1f},{yy:.1f}) | f(y)={fy:.2f} vs f(x)={fx:.2f} · {st}", font=SANS, font_size=18, color=col).scale_to_fit_width(7.6).move_to([0, -2.95, 0])
            return VGroup(arr, dy, read)

        ord_obj = always_redraw(make_order_probe)
        self.add(ord_obj)
        self.play(ang_y.animate.set_value(2.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(4.5)
        self.remove(ord_obj)
        self.play(FadeOut(Group(cap1, card1, ax_x1, ax_y1, cone_x, dx0, lx0, lk0)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Geometric K-Convexity — Vector Jensen Inequality
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("K-Lồi: θf(x) + (1−θ)f(y) − f(θx + (1−θ)y) ∈ K với mọi θ ∈ [0,1]", color=MINT, size=21, y=4.05)
        card2 = badge_box([
            ("Bất đẳng thức Jensen cho hàm giá trị vector f(t) = (t², 0.8t²−0.5t):", GOLD, 20),
            ("• Điểm trung bình dây cung C(θ) = θf(a) + (1−θ)f(b).", GOLD, 20),
            ("• Điểm trên đồ thị F(θ) = f(θa + (1−θ)b).", CYAN, 20),
            ("• Vector hiệu C(θ) − F(θ) luôn hướng vào hình nón K = ℝ₊² ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        def pt2(x, y):
            return O + np.array([(x - 1.1) * 1.35, (y - 0.9) * 1.45, 0.0])

        ax_x2 = Arrow(pt2(-0.4, 0), pt2(2.8, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y2 = Arrow(pt2(0, -0.5), pt2(0, 2.5), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ts2 = np.linspace(-1.3, 1.5, 90)
        f_vec = lambda t: np.array([t * t, 0.8 * t * t - 0.5 * t])
        crv2 = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly([pt2(*f_vec(t)) for t in ts2])
        pa, pb = f_vec(-1.2), f_vec(1.4)
        chord2 = Line(pt2(*pa), pt2(*pb), color=GOLD, stroke_width=3.0)
        da = Dot(pt2(*pa), radius=0.085, color=GOLD)
        db = Dot(pt2(*pb), radius=0.085, color=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(ax_x2), FadeIn(ax_y2), FadeIn(crv2), FadeIn(chord2), FadeIn(da), FadeIn(db), run_time=1.8)

        th2 = ValueTracker(0.1)

        def make_kconv_sweep():
            th = th2.get_value()
            tm = th * (-1.2) + (1.0 - th) * 1.4
            fv = f_vec(tm)
            cv = th * pa + (1.0 - th) * pb
            dv = cv - fv
            # Mini shifted cone at fv
            cone_f = Polygon(pt2(fv[0], fv[1]), pt2(fv[0] + 1.1, fv[1]), pt2(fv[0] + 1.1, fv[1] + 0.9), pt2(fv[0], fv[1] + 0.9), fill_color=MINT, fill_opacity=0.16, stroke_color=MINT, stroke_width=1.8)
            arr = Arrow(pt2(*fv), pt2(*cv), buff=0, color=MINT, stroke_width=4.2, max_tip_length_to_length_ratio=0.22)
            df_d = Dot(pt2(*fv), radius=0.09, color=CYAN)
            dc_d = Dot(pt2(*cv), radius=0.09, color=GOLD)
            read = Text(f"θ={th:.2f} | C(θ)−F(θ) = ({dv[0]:+.2f}, {dv[1]:+.2f}) ∈ ℝ₊² ✓", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(cone_f, arr, df_d, dc_d, read)

        kc_obj = always_redraw(make_kconv_sweep)
        self.add(kc_obj)
        self.play(th2.animate.set_value(0.9), run_time=15.0, rate_func=smooth)
        self.play(th2.animate.set_value(0.5), run_time=9.0, rate_func=smooth)
        self.wait(4.5)
        self.play(th2.animate.set_value(0.15), run_time=6.5, rate_func=smooth)
        self.remove(kc_obj)
        self.play(FadeOut(Group(cap2, card2, ax_x2, ax_y2, crv2, chord2, da, db)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Worked Example f(X) = X^2 is S_+^2-Convex!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Ví dụ bài học: f(X) = X² là 𝕊₊²-lồi với A=diag(2,0), B=diag(0,2)", color=GOLD, size=21, y=4.05)
        card3 = badge_box([
            ("Kiểm chứng ma trận X² trên không gian giá trị riêng (λ₁, λ₂):", GOLD, 21),
            ("• M = (A+B)/2 = diag(1,1) ⇒ f(M) = M² = diag(1, 1).", CYAN, 20),
            ("• Trung bình: (A²+B²)/2 = diag(2, 2).", WHITE, 20),
            ("• Hiệu: diag(2,2) − diag(1,1) = diag(1,1) = I ⪰ 0 ∈ 𝕊₊² ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=GOLD)

        def pt3(x, y):
            return O + np.array([(x - 2.0) * 1.05, (y - 2.0) * 1.05, 0.0])

        ax_x3 = Arrow(pt3(-0.3, 0), pt3(4.3, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y3 = Arrow(pt3(0, -0.3), pt3(0, 4.3), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        l3x = Text("λ₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x3.get_end(), DOWN, buff=0.08)
        l3y = Text("λ₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y3.get_end(), RIGHT, buff=0.08)
        psd_bg = Polygon(pt3(0, 0), pt3(4.15, 0), pt3(4.15, 4.15), pt3(0, 4.15), fill_color=LAVENDER, fill_opacity=0.10, stroke_color=LAVENDER, stroke_width=1.8)
        # Curve of f(theta A + (1-theta) B) = (4*theta^2, 4*(1-theta)^2)
        ths3 = np.linspace(0.0, 1.0, 60)
        mat_crv = VMobject(color=CYAN, stroke_width=4.2).set_points_smoothly([pt3(4 * t * t, 4 * (1 - t) ** 2) for t in ths3])
        mat_chd = Line(pt3(4, 0), pt3(0, 4), color=GOLD, stroke_width=3.2)
        la2 = Text("A²=(4,0)", font=SANS, font_size=17, color=GOLD).next_to(pt3(4, 0), UP, buff=0.10)
        lb2 = Text("B²=(0,4)", font=SANS, font_size=17, color=GOLD).next_to(pt3(0, 4), RIGHT, buff=0.10)
        g3_base = VGroup(psd_bg, ax_x3, ax_y3, l3x, l3y, mat_crv, mat_chd, la2, lb2)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(g3_base), run_time=1.8)

        th3 = ValueTracker(0.08)

        def make_mat_sweep():
            th = th3.get_value()
            fx = np.array([4.0 * th * th, 4.0 * (1.0 - th) ** 2])
            cx = np.array([4.0 * th, 4.0 * (1.0 - th)])
            df = cx - fx  # = 4*th*(1-th) * (1, 1) >= 0!
            hit = abs(th - 0.5) < 0.04
            col = GOLD if hit else MINT
            arr = Arrow(pt3(*fx), pt3(*cx), buff=0, color=col, stroke_width=4.4, max_tip_length_to_length_ratio=0.22)
            d1 = Dot(pt3(*fx), radius=0.095, color=CYAN)
            d2 = Dot(pt3(*cx), radius=0.095, color=GOLD)
            read = Text(f"θ={th:.2f} | Hiệu = diag({df[0]:.2f}, {df[1]:.2f}) ⪰ 0 ∈ 𝕊₊² ✓", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(arr, d1, d2, read)

        mat_obj = always_redraw(make_mat_sweep)
        self.add(mat_obj)
        self.play(th3.animate.set_value(0.50), run_time=11.0, rate_func=smooth)
        hit3 = Text("θ=0.5: (2,2)−(1,1) = I ⪰ 0 ✓", font=SANS, font_size=18, color=GOLD).move_to(pt3(2.35, 2.35))
        self.play(FadeIn(hit3), run_time=0.8)
        self.wait(6.0)
        self.play(th3.animate.set_value(0.92), run_time=9.0, rate_func=smooth)
        self.play(th3.animate.set_value(0.50), run_time=8.0, rate_func=smooth)
        self.wait(3.5)
        self.remove(mat_obj)
        self.play(FadeOut(Group(cap3, card3, g3_base, hit3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Dual Characterization w^T f(x) Convex for all w in K*
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Đặc trưng đối ngẫu: f K-lồi ⇔ wᵀf(x) lồi với mọi w ⪰_{K*} 0", color=LAVENDER, size=21, y=4.05)
        card4 = badge_box([
            ("Chiếu bài toán nhiều chiều về hàm vô hướng quen thuộc:", GOLD, 21),
            ("• Quét mọi vector trọng số w = (cos α, sin α) ∈ K* = ℝ₊².", LAVENDER, 20),
            ("• Hàm vô hướng s_w(t) = w₁ t² + w₂(0.8t² − 0.5t) LUÔN là parabol lồi!", CYAN, 20),
            ("• Với ma trận X²: zᵀX²z = ‖Xz‖₂² lồi ∀z ⇒ X² là 𝕊₊ⁿ-lồi (X³ thì KHÔNG)!", PINK, 19),
        ], y=-4.95, h=2.70, accent=LAVENDER)

        def pt4(x, y):
            return O + np.array([x * 1.45, (y - 1.2) * 1.15, 0.0])

        ax_x4 = Arrow(pt4(-1.65, 0), pt4(1.65, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y4 = Arrow(pt4(0, -0.5), pt4(0, 3.2), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(ax_x4), FadeIn(ax_y4), run_time=1.6)

        al_tr = ValueTracker(0.0)
        xs4 = np.linspace(-1.45, 1.45, 90)

        def make_dual_proj():
            al = al_tr.get_value()
            w1, w2 = math.cos(al), math.sin(al)
            s_fn = lambda t: w1 * (t * t) + w2 * (0.8 * t * t - 0.5 * t)
            d2 = 2.0 * w1 + 1.6 * w2
            col = interpolate_color(ManimColor(CYAN), ManimColor(LAVENDER), al / (math.pi / 2))
            crv = VMobject(color=col, stroke_width=4.2).set_points_smoothly([pt4(t, min(3.1, s_fn(t))) for t in xs4])
            # Small dual vector indicator in top-left of stage
            w_orig = O + np.array([-1.85, 1.35, 0.0])
            w_arr = Arrow(w_orig, w_orig + np.array([w1 * 0.9, w2 * 0.9, 0.0]), buff=0, color=GOLD, stroke_width=3.6, max_tip_length_to_length_ratio=0.25)
            read = Text(f"w=({w1:.2f}, {w2:.2f}) ∈ K*  |  (wᵀf)'' = {d2:.2f} > 0  ⇒ LỒI ✓", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, w_arr, read)

        dual_obj = always_redraw(make_dual_proj)
        self.add(dual_obj)
        self.play(al_tr.animate.set_value(math.pi / 2), run_time=16.0, rate_func=smooth)
        self.play(al_tr.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.play(al_tr.animate.set_value(math.pi / 4), run_time=6.0, rate_func=smooth)
        self.remove(dual_obj)
        self.play(FadeOut(Group(cap4, card4, ax_x4, ax_y4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Formula Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 4 mảnh ghép Tính lồi theo Hình Nón K", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("1. K-đơn điệu:  x ⪯_K y ⇒ f(x) ≤ f(y)  ⇔  ∇f(x) ⪰_{K*} 0.", SKY, 20),
            ("2. K-lồi:  f(θx + (1−θ)y) ⪯_K θf(x) + (1−θ)f(y)   ∀θ ∈ [0,1].", CYAN, 20),
            ("3. Đặc trưng đối ngẫu:  f K-lồi ⇔ wᵀf lồi ∀w ⪰_{K*} 0.", GOLD, 20),
            ("4. Điều kiện bậc nhất:  f(y) ⪰_K f(x) + Df(x)(y − x).", MINT, 20),
            ("5. Ví dụ SDP:  f(X) = X² là 𝕊₊ⁿ-lồi;  f(X) = X⁻¹ giảm theo 𝕊₊ⁿ!", LAVENDER, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
