"""Manim 3D-neon reel (>= 3 min): Chapter 06-11 Practical Exercises.
Lesson: 06-11 Worked exercises: Heavy Ball vs GD, semilogy slopes, Coordinate Descent, LASSO prox, 3D Ex 1.
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-11 ──────────────────────────────
# Ex 1: Q = diag(1, 4, 10), t = 2/11, rho = 9/11
t_ex1 = 2.0 / 11.0
rho_ex1 = 9.0 / 11.0
x0_ex1 = np.array([1.0, 1.0, 1.0])
x1_ex1 = x0_ex1 - t_ex1 * np.array([1.0, 4.0, 10.0])
assert np.allclose(x1_ex1, [9 / 11, 3 / 11, -9 / 11])

# Ex 2: f(x) = x1^2 + 9*x2^2, kappa = 9, t = 0.1, beta = 0.25
# GD: rho = 0.8, HB: rho = 0.5
assert abs((9 - 1) / (9 + 1) - 0.8) < 1e-12
assert abs(((3 - 1) / (3 + 1)) ** 2 - 0.25) < 1e-12

# Ex 4: LASSO S_1([2, -1, 0.5]) = [1, 0, 0]
assert max(0, 2 - 1) == 1 and max(0, 1 - 1) == 0 and max(0, 0.5 - 1) == 0

# Ex 5: Coordinate descent -> x* = (8/7, 5/7)
assert abs(2 * (8 / 7) + (5 / 7) - 3.0) < 1e-12
assert abs((8 / 7) + 4 * (5 / 7) - 4.0) < 1e-12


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


class OptCh06Exercises(Scene):
    def construct(self):
        stars = make_starfield(90, seed=699)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-11", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bài Tập Thực Hành Tối Ưu", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Heavy Ball · Semilogy · LASSO · Coordinate Descent", size=26, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Bài tập 2 — GD (ρ=0.8) vs Heavy Ball (β=0.25, ρ=0.5)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bài 2 · f(x) = x₁² + 9x₂² (κ = 9): GD (0.8ᵏ) vs Heavy Ball (0.5ᵏ)", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Xuất phát từ x⁽⁰⁾ = (3, 1)ᵀ với bước tối ưu t = 2/(2+18) = 0.1:", GOLD, 20),
            ("• GD chuẩn:  x⁽¹⁾=(2.4, −0.8),  x⁽²⁾=(1.92, 0.64) — co ρ = 0.8.", CORAL, 20),
            ("• Heavy Ball (β = 0.25):  x⁽³⁾ = (1.416, −0.152) — triệt tiêu dao động!", MINT, 20),
            ("• Tốc độ hội tụ co 0.5 thay vì 0.8 (nhanh hơn ~3.1 lần!).", CYAN, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x1, x2):
            return np.array([x1 * 0.72, 0.35 + x2 * 1.45, 0.0])

        th_e = np.linspace(0, 2 * math.pi, 64)
        ell1 = VGroup()
        for c in (1.5, 6.0, 15.0):
            rx = math.sqrt(c)
            ry = math.sqrt(c / 9.0)
            pts = [pt1(rx * math.cos(t), ry * math.sin(t)) for t in th_e]
            ell1.add(VMobject(color=TEAL, stroke_width=2.0, stroke_opacity=0.45).set_points_smoothly(pts))
        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(ell1), FadeIn(card1), run_time=2.2,
        )

        # Precompute 12 steps of GD and HB
        gd_pts = [np.array([3.0, 1.0])]
        xg = np.array([3.0, 1.0])
        for _ in range(12):
            xg = xg - 0.1 * np.array([2 * xg[0], 18 * xg[1]])
            gd_pts.append(xg.copy())

        hb_pts = [np.array([3.0, 1.0]), np.array([2.4, -0.8])]
        xh_prev = np.array([3.0, 1.0])
        xh_cur = np.array([2.4, -0.8])
        for _ in range(11):
            g = np.array([2 * xh_cur[0], 18 * xh_cur[1]])
            xh_next = xh_cur - 0.1 * g + 0.25 * (xh_cur - xh_prev)
            xh_prev, xh_cur = xh_cur, xh_next
            hb_pts.append(xh_cur.copy())

        k1_tr = ValueTracker(0.0)

        def make_ex2_race():
            kv = k1_tr.get_value()
            ki = min(11, int(kv))
            fr = kv - ki
            cg = gd_pts[ki] * (1 - fr) + gd_pts[ki + 1] * fr
            ch = hb_pts[ki] * (1 - fr) + hb_pts[ki + 1] * fr
            pg = [pt1(p[0], p[1]) for p in gd_pts[:ki + 1]] + [pt1(cg[0], cg[1])]
            ph = [pt1(p[0], p[1]) for p in hb_pts[:ki + 1]] + [pt1(ch[0], ch[1])]
            lg = VMobject(color=CORAL, stroke_width=3.2).set_points_as_corners(pg)
            lh = VMobject(color=MINT, stroke_width=3.8).set_points_as_corners(ph)
            dg = Dot(pg[-1], radius=0.085, color=CORAL)
            dh = Dot(ph[-1], radius=0.095, color=MINT)
            read = fit_readout(f"k = {kv:.1f}  ·  ‖GD‖={np.linalg.norm(cg):.2f}   |   ‖HeavyBall‖={np.linalg.norm(ch):.3f}", GOLD)
            return VGroup(lg, lh, dg, dh, read)

        e2_obj = always_redraw(make_ex2_race)
        self.add(e2_obj)
        self.play(k1_tr.animate.set_value(12.0), run_time=18.0, rate_func=linear)
        self.wait(3.5)
        self.play(k1_tr.animate.set_value(3.0), run_time=6.0, rate_func=smooth)
        self.play(k1_tr.animate.set_value(12.0), run_time=6.3, rate_func=smooth)
        self.wait(1.0)
        self.remove(e2_obj)
        self.play(FadeOut(Group(cap1, card1, ell1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Kiểm chứng thang semilogy (κ = 100: 58 bước vs 6 bước/bậc)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Thang semilogy (κ = 100) · GD 58 bước/bậc vs Heavy Ball 6 bước/bậc", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Thói quen vàng — Vẽ log₁₀(f(x⁽ᵏ⁾) − f*) để đối chiếu code:", GOLD, 20),
            ("• Hội tụ tuyến tính O(cᵏ) hiện ra thành ĐƯỜNG THẲNG trên semilogy!", CYAN, 20),
            ("• Với κ = 100: GD cần ~58 bước giảm 10× (580 bước đạt 10⁻¹⁰).", CORAL, 20),
            ("• Heavy Ball chỉ cần ~6 bước giảm 10× (60 bước đạt 10⁻¹⁰ — nhanh 10×!).", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(k_val, log_e):
            # k in [0, 120] -> [-2.3, 2.3], log_e in [-10.5, 0] -> [-1.45, 2.25]
            px = -2.3 + (k_val / 120.0) * 4.6
            py = 2.25 + (log_e / 10.5) * 3.7
            return np.array([px, py, 0.0])

        ax2_x = Arrow(pt2(0, -10.5), pt2(124, -10.5), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -10.5), pt2(0, 0.4), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        t_10 = DashedLine(pt2(0, -10.0), pt2(120, -10.0), color=GOLD, stroke_width=2.2)
        t_lbl = Text("10⁻¹⁰", font=SANS, font_size=16, color=GOLD).next_to(t_10, UP, buff=0.05).align_to(t_10, RIGHT)
        self.play(FadeIn(Group(ax2_x, ax2_y, t_10, t_lbl)), run_time=1.0)

        s2_tr = ValueTracker(0.05)

        def make_semilogy():
            sv = s2_tr.get_value()
            ks = np.linspace(0, 120.0 * sv, 45)
            # slope_gd = log10(0.9608) ~ -0.01737, slope_hb = log10(0.6694) ~ -0.1743
            pts_gd = [pt2(k, max(-10.5, k * (-0.01737))) for k in ks]
            pts_hb = [pt2(k, max(-10.5, k * (-0.1743))) for k in ks]
            lg = VMobject(color=CORAL, stroke_width=3.6).set_points_as_corners(pts_gd)
            lh = VMobject(color=MINT, stroke_width=4.0).set_points_as_corners(pts_hb)
            dg = Dot(pts_gd[-1], radius=0.085, color=CORAL)
            dh = Dot(pts_hb[-1], radius=0.095, color=MINT)
            k_now = int(round(120 * sv))
            read = fit_readout(f"k = {k_now:3d}  ·  log₁₀ GD = {k_now*(-0.01737):.2f}   |   HB = {max(-10.5, k_now*(-0.1743)):.2f}", GOLD)
            return VGroup(lg, lh, dg, dh, read)

        sm_obj = always_redraw(make_semilogy)
        self.add(sm_obj)
        self.play(s2_tr.animate.set_value(1.0), run_time=19.0, rate_func=linear)
        self.wait(4.0)
        self.play(s2_tr.animate.set_value(0.5), run_time=7.0, rate_func=smooth)
        self.play(s2_tr.animate.set_value(1.0), run_time=7.6, rate_func=smooth)
        self.wait(1.0)
        self.remove(sm_obj)
        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, t_10, t_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Bài 5 Hạ tọa độ (0,0) → (8/7, 5/7) & Bài 4 Ngưỡng mềm
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bài 5 · Hạ tọa độ (Coordinate Descent) tiến về x* = (8/7, 5/7)", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Cực tiểu luân phiên theo từng trục x₁ rồi x₂:", GOLD, 20),
            ("• Cập nhật:  x₁* = (3 − x₂)/2,   x₂* = (4 − x₁)/4.", CYAN, 20),
            ("• (0,0) → (1.5, 0) → (1.5, 0.625) → (1.1875, 0.625) → (8/7, 5/7).", MINT, 20),
            ("• Bài 4 (LASSO Proximal):  S₁(2, −1, 0.5) = (1, 0, 0) sau đúng 1 bước!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(x1, x2):
            return np.array([-1.7 + x1 * 2.1, -1.1 + x2 * 2.5, 0.0])

        ax3_x = Arrow(pt3(-0.15, 0), pt3(1.85, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -0.15), pt3(0, 1.35), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        d3_opt = Dot(pt3(8 / 7, 5 / 7), radius=0.105, color=GOLD)
        l3_opt = Text("x*=(8/7,5/7)", font=SANS, font_size=16, color=GOLD).next_to(d3_opt, UP, buff=0.08)
        self.play(FadeIn(Group(ax3_x, ax3_y, d3_opt, l3_opt)), run_time=1.0)

        cd_pts = [(0.0, 0.0)]
        cx, cy = 0.0, 0.0
        for _ in range(5):
            cx = (3.0 - cy) / 2.0
            cd_pts.append((cx, cy))
            cy = (4.0 - cx) / 4.0
            cd_pts.append((cx, cy))

        c_tr = ValueTracker(0.0)

        def make_cd_stairs():
            cv = c_tr.get_value()
            ci = min(len(cd_pts) - 2, int(cv))
            fr = cv - ci
            curx = cd_pts[ci][0] * (1 - fr) + cd_pts[ci + 1][0] * fr
            cury = cd_pts[ci][1] * (1 - fr) + cd_pts[ci + 1][1] * fr
            pts = [pt3(p[0], p[1]) for p in cd_pts[:ci + 1]] + [pt3(curx, cury)]
            stair = VMobject(color=MINT, stroke_width=3.8).set_points_as_corners(pts)
            dot = Dot(pts[-1], radius=0.095, color=GOLD)
            read = fit_readout(f"Nửa bước {cv:.1f}  ·  (x₁, x₂) = ({curx:.3f}, {cury:.3f})", MINT)
            return VGroup(stair, dot, read)

        cd_obj = always_redraw(make_cd_stairs)
        self.add(cd_obj)
        self.play(c_tr.animate.set_value(len(cd_pts) - 1), run_time=20.0, rate_func=linear)
        self.wait(4.0)
        self.play(c_tr.animate.set_value(2.0), run_time=6.5, rate_func=smooth)
        self.play(c_tr.animate.set_value(len(cd_pts) - 1), run_time=7.1, rate_func=smooth)
        self.wait(1.0)
        self.remove(cd_obj)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_y, d3_opt, l3_opt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Quỹ đạo Bài 1  Q = diag(1, 4, 10)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bài tập 1 (3D) · Quỹ đạo GD trên Q = diag(1, 4, 10), hệ số co 9/11", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Trong không gian ℝ³ với bước tối ưu t = 2/(1 + 10) = 2/11:", GOLD, 20),
            ("• x⁽⁰⁾ = (1, 1, 1)  →  x⁽¹⁾ = (9/11, 3/11, −9/11).", CYAN, 20),
            ("• x⁽²⁾ = (81/121, 9/121, 81/121) — trục x₃ đổi dấu theo mỗi bước!", MINT, 20),
            ("• Cần ~72 vòng lặp để đạt chuẩn ‖x⁽ᵏ⁾‖ < 10⁻⁶.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        ex1_pts = [np.array([1.0, 1.0, 1.0])]
        xc = np.array([1.0, 1.0, 1.0])
        for _ in range(10):
            xc = xc - (2.0 / 11.0) * np.array([xc[0], 4.0 * xc[1], 10.0 * xc[2]])
            ex1_pts.append(xc.copy())

        az_tr = ValueTracker(0.25)

        def make_3d_ex1():
            az = az_tr.get_value()
            R = rot_matrix(elev=0.95, azim=az)
            g = VGroup()
            # 3D axes
            for axis, col in (([1.4, 0, 0], CORAL), ([0, 1.4, 0], MINT), ([0, 0, 1.4], CYAN)):
                a0 = np.array(axis) * (-1.0) @ R.T
                a1 = np.array(axis) @ R.T
                g.add(Line([a0[0] * 0.95, 0.35 + a0[1] * 0.95, 0], [a1[0] * 0.95, 0.35 + a1[1] * 0.95, 0], color=col, stroke_width=2.0, stroke_opacity=0.45))
            pts2 = []
            for p3 in ex1_pts:
                rp = (p3 * 1.15) @ R.T
                pts2.append(np.array([rp[0] * 0.95, 0.35 + rp[1] * 0.95, 0.0]))
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(pts2))
            g.add(Dot(pts2[0], radius=0.09, color=CORAL))
            g.add(Dot([0, 0.35, 0], radius=0.10, color=MINT))
            return g

        e1_obj = always_redraw(make_3d_ex1)
        self.add(e1_obj)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(e1_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Bảng chọn thuật toán chốt bài
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Chọn thuật toán Chương 06", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• GD chuẩn:  O(1/k) lồi trơn,  O((1−m/L)ᵏ) lồi mạnh (κ nhỏ).", GOLD, 20),
            ("• Heavy Ball:  tăng tốc từ κ xuống √κ (bậc hai/lồi mạnh điều kiện xấu).", CYAN, 20),
            ("• Nesterov:  O(1/k²) tối ưu cho hàm lồi trơn.", MINT, 20),
            ("• Proximal GD (LASSO) & Coordinate Descent:  bài toán không trơn/lớn.", LAVENDER, 20),
            ("• Bài học 06-11 · Bài Tập Thực Hành Thuật toán Tối ưu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
