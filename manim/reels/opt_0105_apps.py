"""Manim 3D-neon reel (>= 3 min): Chapter 01-05 Recent Applications (2022-2026) — Chinchilla, SPO+ & Fairness Constraints.
Lesson: 01-05 Ứng dụng và phát triển gần đây (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-05 ────────────────────────────────
# Chinchilla compute-optimal scaling: C = 6*N*D = 6e18 FLOPs, D* = 20*N*
# => 120*N^2 = 6e18 => N^2 = 5e16 => N* = sqrt(5)*1e8 ≈ 2.236e8 (224M), D* ≈ 4.472e9 (4.47B)
C_BUDGET = 6.0e18
N_STAR = math.sqrt(C_BUDGET / 120.0)
D_STAR = 20.0 * N_STAR
assert abs(N_STAR / 1e8 - 2.2360679775) < 1e-5
assert abs(D_STAR / 1e9 - 4.472135955) < 1e-5
assert abs(6.0 * N_STAR * D_STAR - C_BUDGET) / C_BUDGET < 1e-9

# Undertrained example from lesson: N_bad = 900M => D_bad = C / (6*9e8) ≈ 1.111B
N_BAD = 9.0e8
D_BAD = C_BUDGET / (6.0 * N_BAD)
assert abs(D_BAD / 1e9 - 1.111111) < 1e-3

# Chinchilla parametric loss (Hoffmann et al. 2022) illustrative scaling: L(N,D) = E + A/N^a + B/D^b
def chinchilla_loss(N, D):
    return 1.69 + 406.4 / (N ** 0.34) + 410.7 / (D ** 0.28)

assert chinchilla_loss(N_STAR, D_STAR) < chinchilla_loss(N_BAD, D_BAD)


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


class OptCh01Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=105)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~46s): Chinchilla Compute-Optimal Scaling C = 6ND
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · BÀI 01-05 · ỨNG DỤNG HIỆN ĐẠI 2022–2026", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tối ưu hóa trong AI 2022–2026", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Chinchilla · SPO+ · Công bằng", size=41, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Mặt trận 1 · Luật Chinchilla (NeurIPS 2022): min L(N, D) với 6ND = C", color=GOLD, size=21, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Ngân sách C = 6 × 10¹⁸ FLOPs · Tỷ lệ vàng Chinchilla: D* ≈ 20 N*", GOLD, 20),
            ("• 120 N² = 6×10¹⁸ ⇒ N* ≈ 224 triệu tham số, D* ≈ 4.47 tỷ token!", MINT, 20),
            ("• Sai lầm thiếu dữ liệu: N = 900M, D = 1.1B ⇒ hàm mất mát cao hơn!", CORAL, 20),
            ("• Chinchilla 70B (1.4T token) vượt Gopher 280B (67.5% MMLU)!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(card1), run_time=1.2)

        # Log-log plot: u = log10(N) in [7.5, 9.5], v = log10(D) in [8.5, 10.5]
        def pt1(logN, logD):
            sx = -2.2 + (logN - 7.5) * (4.4 / 2.0)
            sy = -1.75 + (logD - 8.5) * (4.0 / 2.0)
            return np.array([sx, sy, 0.0])

        ax1_x = Arrow(pt1(7.5, 8.5), pt1(9.6, 8.5), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax1_y = Arrow(pt1(7.5, 8.5), pt1(7.5, 10.6), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lx1 = Text("log₁₀ N (tham số)", font=SANS, font_size=17, color=WHITE).next_to(ax1_x.get_end(), DOWN, buff=0.14).shift(LEFT * 0.55)
        ly1 = Text("log₁₀ D (token)", font=SANS, font_size=17, color=WHITE).next_to(ax1_y.get_end(), RIGHT, buff=0.12)

        # Iso-FLOP budget line: logN + logD = 18.0
        b_line = Line(pt1(7.7, 10.3), pt1(9.3, 8.7), color=CYAN, stroke_width=4.0)
        b_lbl = Text("6ND = 6×10¹⁸ FLOPs", font=SANS, font_size=18, color=CYAN).move_to(pt1(8.95, 9.55))

        # Optimal ratio ray: logD = logN + log10(20) ≈ logN + 1.301
        r_line = DashedLine(pt1(7.6, 8.901), pt1(9.1, 10.401), color=MINT, stroke_width=2.8)
        r_lbl = Text("D = 20 N", font=SANS, font_size=18, color=MINT).move_to(pt1(8.85, 10.32))

        # Illustrative convex iso-loss contour around (log10(N*), log10(D*))
        ln_star = math.log10(N_STAR)
        ld_star = math.log10(D_STAR)
        iso_ell = Ellipse(width=1.45, height=0.82, color=LAVENDER, stroke_width=2.2, stroke_opacity=0.65).rotate(-math.pi / 4.0).move_to(pt1(ln_star + 0.16, ld_star + 0.16))

        self.play(
            Create(ax1_x), Create(ax1_y), FadeIn(lx1), FadeIn(ly1),
            Create(b_line), FadeIn(b_lbl), Create(r_line), FadeIn(r_lbl), Create(iso_ell),
            run_time=2.5,
        )

        # Slide point from undertrained (N=900M, logN=8.954) up to Chinchilla optimum (N*=224M, logN=8.349)
        ln_tr = ValueTracker(math.log10(N_BAD))

        def make_chin_dot():
            ln = ln_tr.get_value()
            ld = 18.0 - ln
            nv = 10.0 ** ln
            dv = 10.0 ** ld
            lv = chinchilla_loss(nv, dv)
            p = pt1(ln, ld)
            at_opt = abs(ln - ln_star) < 0.04
            col = MINT if at_opt else CORAL
            g = VGroup()
            g.add(Dot(p, radius=0.17, color=col).set_opacity(0.35))
            g.add(Dot(p, radius=0.095, color=col))
            st = Text(
                f"N = {nv/1e6:.0f}M  |  D = {dv/1e9:.2f}B  |  Loss = {lv:.3f}" + (" ★" if at_opt else ""),
                font=SANS, font_size=19, color=col,
            ).move_to([0, 2.95, 0])
            g.add(st)
            return g

        ch_dyn = always_redraw(make_chin_dot)
        self.add(ch_dyn)
        self.wait(3.0)
        self.play(ln_tr.animate.set_value(ln_star), run_time=14.0, rate_func=smooth)
        self.wait(22.5)

        self.remove(ch_dyn)
        self.play(FadeOut(Group(cap1, card1, ax1_x, ax1_y, lx1, ly1, b_line, b_lbl, r_line, r_lbl, iso_ell)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Predict-then-Optimize & Convex Surrogate SPO+
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Mặt trận 2 · Predict-then-Optimize & Hàm thay thế lồi SPO+", color=CYAN, size=22, y=4.05)
        card2 = badge_box([
            ("Elmachtoub & Grigas (2022): Dự báo ĉ → Giải LP min_{z∈Z} ĉᵀz", GOLD, 20),
            ("• Sai số MSE nhỏ nhưng băng qua ranh giới nón ⇒ nhảy sai đỉnh z*!", CORAL, 20),
            ("• Sai số MSE lớn hơn nhưng cùng góc nón ⇒ giữ ĐÚNG quyết định!", MINT, 20),
            ("• SPO+ thay hàm mất mát quyết định rời rạc bằng chặn trên LỒI!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        orig = np.array([0.0, 0.2, 0.0])
        # Convex decision polytope Z
        z_verts = [
            orig + np.array([-1.6, -1.2, 0]),
            orig + np.array([1.5, -1.3, 0]),
            orig + np.array([1.9, 0.6, 0]),
            orig + np.array([0.0, 1.55, 0]),
            orig + np.array([-1.7, 0.5, 0]),
        ]
        z_poly = Polygon(*z_verts, fill_color=TEAL, fill_opacity=0.22, stroke_color=TEAL, stroke_width=3.0)
        v_opt = z_verts[3]   # (0, 1.55) true optimal vertex for minimizing c^T z (i.e. -c points up)
        v_wrong = z_verts[2] # (1.9, 0.6) wrong vertex when direction tilts right

        d_true = Dot(v_opt, radius=0.11, color=MINT)
        l_true = Text("z*(c) ĐÚNG", font=SANS, font_size=18, color=MINT).next_to(d_true, UP, buff=0.15)
        d_wr = Dot(v_wrong, radius=0.10, color=CORAL)
        l_wr = Text("z*(ĉ₁) SAI!", font=SANS, font_size=18, color=CORAL).next_to(d_wr, RIGHT, buff=0.12)

        self.play(FadeIn(z_poly), FadeIn(d_true), FadeIn(l_true), FadeIn(d_wr), FadeIn(l_wr), run_time=2.2)

        # Animate sweeping predicted direction -c_hat angle from true (pi/2) across critical boundary (~0.45 rad right)
        ang_tr = ValueTracker(math.pi / 2.0)

        def make_spo():
            a = ang_tr.get_value()
            # Critical normal of edge v_opt -> v_wrong
            edge = v_wrong - v_opt
            # Inward/outward normal pointing up-right: (-edge[1], edge[0]) normalized
            crit_ang = math.atan2(edge[0], -edge[1])  # ~1.10 rad
            is_right = a > crit_ang
            col = MINT if is_right else CORAL
            tip = orig + np.array([math.cos(a) * 1.65, math.sin(a) * 1.65, 0])
            g = VGroup()
            # True direction -c (dashed gold)
            g.add(Arrow(orig, orig + UP * 1.55, buff=0, color=GOLD, stroke_width=3.2))
            g.add(Arrow(orig, tip, buff=0, color=col, stroke_width=5.0))
            chosen = v_opt if is_right else v_wrong
            g.add(Circle(radius=0.22, color=col, stroke_width=3.2).move_to(chosen))
            msg = "Cùng nón tối ưu ⇒ Regret = 0!" if is_right else "Băng ranh giới ⇒ NHẢY ĐỈNH SAI!"
            g.add(Text(msg, font=SANS, font_size=20, color=col).move_to([0, 2.95, 0]))
            return g

        spo_dyn = always_redraw(make_spo)
        self.add(spo_dyn)
        self.wait(2.5)
        self.play(ang_tr.animate.set_value(0.62), run_time=9.0, rate_func=smooth)
        self.wait(4.5)
        self.play(ang_tr.animate.set_value(1.38), run_time=8.0, rate_func=smooth)
        self.wait(15.4)

        self.remove(spo_dyn)
        self.play(FadeOut(Group(cap2, card2, z_poly, d_true, l_true, d_wr, l_wr)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Fairness-Constrained Optimization (Fairlearn)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Mặt trận 3 · Công bằng thuật toán: |P(Ŷ=1|a) − P(Ŷ=1|a')| ≤ ε", color=PINK, size=21, y=4.05)
        card3 = badge_box([
            ("Agarwal et al. (2018) & Fairlearn: Công bằng là RÀNG BUỘC!", GOLD, 21),
            ("• min_h err(h)  s.t.  chênh lệch chọn giữa hai nhóm ≤ ε.", WHITE, 20),
            ("• Khi siết ngưỡng ε từ 0.30 xuống 0.04, miền khả thi thu hẹp...", CYAN, 20),
            ("• Bộ phân loại tối ưu trượt dọc đường biên Pareto (công bằng vs sai số)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Plot (disparity Δ in [0, 0.35], error in [0.08, 0.30])
        def pt3(disp, err):
            sx = -2.2 + (disp / 0.35) * 4.4
            sy = -1.75 + ((err - 0.06) / 0.24) * 3.9
            return np.array([sx, sy, 0.0])

        def pareto_err(disp):
            return 0.10 + 0.14 * math.exp(-8.5 * disp)

        ax3_x = Arrow(pt3(0, 0.06), pt3(0.36, 0.06), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, 0.06), pt3(0, 0.305), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lx3 = Text("Chênh lệch Δ", font=SANS, font_size=18, color=WHITE).next_to(ax3_x.get_end(), DOWN, buff=0.14).shift(LEFT * 0.4)
        ly3 = Text("Sai số err(h)", font=SANS, font_size=18, color=WHITE).next_to(ax3_y.get_end(), RIGHT, buff=0.12)

        ds3 = np.linspace(0.01, 0.34, 100)
        p_curve = VMobject(color=PINK, stroke_width=4.4).set_points_smoothly([pt3(d, pareto_err(d)) for d in ds3])
        p_lbl = Text("Biên Pareto", font=SANS, font_size=18, color=PINK).move_to(pt3(0.24, 0.15))

        self.play(Create(ax3_x), Create(ax3_y), FadeIn(lx3), FadeIn(ly3), Create(p_curve), FadeIn(p_lbl), run_time=2.2)

        eps_tr = ValueTracker(0.30)

        def make_fair():
            eps = eps_tr.get_value()
            x_bar = pt3(eps, 0.06)[0]
            x_left = pt3(0.0, 0.06)[0]
            w_band = max(0.05, x_bar - x_left)
            band = Rectangle(width=w_band, height=3.85, fill_color=TEAL, fill_opacity=0.18, stroke_width=0).move_to([(x_left + x_bar) / 2.0, 0.18, 0])
            wall = DashedLine([x_bar, -1.75, 0], [x_bar, 2.15, 0], color=CYAN, stroke_width=3.2)
            er = pareto_err(eps)
            p_opt = pt3(eps, er)
            g = VGroup(band, wall)
            g.add(Dot(p_opt, radius=0.16, color=GOLD).set_opacity(0.35))
            g.add(Dot(p_opt, radius=0.095, color=GOLD))
            g.add(Text(f"Ngưỡng ε = {eps:.2f}  ⇒  err(h*) = {er*100:.1f}%", font=SANS, font_size=21, color=GOLD).move_to([0, 2.95, 0]))
            return g

        fair_dyn = always_redraw(make_fair)
        self.add(fair_dyn)
        self.wait(2.5)
        self.play(eps_tr.animate.set_value(0.04), run_time=14.0, rate_func=smooth)
        self.wait(20.9)

        self.remove(fair_dyn)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_y, lx3, ly3, p_curve, p_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~30s): 4 Golden Questions for Reading Any ML/Opt Paper
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("4 câu hỏi vàng khi đọc bài báo Tối ưu hóa cho KHDL", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Chinchilla, SPO+ và Fairlearn đều trả lời đúng 4 câu hỏi Chương 01:", GOLD, 20),
            ("• 1. Biến quyết định thực sự là gì? (N, D hay w hay bộ phân loại h)", CYAN, 20),
            ("• 2. Mục tiêu gốc vs. hàm thay thế (surrogate) họ tối ưu là gì?", MINT, 20),
            ("• 3. Tập khả thi C & 4. Bài toán có lồi (hoặc có bài toán con lồi)?", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        qs = [
            ("1. Biến quyết định?", "N, D  |  trọng số w  |  h", CYAN, 1.85),
            ("2. Mục tiêu & Surrogate?", "Loss L(N,D)  |  SPO+  |  err(h)", GOLD, 0.85),
            ("3. Tập khả thi C?", "6ND = C  |  Đa diện Z  |  Δ ≤ ε", MINT, -0.15),
            ("4. Cấu trúc lồi?", "Thiết kế ngoài  |  SPO+ lồi  |  Quy về", PINK, -1.15),
        ]
        q_rows = VGroup()
        for qh, ex, col, cy in qs:
            box = RoundedRectangle(width=5.15, height=0.86, corner_radius=0.16, fill_color="#091d24", fill_opacity=0.92, stroke_color=col, stroke_width=2.2).move_to([0, cy, 0])
            t1 = Text(qh, font=SANS, font_size=18, color=col).move_to([0, cy + 0.19, 0])
            t2 = Text(ex, font=SANS, font_size=16, color=WHITE)
            if t2.width > 4.75:
                t2.scale_to_fit_width(4.75)
            t2.move_to([0, cy - 0.19, 0])
            r = VGroup(box, t1, t2)
            q_rows.add(r)
            self.play(FadeIn(r, shift=UP * 0.12), run_time=2.2)
            self.wait(1.0)

        self.wait(14.8)
        self.play(FadeOut(Group(cap4, card4, q_rows)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bài 01-05 Ứng dụng Hiện đại 2022–2026", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Chinchilla (2022): tối ưu (N, D) dưới 6ND = C ⇒ D* ≈ 20 N*.", GOLD, 21),
            ("2. Với C = 6×10¹⁸ FLOPs: N* ≈ 224M tham số, D* ≈ 4.47B token.", CYAN, 21),
            ("3. SPO+ (2022): thay mất mát quyết định LP bằng hàm thay thế lồi.", MINT, 21),
            ("4. Fairlearn: biến công bằng nhóm thành ràng buộc bất đẳng thức ≤ ε.", PINK, 20),
            ("5. Mọi bài báo AI hiện đại đều giải mã được qua 4 câu hỏi Chương 01!", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
