"""Manim 3D-neon reel (>= 3 min): Chapter 06 Overview — Gradient Descent.
Lesson: 06-00 Gradient Descent (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-00 ───────────────────────────────────
# f(x) = 0.5 * (x - 4)^2, f'(x) = x - 4, x* = 4, f* = 0
def f_1d(x):
    return 0.5 * (x - 4.0) ** 2


def df_1d(x):
    return x - 4.0


# Convergent trajectory: x0 = 0, t = 0.5
xs_conv = [0.0]
for _ in range(3):
    xs_conv.append(xs_conv[-1] - 0.5 * df_1d(xs_conv[-1]))
assert xs_conv == [0.0, 2.0, 3.0, 3.5]
assert [f_1d(v) for v in xs_conv] == [8.0, 2.0, 0.5, 0.125]

# Divergent trajectory: x0 = 0, t = 2.5
xs_div = [0.0]
for _ in range(3):
    xs_div.append(xs_div[-1] - 2.5 * df_1d(xs_div[-1]))
assert xs_div == [0.0, 10.0, -5.0, 17.5]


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


class OptCh06Overview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=600)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · THUẬT TOÁN BẬC NHẤT", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hạ Gradient (Gradient Descent)", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Đi theo hướng dốc nhất xuống đáy thung lũng", size=26, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # 1D coordinate helper inside stage: x in [-1.0, 9.0], y_val in [0, 10.5]
        def pt1(x, yv):
            px = -2.35 + (x + 1.0) * 0.47
            py = -1.75 + yv * 0.36
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt1(-1.0, 0), pt1(9.0, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -0.3), pt1(0, 10.2), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx = Text("x", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.08)
        ly = Text("f(x)", font=SANS, font_size=18, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.08)

        xs_curve = np.linspace(-0.5, 8.5, 60)
        pts_curve = [pt1(x, f_1d(x)) for x in xs_curve]
        curve_glow = VMobject(color=CYAN, stroke_width=9.0, stroke_opacity=0.18).set_points_smoothly(pts_curve)
        curve_main = VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(pts_curve)
        d_opt = Dot(pt1(4.0, 0.0), radius=0.09, color=GOLD)
        l_opt = Text("x*=4, f*=0", font=SANS, font_size=16, color=GOLD).next_to(d_opt, DOWN, buff=0.12)
        base_1d = VGroup(ax_x, ax_y, lx, ly, curve_glow, curve_main, d_opt, l_opt)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Chạy tay 3 bước f(x) = ½(x - 4)² với t = 0.5
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Trụ cột 1 · Bước nhảy t = 0.5 trên f(x) = ½(x − 4)²", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · f(x) = ½(x − 4)²,  f'(x) = x − 4,  x⁽⁰⁾ = 0:", GOLD, 21),
            ("• k=0: f'(0)=−4 ⇒ x⁽¹⁾ = 0 − 0.5(−4) = 2,   f(2) = 2.000.", WHITE, 20),
            ("• k=1: f'(2)=−2 ⇒ x⁽²⁾ = 2 − 0.5(−2) = 3,   f(3) = 0.500.", CYAN, 20),
            ("• k=2: f'(3)=−1 ⇒ x⁽³⁾ = 3 − 0.5(−1) = 3.5, f(3.5)=0.125.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_1d), FadeIn(card1), run_time=2.2,
        )

        x_tr = ValueTracker(0.0)

        def make_gd_1d():
            xv = x_tr.get_value()
            yv = f_1d(xv)
            gv = df_1d(xv)
            p = pt1(xv, yv)
            # Tangent segment
            dx = 1.15
            t_a = pt1(xv - dx, yv - gv * dx)
            t_b = pt1(xv + dx, yv + gv * dx)
            tan_line = Line(t_a, t_b, color=GOLD, stroke_width=2.6)
            # Next step arrow along x-axis
            x_next = xv - 0.5 * gv
            arr = Arrow(pt1(xv, 0.2), pt1(x_next, 0.2), buff=0.02, color=MINT, stroke_width=3.2, max_tip_length_to_length_ratio=0.18)
            dp = Dot(p, radius=0.105, color=GOLD)
            drop = DashedLine(p, pt1(xv, 0.0), color=GOLD, stroke_width=1.8, stroke_opacity=0.6)
            read = fit_readout(f"x = {xv:.2f}  ·  f(x) = {yv:.3f}  ·  f'(x) = {gv:.2f}", MINT)
            return VGroup(tan_line, drop, arr, dp, read)

        gd_obj = always_redraw(make_gd_1d)
        self.add(gd_obj)
        self.play(x_tr.animate.set_value(2.0), run_time=6.5, rate_func=smooth)
        d1 = Dot(pt1(2.0, 2.0), radius=0.075, color=TEAL)
        self.play(FadeIn(d1), run_time=0.6)
        self.wait(1.5)
        self.play(x_tr.animate.set_value(3.0), run_time=6.0, rate_func=smooth)
        d2 = Dot(pt1(3.0, 0.5), radius=0.075, color=TEAL)
        self.play(FadeIn(d2), run_time=0.6)
        self.wait(1.5)
        self.play(x_tr.animate.set_value(3.5), run_time=6.0, rate_func=smooth)
        d3 = Dot(pt1(3.5, 0.125), radius=0.075, color=MINT)
        self.play(FadeIn(d3), run_time=0.6)
        self.wait(2.0)
        # Smoothly continue from 3.5 -> 4.0 -> 0.0 -> 3.85 to show continuous descent
        self.play(x_tr.animate.set_value(4.0), run_time=5.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(0.5), run_time=4.5, rate_func=smooth)
        self.play(x_tr.animate.set_value(3.95), run_time=5.0, rate_func=smooth)
        self.remove(gd_obj)
        self.play(FadeOut(Group(cap1, card1, d1, d2, d3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Phản ví dụ phân kỳ khi chọn t = 2.5
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Cảnh báo · Chọn bước quá lớn t = 2.5 → Phân kỳ ngay!", color=CORAL, size=22, y=4.08)
        card2 = badge_box([
            ("Nếu chọn tham lam t = 2.5 (vượt ngưỡng ổn định t < 2):", GOLD, 21),
            ("• x⁽⁰⁾ = 0  →  x⁽¹⁾ = 0 − 2.5(−4) = 10  (f = 18.0).", CORAL, 20),
            ("• x⁽²⁾ = 10 − 2.5(6) = −5  (f = 40.5, vọt qua đáy!).", CORAL, 20),
            ("• x⁽³⁾ = −5 − 2.5(−9) = 17.5 → ∞  (dao động nổ tung!).", PINK, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Sweep step size t from 1.2 -> 2.5 and show 3-step trajectory live
        t_tr = ValueTracker(1.2)

        def make_div_sweep():
            tv = t_tr.get_value()
            xs = [0.0]
            for _ in range(3):
                xs.append(xs[-1] - tv * df_1d(xs[-1]))
            # Map clamped x into stage so it stays inside box visually
            pts = []
            for x in xs:
                xc = max(-1.2, min(9.2, x))
                yc = min(10.2, f_1d(xc))
                pts.append(pt1(xc, yc))
            div_flag = tv >= 2.0
            col = CORAL if div_flag else MINT
            poly = VMobject(color=col, stroke_width=3.2).set_points_as_corners(pts)
            d_end = Dot(pts[-1], radius=0.105, color=col)
            d_mid1 = Dot(pts[1], radius=0.075, color=GOLD)
            d_mid2 = Dot(pts[2], radius=0.075, color=PINK)
            status = "PHÂN KỲ ✗" if div_flag else "HỘI TỤ ✓"
            read = fit_readout(f"t = {tv:.2f}  ·  x⁽¹⁾={xs[1]:.1f}, x⁽²⁾={xs[2]:.1f}, x⁽³⁾={xs[3]:.1f} [{status}]", col)
            return VGroup(poly, d_mid1, d_mid2, d_end, read)

        div_obj = always_redraw(make_div_sweep)
        self.add(div_obj)
        self.play(t_tr.animate.set_value(2.5), run_time=15.0, rate_func=smooth)
        self.wait(4.0)
        self.play(t_tr.animate.set_value(1.75), run_time=9.0, rate_func=smooth)
        self.play(t_tr.animate.set_value(2.5), run_time=9.0, rate_func=smooth)
        self.wait(2.5)
        self.remove(div_obj)
        self.play(FadeOut(Group(cap2, card2, base_1d)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Quỹ đạo 2D trên thung lũng elip & 3 chiến lược bước
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Không gian 2D · Quỹ đạo zíc-zắc vs Bước thích ứng", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Hàm thung lũng f(x₁, x₂) = ½(x₁² + 6x₂²) từ x⁽⁰⁾ = (3.2, 1.8):", GOLD, 21),
            ("• Bước cố định lớn (t = 0.28): zíc-zắc mạnh theo trục dốc x₂.", CORAL, 20),
            ("• Bước tối ưu t* = 2/(L+m) = 2/7 ≈ 0.286 hoặc Backtracking.", CYAN, 20),
            ("• Hội tụ: L-trơn đạt O(1/k); thêm lồi mạnh đạt O(cᵏ) siêu nhanh.", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt2(x1, x2):
            return np.array([x1 * 0.65, 0.35 + x2 * 0.65, 0.0])

        # Draw elliptic contours for 0.5*(x1^2 + 6*x2^2) = c
        contours = VGroup()
        for c, col in zip([1.0, 3.0, 6.0, 10.0], [MINT, TEAL, CYAN, LAVENDER]):
            rx = math.sqrt(2.0 * c) * 0.65
            ry = math.sqrt(2.0 * c / 6.0) * 0.65
            el = Ellipse(width=2 * rx, height=2 * ry, color=col, stroke_width=2.0, stroke_opacity=0.55).move_to(pt2(0, 0))
            contours.add(el)
        d_center = Dot(pt2(0, 0), radius=0.09, color=GOLD)
        self.play(FadeIn(contours), FadeIn(d_center), run_time=1.4)

        # Precompute 12-step GD trajectory for varying step t
        k_prog = ValueTracker(0.0)
        t2_tr = ValueTracker(0.28)

        def make_2d_traj():
            tv = t2_tr.get_value()
            prog = k_prog.get_value()
            pts = [np.array([3.2, 1.8])]
            for _ in range(12):
                g = np.array([pts[-1][0], 6.0 * pts[-1][1]])
                pts.append(pts[-1] - tv * g)
            n_show = max(1, min(12, int(round(prog * 12))))
            screen_pts = [pt2(p[0], p[1]) for p in pts[:n_show + 1]]
            if len(screen_pts) < 2:
                screen_pts = [screen_pts[0], screen_pts[0] + np.array([0.001, 0.0, 0.0])]
            path = VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(screen_pts)
            glow = VMobject(color=GOLD, stroke_width=9.0, stroke_opacity=0.18).set_points_as_corners(screen_pts)
            cur = pts[n_show]
            dp = Dot(pt2(cur[0], cur[1]), radius=0.10, color=PINK)
            f_val = 0.5 * (cur[0] ** 2 + 6.0 * cur[1] ** 2)
            read = fit_readout(f"t = {tv:.2f}  ·  Bước {n_show:02d}/12  ·  f(x) = {f_val:.3f}", GOLD)
            return VGroup(glow, path, dp, read)

        traj_obj = always_redraw(make_2d_traj)
        self.add(traj_obj)
        self.play(k_prog.animate.set_value(1.0), run_time=14.0, rate_func=linear)
        self.wait(3.0)
        self.play(t2_tr.animate.set_value(0.14), run_time=10.0, rate_func=smooth)
        self.play(t2_tr.animate.set_value(0.31), run_time=9.0, rate_func=smooth)
        self.wait(2.2)
        self.remove(traj_obj)
        self.play(FadeOut(Group(cap3, card3, contours, d_center)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon Thung lũng lồi & Bốn trụ cột Chương 06
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Lăn xuống đáy thung lũng lồi theo −∇f(x)", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Bốn trụ cột của Chương 06 — Gradient Descent:", GOLD, 21),
            ("1. Độ cong & Bước nhảy: x⁺ = x − t∇f(x) (xấp xỉ Hessian bằng I/t).", CYAN, 19),
            ("2. Chọn bước: Cố định (t ≤ 1/L), Backtracking Armijo, Chính xác.", MINT, 19),
            ("3. Hội tụ: O(1/k) cho L-trơn  vs  O(cᵏ) cho Lồi mạnh (κ = L/m).", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_ring = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        rings_3d = [
            np.column_stack([
                r * np.cos(th_ring),
                0.58 * r * np.sin(th_ring),
                np.full_like(th_ring, 0.45 * (r ** 2) - 1.0),
            ])
            for r in (0.65, 1.25, 1.85)
        ]
        # GD path on 3D paraboloid
        gd3_pts = []
        px, py = 1.85, 1.05
        for _ in range(18):
            pz = 0.45 * (px ** 2 + 2.8 * py ** 2) - 1.0
            gd3_pts.append(np.array([px, py, min(1.3, pz)]))
            px -= 0.18 * px
            py -= 0.18 * 2.8 * py
        gd3_arr = np.array(gd3_pts)

        def make_3d_bowl():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(rings_3d, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.0, stroke_opacity=0.80).set_points_smoothly(pts2))
            # Path on bowl
            prot = gd3_arr @ R.T
            p2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in prot]
            g.add(VMobject(color=GOLD, stroke_width=4.2).set_points_as_corners(p2))
            g.add(Dot(p2[0], radius=0.08, color=CORAL))
            g.add(Dot(p2[-1], radius=0.10, color=GOLD))
            return g

        bowl_3d = always_redraw(make_3d_bowl)
        self.add(bowl_3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(2.6)
        self.remove(bowl_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis & Formula Last
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Công thức cốt lõi · Hạ Gradient (Gradient Descent)", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Quy tắc cập nhật:  x⁽ᵏ⁺¹⁾ = x⁽ᵏ⁾ − tₖ ∇f(x⁽ᵏ⁾).", GOLD, 22),
            ("• Ví dụ f(x)=½(x−4)²: t=0.5 hội tụ (8→2→0.5→0.125); t=2.5 phân kỳ.", CYAN, 19),
            ("• Tốc độ: O(1/k) dưới L-trơn  |  O(cᵏ) với c = 1 − m/L khi lồi mạnh.", MINT, 19),
            ("• Mở rộng ML: GD → SGD → Momentum → Gradient Boosting.", LAVENDER, 19),
            ("• Bài học 06-00 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
