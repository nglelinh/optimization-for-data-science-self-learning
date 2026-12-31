"""Manim 3D-neon reel (>= 3 min): Practical Exercises on Canonical Problems.
Lesson: 05-10 Bai Tap Thuc Hanh (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 05-10 ───────────────────────────────────
# 1) Diet LP: min 2x1 + 3x2 s.t. 2x1 + x2 >= 10, x1 + 3x2 >= 12, x1,x2 >= 0
#    Vertices: (0, 10) -> 30, (12, 0) -> 24, (3.6, 2.8) -> 15.6
assert abs(2 * 3.6 + 2.8 - 10.0) < 1e-12
assert abs(3.6 + 3 * 2.8 - 12.0) < 1e-12
assert abs(2 * 3.6 + 3 * 2.8 - 15.6) < 1e-12

# 2) Markowitz QP: mu = (0.12, 0.10), Sigma = [[0.04, 0.01], [0.01, 0.09]]
#    At x1=0.5, x2=0.5: r=0.11, var = 0.25*0.04 + 0.5*0.01 + 0.25*0.09 = 0.0375, sig = 19.36%
#    Min var: x1 = (0.09 - 0.01) / (0.04 + 0.09 - 0.02) = 0.08/0.11 = 0.72727...
#    var_min = (0.04*0.09 - 0.01^2)/0.11 = 0.0035/0.11 = 0.031818 -> sig = 17.838%
x1_mv = 0.08 / 0.11
assert abs(x1_mv - 0.727272727) < 1e-6

# 4) Matrix Completion SDP: X = [[4, 2, x13], [2, 5, 1], [x13, 1, x33]] >= 0
#    det(X) = 16*x33 - (5*x13^2 - 4*x13 + 4) >= 0
#    min x33 at x13* = 0.4 -> x33* = (5*0.16 - 1.6 + 4)/16 = 3.2/16 = 0.2 -> tr(X*) = 9.2
assert abs((5 * 0.4**2 - 4 * 0.4 + 4.0) / 16.0 - 0.2) < 1e-12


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


def clear_vgroup(grp):
    for m in list(grp.submobjects):
        for sub in m.family_members_with_points():
            sub.points = np.zeros((0, 3))
        grp.remove(m)


class OptCh05Exercises(Scene):
    def construct(self):
        stars = make_starfield(90, seed=510)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI TẬP THỰC HÀNH", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Thực Hành 4 Bài Toán Chuẩn", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Khẩu Phần LP · Markowitz QP · SOCP · Hoàn Thiện Ma Trận SDP", size=25, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~46s): Diet LP (2 foods)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bài 1 · Khẩu phần LP:  min 2x₁ + 3x₂  s.t.  2x₁+x₂≥10, x₁+3x₂≥12", color=CYAN, size=20, y=4.08)
        card1 = badge_box([
            ("Giải hình học bài toán khẩu phần ăn tối thiểu chi phí:", GOLD, 20),
            ("• Đỉnh (0, 10): chi phí \$30.0  ·  Đỉnh (12, 0): chi phí \$24.0.", CYAN, 19),
            ("• Giao điểm (3.6, 2.8) — cả hai ràng buộc đều chặt: \$15.6 ★.", MINT, 19),
            ("• Quét đường mức 2x₁ + 3x₂ = c xuống tới đỉnh tối ưu (3.6, 2.8) ✓.", WHITE, 19),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        # Map (x1, x2) in [0, 14] x [0, 12] -> [-2.1, 2.2] x [-1.45, 2.15]
        def lp_pt(x1, x2):
            return np.array([-2.1 + (x1 / 14.0) * 4.3, -1.45 + (x2 / 12.0) * 3.6, 0.0])

        ax1 = Arrow(lp_pt(-0.5, 0), lp_pt(13.8, 0), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax2 = Arrow(lp_pt(0, -0.5), lp_pt(0, 11.8), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        feas_poly = Polygon(
            lp_pt(0, 10), lp_pt(3.6, 2.8), lp_pt(12, 0), lp_pt(13.5, 0), lp_pt(13.5, 11.5), lp_pt(0, 11.5),
            fill_color=CYAN, fill_opacity=0.22, stroke_color=CYAN, stroke_width=2.6,
        )
        v1 = Dot(lp_pt(0, 10), radius=0.09, color=GOLD)
        v2 = Dot(lp_pt(12, 0), radius=0.09, color=GOLD)
        v3 = Dot(lp_pt(3.6, 2.8), radius=0.12, color=MINT)
        lbl_v3 = Text("(3.6, 2.8)", font=SANS, font_size=15, color=MINT).next_to(v3, UP + RIGHT, buff=0.08)

        act1_bg = VGroup(ax1, ax2, feas_poly, v1, v2, v3, lbl_v3)
        self.play(FadeIn(act1_bg), run_time=2.5)

        c_tr = ValueTracker(34.0)
        lp_grp = VGroup()

        def redraw_lp():
            clear_vgroup(lp_grp)
            cv = c_tr.get_value()
            # Line 2x1 + 3x2 = cv -> x2 = (cv - 2*x1)/3
            pts = []
            for x1 in [0.0, 13.5]:
                x2 = (cv - 2.0 * x1) / 3.0
                if -0.5 <= x2 <= 11.8:
                    pts.append(lp_pt(x1, x2))
            if len(pts) < 2:
                pts = [lp_pt(0, min(11.5, cv / 3.0)), lp_pt(min(13.5, cv / 2.0), 0)]
            lp_grp.add(Line(pts[0], pts[1], color=GOLD, stroke_width=3.2))
            is_opt = abs(cv - 15.6) < 0.25
            col = MINT if is_opt else GOLD
            st = "TỐI ƯU (3.6, 2.8) ✓" if is_opt else "ĐANG HẠ CHI PHÍ"
            lp_grp.add(fit_readout(f"Chi phí c = 2x₁ + 3x₂ = {cv:.1f}  ·  {st}", col, y=-2.22, sz=18))

        lp_grp.add_updater(lambda m: redraw_lp())
        self.add(lp_grp)
        self.play(c_tr.animate.set_value(15.6), run_time=34.0, rate_func=smooth)
        self.play(Indicate(v3, color=MINT, scale_factor=1.4), run_time=3.5)
        self.wait(4.0)
        lp_grp.clear_updaters()
        clear_vgroup(lp_grp)
        self.remove(lp_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Bài 2 — Markowitz QP 2 Assets
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bài 2 · Markowitz QP:  min xᵀΣx  s.t.  x₁ + x₂ = 1,  x ≥ 0", color=LAVENDER, size=21, y=4.08)
        card2 = badge_box([
            ("Danh mục 2 tài sản μ = (12%, 10%), Σ = [[0.04, 0.01], [0.01, 0.09]]:", GOLD, 19),
            ("• Tại r = 11%: x* = (0.50, 0.50) cho độ lệch chuẩn σ = 19.4%.", CYAN, 19),
            ("• Danh mục phương sai cực tiểu: x₁* = 0.727, r = 11.45%, σ = 17.8% ★.", MINT, 19),
            ("• Nhánh trên (r ≥ 11.45%) là Đường biên Hiệu quả (Efficient Frontier) ✓.", PINK, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(
            FadeOut(act1_bg),
            Transform(cap1, cap2), Transform(card1, card2),
            run_time=2.0,
        )

        # Map (sigma_pct, r_pct) in [16, 31] x [9.8, 12.2] -> [-2.0, 2.2] x [-1.45, 2.15]
        def mk_pt(sig_pct, r_pct):
            px = -2.0 + ((sig_pct - 16.0) / 15.0) * 4.2
            py = -1.45 + ((r_pct - 9.8) / 2.4) * 3.6
            return np.array([px, py, 0.0])

        ax_s = Arrow([-2.15, -1.45, 0], [2.35, -1.45, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax_r = Arrow([-2.05, -1.55, 0], [-2.05, 2.25, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)

        def port_stats(x1):
            x2 = 1.0 - x1
            r = 12.0 * x1 + 10.0 * x2
            var = 0.04 * x1 * x1 + 2.0 * 0.01 * x1 * x2 + 0.09 * x2 * x2
            return math.sqrt(var) * 100.0, r

        x1s_lo = np.linspace(0.0, x1_mv, 30)
        x1s_hi = np.linspace(x1_mv, 1.0, 20)
        ineff_curve = VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly([mk_pt(*port_stats(v)) for v in x1s_lo])
        eff_curve = VMobject(color=MINT, stroke_width=4.2).set_points_smoothly([mk_pt(*port_stats(v)) for v in x1s_hi])
        mv_dot = Dot(mk_pt(*port_stats(x1_mv)), radius=0.11, color=MINT)
        mv_lbl = Text("Min Var (17.8%)", font=SANS, font_size=14, color=MINT).next_to(mv_dot, RIGHT, buff=0.08)

        act2_bg = VGroup(ax_s, ax_r, ineff_curve, eff_curve, mv_dot, mv_lbl)
        self.play(FadeIn(act2_bg), run_time=2.5)

        x1_mk = ValueTracker(0.0)
        mk_grp = VGroup()

        def redraw_mk():
            clear_vgroup(mk_grp)
            v = x1_mk.get_value()
            sp, rp = port_stats(v)
            p = mk_pt(sp, rp)
            col = MINT if v >= x1_mv - 0.02 else (CYAN if abs(v - 0.5) < 0.04 else CORAL)
            mk_grp.add(Dot(p, radius=0.11, color=GOLD))
            mk_grp.add(fit_readout(f"x₁={v:.2f}, x₂={1-v:.2f} · r={rp:.2f}% · σ={sp:.1f}%", col, y=-2.22, sz=18))

        mk_grp.add_updater(lambda m: redraw_mk())
        self.add(mk_grp)
        self.play(x1_mk.animate.set_value(1.0), run_time=24.0, rate_func=smooth)
        self.play(x1_mk.animate.set_value(x1_mv), run_time=12.0, rate_func=smooth)
        self.wait(4.0)
        mk_grp.clear_updaters()
        clear_vgroup(mk_grp)
        self.remove(mk_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Bài 3 — Robust LS SOCP vs Ridge
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bài 3 · Robust LS SOCP:  min ‖Ax − b‖₂ + 0.1‖x‖₂", color=GOLD, size=21, y=4.08)
        card3 = badge_box([
            ("So sánh Ridge QP và Bình phương tối thiểu bền vững SOCP:", GOLD, 19),
            ("• Nghiệm OLS (không chính quy): (1.360, 1.040).", WHITE, 19),
            ("• Ridge QP (‖Ax−b‖₂² + λ‖x‖₂²): x_ridge ≈ (1.331, 0.995).", CYAN, 19),
            ("• SOCP (‖Ax−b‖₂ + 0.1‖x‖₂): x* ≈ (1.326, 0.983), f* ≈ 0.743 ✓.", MINT, 19),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeOut(act2_bg),
            Transform(cap1, cap3), Transform(card1, card3),
            run_time=2.0,
        )

        # Zoomed neighborhood [1.26, 1.38] x [0.94, 1.06]
        def r_pt(x1, x2):
            px = -1.9 + ((x1 - 1.26) / 0.12) * 3.8
            py = -1.2 + ((x2 - 0.94) / 0.12) * 3.1
            return np.array([px, py, 0.0])

        ols_p = r_pt(1.360, 1.040)
        rid_p = r_pt(1.331, 0.995)
        soc_p = r_pt(1.326, 0.983)

        d_ols = Dot(ols_p, radius=0.10, color=CORAL)
        d_rid = Dot(rid_p, radius=0.10, color=CYAN)
        d_soc = Dot(soc_p, radius=0.12, color=MINT)
        l_ols = Text("OLS (1.360, 1.040)", font=SANS, font_size=15, color=CORAL).next_to(d_ols, UP + LEFT, buff=0.06)
        l_rid = Text("Ridge (1.331, 0.995)", font=SANS, font_size=15, color=CYAN).next_to(d_rid, RIGHT, buff=0.10)
        l_soc = Text("SOCP (1.326, 0.983)", font=SANS, font_size=15, color=MINT).next_to(d_soc, DOWN, buff=0.12)
        shrink_arr = Arrow(ols_p, soc_p, buff=0.14, color=GOLD, stroke_width=2.6)

        act3_bg = VGroup(d_ols, d_rid, d_soc, l_ols, l_rid, l_soc, shrink_arr)
        self.play(FadeIn(act3_bg), run_time=2.5)

        t_soc = ValueTracker(0.0)
        soc_grp = VGroup()

        def redraw_soc():
            clear_vgroup(soc_grp)
            t = t_soc.get_value()
            cur_x1 = 1.360 * (1 - t) + 1.326 * t
            cur_x2 = 1.040 * (1 - t) + 0.983 * t
            cur_f = 0.785 * (1 - t) + 0.743 * t
            p = r_pt(cur_x1, cur_x2)
            soc_grp.add(Circle(radius=0.22 + 0.35 * (1 - t), color=GOLD, stroke_width=2.2).move_to(p))
            soc_grp.add(Dot(p, radius=0.10, color=GOLD))
            st = "NGHIỆM BỀN VỮNG SOCP ✓" if t > 0.95 else "CO RÚT BẰNG NÓN ℓ₂"
            soc_grp.add(fit_readout(f"x=({cur_x1:.3f}, {cur_x2:.3f}) · f={cur_f:.3f} · {st}", MINT if t > 0.95 else GOLD, y=-2.22, sz=18))

        soc_grp.add_updater(lambda m: redraw_soc())
        self.add(soc_grp)
        self.play(t_soc.animate.set_value(1.0), run_time=34.0, rate_func=smooth)
        self.wait(4.0)
        soc_grp.clear_updaters()
        clear_vgroup(soc_grp)
        self.remove(soc_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~44s): Bài 4 — 3x3 Matrix Completion SDP
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bài 4 · Hoàn thiện ma trận SDP:  min tr(X) = 9 + x₃₃,  X ≽ 0", color=MINT, size=20, y=4.08)
        card4 = badge_box([
            ("X = [[4, 2, x₁₃], [2, 5, 1], [x₁₃, 1, x₃₃]] ≽ 0:", GOLD, 20),
            ("• Điều kiện det(X) ≥ 0  ⟺  16·x₃₃ ≥ 5·x₁₃² − 4·x₁₃ + 4.", CYAN, 19),
            ("• Đạo hàm bằng 0 tại x₁₃* = 0.4  →  x₃₃* = 0.20,  tr(X*) = 9.20 ★.", MINT, 19),
            ("• Tại nghiệm tối ưu, det(X*) = 0 (nằm đúng trên biên nón S₊³) ✓.", PINK, 19),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeOut(act3_bg),
            Transform(cap1, cap4), Transform(card1, card4),
            run_time=2.0,
        )

        # Map (x13, x33) in [-0.6, 1.4] x [0.0, 0.7] -> [-2.0, 2.2] x [-1.45, 2.0]
        def s_pt(x13, x33):
            px = -2.0 + ((x13 + 0.6) / 2.0) * 4.2
            py = -1.45 + (x33 / 0.7) * 3.45
            return np.array([px, py, 0.0])

        ax_s1 = Arrow(s_pt(-0.65, 0), s_pt(1.45, 0), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax_s2 = Arrow(s_pt(0, -0.05), s_pt(0, 0.72), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)

        def x33_bound(x13):
            return (5.0 * x13 * x13 - 4.0 * x13 + 4.0) / 16.0

        xs13 = np.linspace(-0.5, 1.3, 50)
        parab_pts = [s_pt(v, x33_bound(v)) for v in xs13]
        parab_poly = Polygon(*(parab_pts + [s_pt(1.3, 0.7), s_pt(-0.5, 0.7)]), fill_color=MINT, fill_opacity=0.22, stroke_color=MINT, stroke_width=3.2)
        opt_s_dot = Dot(s_pt(0.4, 0.2), radius=0.11, color=MINT)
        opt_s_lbl = Text("(0.4, 0.2) · tr=9.2", font=SANS, font_size=15, color=MINT).next_to(opt_s_dot, DOWN, buff=0.12)

        act4_bg = VGroup(ax_s1, ax_s2, parab_poly, opt_s_dot, opt_s_lbl)
        self.play(FadeIn(act4_bg), run_time=2.2)

        x13_tr = ValueTracker(-0.45)
        sdp_grp = VGroup()

        def redraw_sdp4():
            clear_vgroup(sdp_grp)
            v = x13_tr.get_value()
            y_b = x33_bound(v)
            p = s_pt(v, y_b)
            sdp_grp.add(Dot(p, radius=0.11, color=GOLD))
            sdp_grp.add(DashedLine(p, s_pt(v, 0), color=PINK, stroke_width=1.8))
            is_opt = abs(v - 0.4) < 0.03
            col = MINT if is_opt else GOLD
            st = "TỐI ƯU det(X*)=0 ✓" if is_opt else "TRÊN BIÊN S₊³"
            sdp_grp.add(fit_readout(f"x₁₃={v:+.2f} · x₃₃={y_b:.3f} · tr(X)={9.0+y_b:.3f} · {st}", col, y=-2.22, sz=18))

        sdp_grp.add_updater(lambda m: redraw_sdp4())
        self.add(sdp_grp)
        self.play(x13_tr.animate.set_value(1.2), run_time=19.0, rate_func=smooth)
        self.play(x13_tr.animate.set_value(0.4), run_time=14.0, rate_func=smooth)
        self.wait(4.0)
        sdp_grp.clear_updaters()
        clear_vgroup(sdp_grp)
        self.remove(sdp_grp)

        # ══════════════════════════════════════════════════════════════════
        # SUMMARY (~10s): 4-Problem Summary Card
        # ══════════════════════════════════════════════════════════════════
        self.play(FadeOut(act4_bg), FadeOut(stage), FadeOut(cap1), FadeOut(card1), run_time=1.4)

        sum_cap = view_caption("Tóm tắt cốt lõi · Đáp án chuẩn xác 4 bài thực hành", color=GOLD, size=24, y=3.75)
        sum_box = badge_box([
            ("1. Khẩu phần LP:  x* = (3.6, 2.8),  chi phí tối thiểu = \$15.6.", CYAN, 20),
            ("2. Markowitz QP:  x₁* = 0.727 (min var σ = 17.8%),  r ≥ 11.45%.", LAVENDER, 20),
            ("3. Robust LS SOCP:  x* ≈ (1.326, 0.983),  f* ≈ 0.743.", GOLD, 20),
            ("4. Matrix Completion SDP:  x₁₃* = 0.4,  x₃₃* = 0.2,  tr(X*) = 9.2.", MINT, 20),
        ], y=0.45, w=8.3, h=3.85, accent=GOLD)

        self.play(FadeIn(sum_cap), FadeIn(sum_box), run_time=2.5)
        self.wait(6.5)
