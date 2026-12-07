"""Manim 3D-neon reel (>= 3 min): Chapter 01-07 Practical Exercises — GP Log-Transform, Huber vs OLS, Markowitz Frontier & Robust/Duality.
Lesson: 01-07 Bài Tập Thực Hành - Giới Thiệu Tối Ưu Hóa (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-07 ────────────────────────────────
# GP worked example: min 1/(xy) s.t. x + 2y <= 4, x, y > 0
# AM-GM: 4 >= x + 2y >= 2*sqrt(2xy) => xy <= 2 => 1/(xy) >= 0.5
# Equality at x = 2y and x + 2y = 4 => x* = 2, y* = 1, p* = 0.5, u* = ln(2), v* = 0
X_GP, Y_GP = 2.0, 1.0
assert abs(X_GP + 2.0 * Y_GP - 4.0) < 1e-9
assert abs(1.0 / (X_GP * Y_GP) - 0.5) < 1e-9
assert abs(math.log(math.exp(math.log(2.0)) + 2.0 * math.exp(0.0)) - math.log(4.0)) < 1e-9

# Exercise 2: OLS vs Robust Huber on 1D points with one outlier
XS_DATA = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
YS_DATA = np.array([1.1, 2.0, 2.9, 4.1, 0.4])  # point 5 is a strong outlier (should be ~5.0)
# Exact OLS slope & intercept
A_OLS = np.column_stack([XS_DATA, np.ones_like(XS_DATA)])
SLOPE_OLS, INT_OLS = np.linalg.lstsq(A_OLS, YS_DATA, rcond=None)[0]
assert SLOPE_OLS < 0.35  # heavily dragged down by outlier!
# Exact Huber fit (M = 0.25) via IRLS
w_h = np.array([1.0, 0.0])
for _ in range(60):
    res = YS_DATA - (w_h[0] * XS_DATA + w_h[1])
    wts = np.where(np.abs(res) <= 0.25, 1.0, 0.25 / np.maximum(np.abs(res), 1e-9))
    W = np.diag(wts)
    w_h = np.linalg.solve(A_OLS.T @ W @ A_OLS, A_OLS.T @ W @ YS_DATA)
SLOPE_HUB, INT_HUB = float(w_h[0]), float(w_h[1])
assert SLOPE_HUB > 0.70  # stays close to true slope ~1.0!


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


class OptCh01Exercises(Scene):
    def construct(self):
        stars = make_starfield(90, seed=107)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~48s): Geometric Programming (GP) Log-Transform Magic
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · BÀI 01-07 · BÀI TẬP THỰC HÀNH", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Chuyển dạng & Thực hành", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("GP · Huber · Markowitz · Đối ngẫu", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Phù phép GP · min 1/(xy) với x + 2y ≤ 4  →  Đổi biến u=ln x, v=ln y", color=GOLD, size=21, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("GP gốc không lồi chuẩn: min 1/(xy)  s.t.  x + 2y ≤ 4 (x, y > 0)", GOLD, 20),
            ("• Đặt u = ln x, v = ln y ⇒ mục tiêu: min (−u − v) (TUYẾN TÍNH!).", CYAN, 20),
            ("• Ràng buộc: ln(eᵘ + 2eᵛ) ≤ ln 4 (hàm log-sum-exp LỒI hoàn toàn!).", MINT, 20),
            ("• Nghiệm AM–GM: x* = 2, y* = 1 (u* = ln 2, v* = 0), p* = 0.5!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(card1), run_time=1.2)

        # Side-by-side: Left = Original (x, y) space, Right = Convex Log-space (u, v)
        def ptl(x, y):
            return np.array([-2.35 + x * 0.52, -1.2 + y * 0.95, 0.0])

        def ptr(u, v):
            return np.array([1.25 + u * 0.62, 0.25 + v * 0.62, 0.0])

        # Left panel: triangle x+2y <= 4 in Q1 + hyperbola xy = 2
        l_title = Text("Gốc (x, y): GP", font=SANS, font_size=18, color=CORAL).move_to([-1.35, 2.35, 0])
        l_tri = Polygon(ptl(0, 0), ptl(4, 0), ptl(0, 2), fill_color=TEAL, fill_opacity=0.22, stroke_color=CYAN, stroke_width=2.6)
        hyp_xs = np.linspace(0.72, 3.85, 60)
        l_hyp = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([ptl(x, 2.0 / x) for x in hyp_xs])
        l_dot = Dot(ptl(2.0, 1.0), radius=0.095, color=MINT)
        l_lbl = Text("(2, 1)", font=SANS, font_size=17, color=MINT).next_to(l_dot, UR, buff=0.10)

        # Right panel: Convex log-sum-exp boundary ln(e^u + 2e^v) = ln 4 => v = ln((4 - e^u)/2)
        r_title = Text("Log (u, v): LỒI ✓", font=SANS, font_size=18, color=MINT).move_to([1.35, 2.35, 0])
        us = np.linspace(-1.4, 1.32, 70)
        r_pts = [ptr(u, math.log(max(0.05, (4.0 - math.exp(u)) / 2.0))) for u in us]
        r_bnd = VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly(r_pts)
        # Shaded convex feasible region below boundary
        r_fill = Polygon(ptr(-1.4, -2.0), *r_pts, ptr(1.32, -2.0), fill_color=MINT, fill_opacity=0.20, stroke_width=0)
        # Linear objective line u + v = ln 2
        r_obj = Line(ptr(-0.6, math.log(2.0) + 0.6), ptr(1.35, math.log(2.0) - 1.35), color=GOLD, stroke_width=3.6)
        r_dot = Dot(ptr(math.log(2.0), 0.0), radius=0.095, color=MINT)
        r_lbl = Text("(ln 2, 0)", font=SANS, font_size=17, color=MINT).next_to(r_dot, UR, buff=0.08)

        mid_arr = Arrow([-0.22, 0.35, 0], [0.22, 0.35, 0], buff=0, color=GOLD, stroke_width=4.0)
        mid_t = Text("ln", font=SANS, font_size=19, color=GOLD).next_to(mid_arr, UP, buff=0.12)

        self.play(FadeIn(l_title), FadeIn(l_tri), Create(l_hyp), FadeIn(l_dot), FadeIn(l_lbl), run_time=3.5)
        self.wait(3.0)
        self.play(GrowArrow(mid_arr), FadeIn(mid_t), run_time=1.8)
        self.play(FadeIn(r_title), FadeIn(r_fill), Create(r_bnd), Create(r_obj), FadeIn(r_dot), FadeIn(r_lbl), run_time=4.0)

        # Animate a point sweeping along the boundary in BOTH spaces simultaneously!
        t_gp = ValueTracker(0.55)

        def make_gp_sync():
            xv = t_gp.get_value()
            yv = (4.0 - xv) / 2.0
            uv = math.log(xv)
            vv = math.log(yv)
            obj_val = 1.0 / (xv * yv)
            at_opt = abs(xv - 2.0) < 0.08
            col = MINT if at_opt else GOLD
            g = VGroup()
            g.add(Dot(ptl(xv, yv), radius=0.10, color=col))
            g.add(Dot(ptr(uv, vv), radius=0.10, color=col))
            g.add(Text(f"x={xv:.2f}, y={yv:.2f}  ⇒  1/(xy) = {obj_val:.2f}" + (" ★ MIN!" if at_opt else ""), font=SANS, font_size=19, color=col).move_to([0, 2.95, 0]))
            return g

        gp_dyn = always_redraw(make_gp_sync)
        self.add(gp_dyn)
        self.play(t_gp.animate.set_value(3.45), run_time=10.0, rate_func=smooth)
        self.wait(2.5)
        self.play(t_gp.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        self.wait(13.2)

        self.remove(gp_dyn)
        self.play(FadeOut(Group(cap1, card1, l_title, l_tri, l_hyp, l_dot, l_lbl, mid_arr, mid_t, r_title, r_fill, r_bnd, r_obj, r_dot, r_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Exercise 2 — OLS vs Robust Huber Least Squares
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bài tập 2 · Bình phương tối thiểu (OLS) vs. Huber bền vững", color=CYAN, size=22, y=4.05)
        card2 = badge_box([
            ("Khi dữ liệu có điểm ngoại lai (outlier ở x = 5, y = 0.4):", GOLD, 21),
            ("• OLS phạt u²: sai số lớn bị bình phương ⇒ kéo sụp đường hồi quy!", CORAL, 20),
            ("• Huber φ(u): bậc hai khi |u| ≤ M, tuyến tính 2M|u|−M² khi |u| > M.", MINT, 20),
            ("• Huber vẫn LỒI hoàn toàn nhưng giữ vững xu hướng thật của dữ liệu!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x, y):
            sx = -2.25 + (x - 0.5) * (4.5 / 5.0)
            sy = -1.65 + y * 0.72
            return np.array([sx, sy, 0.0])

        ax2_x = Arrow(pt2(0.5, 0), pt2(5.5, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax2_y = Arrow(pt2(0.5, 0), pt2(0.5, 5.4), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)

        pts_grp = VGroup()
        for i, (xv, yv) in enumerate(zip(XS_DATA, YS_DATA)):
            col = CORAL if i == 4 else WHITE
            pts_grp.add(Dot(pt2(xv, yv), radius=0.11 if i == 4 else 0.09, color=col))
        out_lbl = Text("Ngoại lai!", font=SANS, font_size=18, color=CORAL).next_to(pt2(5.0, 0.4), UP, buff=0.18)

        ols_line = Line(pt2(0.7, SLOPE_OLS * 0.7 + INT_OLS), pt2(5.3, SLOPE_OLS * 5.3 + INT_OLS), color=CORAL, stroke_width=4.0)
        ols_lbl = Text("OLS (bị kéo lệch!)", font=SANS, font_size=18, color=CORAL).move_to(pt2(3.8, 1.55))

        hub_line = Line(pt2(0.7, SLOPE_HUB * 0.7 + INT_HUB), pt2(5.3, SLOPE_HUB * 5.3 + INT_HUB), color=MINT, stroke_width=4.4)
        hub_lbl = Text("Huber LS (Bền vững ✓)", font=SANS, font_size=18, color=MINT).move_to(pt2(3.1, 4.35))

        self.play(Create(ax2_x), Create(ax2_y), FadeIn(pts_grp), FadeIn(out_lbl), run_time=2.5)
        self.wait(2.0)
        self.play(Create(ols_line), FadeIn(ols_lbl), run_time=4.0)
        self.wait(3.5)
        self.play(Create(hub_line), FadeIn(hub_lbl), run_time=4.0)
        self.wait(23.6)

        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, pts_grp, out_lbl, ols_line, ols_lbl, hub_line, hub_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Exercise 4 — Markowitz QP & Efficient Frontier
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bài tập 4 · Danh mục Markowitz (QP) & Đường biên hiệu quả", color=PINK, size=22, y=4.05)
        card3 = badge_box([
            ("min ½ xᵀΣx  s.t.  μᵀx ≥ r,  1ᵀx = 1,  x ≥ 0  (Σ ≻ 0 ⇒ QP lồi!)", GOLD, 20),
            ("• Phương sai tối ưu σ²(r) = (Cr² − 2Br + A)/(AC − B²): nhánh hyperbol!", CYAN, 19),
            ("• Tăng lợi suất mục tiêu r ⇒ điểm tối ưu trượt lên đường biên hiệu quả.", MINT, 20),
            ("• Đánh đổi kinh điển: muốn lợi suất cao hơn phải chấp nhận rủi ro σ cao hơn!", WHITE, 19),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Plot (risk sigma in [0.05, 0.35], return r in [0.04, 0.22])
        def pt3(sig, ret):
            sx = -2.15 + ((sig - 0.05) / 0.30) * 4.3
            sy = -1.65 + ((ret - 0.04) / 0.18) * 3.85
            return np.array([sx, sy, 0.0])

        def sig_of_r(r):
            return math.sqrt(0.0085 + 2.8 * (r - 0.08) ** 2)

        ax3_x = Arrow(pt3(0.05, 0.04), pt3(0.36, 0.04), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax3_y = Arrow(pt3(0.05, 0.04), pt3(0.05, 0.225), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lx3 = Text("Rủi ro σ", font=SANS, font_size=18, color=WHITE).next_to(ax3_x.get_end(), DOWN, buff=0.14).shift(LEFT * 0.3)
        ly3 = Text("Lợi suất r", font=SANS, font_size=18, color=WHITE).next_to(ax3_y.get_end(), RIGHT, buff=0.12)

        rs_low = np.linspace(0.05, 0.08, 25)
        rs_hi = np.linspace(0.08, 0.21, 70)
        low_curve = VMobject(color=WHITE, stroke_opacity=0.35, stroke_width=2.4).set_points_smoothly([pt3(sig_of_r(r), r) for r in rs_low])
        eff_curve = VMobject(color=MINT, stroke_width=4.6).set_points_smoothly([pt3(sig_of_r(r), r) for r in rs_hi])
        eff_lbl = Text("Biên hiệu quả", font=SANS, font_size=18, color=MINT).move_to(pt3(0.24, 0.19))

        self.play(Create(ax3_x), Create(ax3_y), FadeIn(lx3), FadeIn(ly3), Create(low_curve), Create(eff_curve), FadeIn(eff_lbl), run_time=2.4)

        r_tr = ValueTracker(0.08)

        def make_marko():
            rv = r_tr.get_value()
            sv = sig_of_r(rv)
            p = pt3(sv, rv)
            g = VGroup()
            g.add(DashedLine(pt3(0.05, rv), p, color=GOLD, stroke_width=2.0))
            g.add(DashedLine(pt3(sv, 0.04), p, color=CYAN, stroke_width=2.0))
            g.add(Dot(p, radius=0.16, color=GOLD).set_opacity(0.35))
            g.add(Dot(p, radius=0.095, color=GOLD))
            g.add(Text(f"Mục tiêu r = {rv*100:.1f}%  ⇒  Rủi ro tối thiểu σ = {sv*100:.1f}%", font=SANS, font_size=19, color=GOLD).move_to([0, 2.95, 0]))
            return g

        mk_dyn = always_redraw(make_marko)
        self.add(mk_dyn)
        self.play(r_tr.animate.set_value(0.20), run_time=12.0, rate_func=smooth)
        self.wait(21.2)

        self.remove(mk_dyn)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_y, lx3, ly3, low_curve, eff_curve, eff_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Exercises 7 & 10 — Robust Uncertainty & LP Duality
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bài tập 7 & 10 · Tối ưu Bền vững (Box vs Ellipsoid) & Đối ngẫu", color=LAVENDER, size=21, y=4.05)
        card4 = badge_box([
            ("Hai công cụ nâng cao khép lại Chương 01:", GOLD, 22),
            ("• Bền vững: Bất định Hình hộp (ℓ₁ → LP) bảo thủ hơn Ellipsoid (ℓ₂ → SOCP).", CYAN, 19),
            ("• Đối ngẫu LP: gốc min cᵀx (p*) và đối ngẫu max bᵀν (d*).", MINT, 20),
            ("• Đối ngẫu yếu d* ≤ p* luôn đúng; khi khả thi LP đạt đối ngẫu mạnh d* = p*!", PINK, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Top half: Box vs Ellipsoid uncertainty sets; Bottom half: Primal p* vs Dual d* gap closing
        box_u = Square(side_length=1.45, fill_color=CORAL, fill_opacity=0.20, stroke_color=CORAL, stroke_width=2.8).move_to([-1.35, 1.45, 0])
        box_t = Text("Hình hộp (LP)\nBảo thủ nhất", font=SANS, font_size=16, color=CORAL).move_to([-1.35, 1.45, 0])
        ell_u = Circle(radius=0.72, fill_color=CYAN, fill_opacity=0.22, stroke_color=CYAN, stroke_width=2.8).move_to([1.35, 1.45, 0])
        ell_t = Text("Ellipsoid (SOCP)\nCân bằng", font=SANS, font_size=16, color=CYAN).move_to([1.35, 1.45, 0])

        self.play(FadeIn(box_u), FadeIn(box_t), FadeIn(ell_u), FadeIn(ell_t), run_time=2.5)

        # Bottom duality gap bar closing d* -> p*
        gap_tr = ValueTracker(0.0)
        d_line = Line([-2.3, -0.85, 0], [2.3, -0.85, 0], color=WHITE, stroke_opacity=0.4, stroke_width=2.2)
        self.play(Create(d_line), run_time=1.0)

        def make_duality():
            s = gap_tr.get_value()
            xd = -1.8 + 1.8 * s
            xp = 1.8 - 1.8 * s
            g = VGroup()
            g.add(Line([xd, -0.85, 0], [xp, -0.85, 0], color=GOLD, stroke_width=6.0))
            g.add(Dot([xd, -0.85, 0], radius=0.10, color=MINT))
            g.add(Dot([xp, -0.85, 0], radius=0.10, color=PINK))
            g.add(Text("d* (Đối ngẫu)", font=SANS, font_size=17, color=MINT).move_to([xd - 0.1, -1.35, 0]))
            g.add(Text("p* (Gốc)", font=SANS, font_size=17, color=PINK).move_to([xp + 0.1, -0.35, 0]))
            lbl = "ĐỐI NGẪU MẠNH: d* = p*!" if s > 0.96 else "Đối ngẫu yếu: d* ≤ p*"
            g.add(Text(lbl, font=SANS, font_size=20, color=GOLD if s > 0.96 else WHITE).move_to([0, -1.85, 0]))
            return g

        du_dyn = always_redraw(make_duality)
        self.add(du_dyn)
        self.play(gap_tr.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(18.1)

        self.remove(du_dyn)
        self.play(FadeOut(Group(cap4, card4, box_u, box_t, ell_u, ell_t, d_line)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bài 01-07 Thực hành Chương 01", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Phép đổi biến logarit u = ln x biến GP thành bài toán lồi chuẩn.", GOLD, 21),
            ("2. Hàm mất mát Huber lồi giúp hồi quy bền vững trước ngoại lai.", CYAN, 21),
            ("3. Markowitz QP tạo đường biên hiệu quả hyperbol σ(r).", MINT, 21),
            ("4. Bền vững: Box → LP, Ellipsoid → SOCP; Đối ngẫu LP: d* = p*.", PINK, 21),
            ("5. Hoàn tất Chương 01 (8/8 bài) · Sẵn sàng bước sang Chương 02!", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
