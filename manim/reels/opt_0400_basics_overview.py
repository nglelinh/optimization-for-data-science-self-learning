"""Manim 3D-neon reel (>= 3 min): Convex Optimization Basics — Feasible Set, Active Boundary & Variational Inequality.
Lesson: 04-00 Convex Optimization Basics (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-00 ───────────────────────────────────
# min f(x1, x2) = (x1 - 3)^2 + (x2 - 2)^2  s.t. x1 + x2 <= 3, x1 >= 0, x2 >= 0
# Free optimum: (3, 2), violates 3 + 2 = 5 > 3
# On active edge x2 = 3 - x1: phi(x1) = 2*x1^2 - 8*x1 + 10, min at x1* = 2, x2* = 1, f* = 2
assert (2 - 3)**2 + (1 - 2)**2 == 2
assert 2 * (2**2) - 8 * 2 + 10 == 2
# Gradient at (2, 1): grad f = (-2, -2)
# For any feasible y = (y1, y2) with y1 + y2 <= 3: grad^T (y - x*) = -2*(y1 + y2 - 3) >= 0
for (y1, y2) in [(0, 0), (3, 0), (0, 3), (1, 1), (2, 1)]:
    assert -2 * (y1 - 2) - 2 * (y2 - 1) == -2 * (y1 + y2 - 3) >= 0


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


def fit_readout(txt, color, y=-2.22, max_w=5.25, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptCh04Overview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=400)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · TỔNG QUAN TỐI ƯU HÓA LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Kiến Trúc Tối Ưu Hóa Lồi", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tập Khả Thi · Chiếu Biên · Điều Kiện Bậc 1", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coordinate helper for 2D plane: x1 in [-0.4, 4.3], x2 in [-0.4, 3.8]
        def pt2(x1, x2):
            px = -2.05 + x1 * 1.05
            py = -1.45 + x2 * 1.05
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt2(-0.35, 0), pt2(4.2, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.35), pt2(0, 3.8), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.08)

        tri = Polygon(
            pt2(0, 0), pt2(3, 0), pt2(0, 3),
            fill_color=TEAL, fill_opacity=0.22,
            stroke_color=TEAL, stroke_width=3.2,
        )
        edge_lbl = Text("x₁ + x₂ = 3", font=SANS, font_size=17, color=TEAL).move_to(pt2(1.05, 2.35))
        f_lbl = Text("Tập khả thi ℱ", font=SANS, font_size=18, color=MINT).move_to(pt2(0.62, 1.38))
        d_free = Dot(pt2(3, 2), radius=0.095, color=CORAL)
        l_free = Text("x_free=(3,2)", font=SANS, font_size=17, color=CORAL).next_to(d_free, UP, buff=0.10)
        base_2d = VGroup(ax_x, ax_y, lx1, lx2, tri, edge_lbl, f_lbl, d_free, l_free)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Expanding Contours Around x_free=(3,2) Hitting x*=(2,1)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Nghiệm tự do (3, 2) ngoài miền → chiếu lên biên", color=CYAN, size=23, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · min f(x) = (x₁ − 3)² + (x₂ − 2)²:", GOLD, 21),
            ("• Ràng buộc lồi:  x₁ + x₂ ≤ 3,  x₁ ≥ 0,  x₂ ≥ 0  (tam giác ℱ).", WHITE, 20),
            ("• Nghiệm tự do x_free = (3, 2) có 3 + 2 = 5 > 3 → không khả thi!", CORAL, 20),
            ("• Đường đồng mức tròn phình ra, chạm ℱ đầu tiên tại x* = (2, 1).", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_2d), FadeIn(card1), run_time=2.2,
        )

        r_tr = ValueTracker(0.25)
        r_opt = math.sqrt(2.0)

        def make_contour():
            r = r_tr.get_value()
            hit = abs(r - r_opt) < 0.06
            inside = r > r_opt + 0.06
            col = GOLD if hit else (MINT if inside else CYAN)
            circ = Circle(radius=r * 1.05, color=col, stroke_width=3.8).move_to(pt2(3, 2))
            glow = Circle(radius=r * 1.05, color=col, stroke_width=10.0, stroke_opacity=0.16).move_to(pt2(3, 2))
            # Point along normal (-1/sqrt2, -1/sqrt2) from (3, 2)
            px = 3.0 - r / math.sqrt(2.0)
            py = 2.0 - r / math.sqrt(2.0)
            seg = Line(pt2(3, 2), pt2(px, py), color=GOLD, stroke_width=3.0)
            dp = Dot(pt2(px, py), radius=0.095, color=col)
            status = "TIẾP XÚC x*=(2,1) ✓" if hit else ("CẮT MIỀN ℱ" if inside else "NGOÀI MIỀN ℱ")
            read = fit_readout(f"r = {r:.2f}  ·  f = r² = {r*r:.2f}   [{status}]", col)
            return VGroup(glow, circ, seg, dp, read)

        cont_obj = always_redraw(make_contour)
        self.add(cont_obj)
        self.play(r_tr.animate.set_value(r_opt), run_time=12.0, rate_func=smooth)
        d_star = Dot(pt2(2, 1), radius=0.105, color=GOLD)
        l_star = Text("x*=(2,1), f*=2", font=SANS, font_size=17, color=GOLD).next_to(d_star, RIGHT, buff=0.14)
        self.play(FadeIn(d_star), FadeIn(l_star), run_time=1.0)
        self.wait(4.5)
        self.play(r_tr.animate.set_value(2.05), run_time=8.5, rate_func=smooth)
        self.play(r_tr.animate.set_value(r_opt), run_time=8.0, rate_func=smooth)
        self.wait(3.0)
        self.remove(cont_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Sliding Along Active Edge x1 + x2 = 3 -> phi(x1)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Trượt trên biên x₁ + x₂ = 3 → tối ưu hóa 1 biến", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Thay x₂ = 3 − x₁ vào f(x₁, x₂) trên cạnh tích cực:", GOLD, 21),
            ("• φ(x₁) = (x₁ − 3)² + (1 − x₁)² = 2x₁² − 8x₁ + 10.", CYAN, 21),
            ("• Đạo hàm:  φ'(x₁) = 4x₁ − 8 = 0  ⇒  x₁* = 2,  x₂* = 1.", MINT, 21),
            ("• Giá trị tối ưu duy nhất:  f* = (2−3)² + (1−2)² = 2.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        edge_hi = Line(pt2(0, 3), pt2(3, 0), color=GOLD, stroke_width=5.0)
        self.play(Create(edge_hi), run_time=1.2)

        x1_tr = ValueTracker(0.15)

        def make_edge_probe():
            x1 = x1_tr.get_value()
            x2 = 3.0 - x1
            phi = 2.0 * x1 * x1 - 8.0 * x1 + 10.0
            p = pt2(x1, x2)
            at_min = abs(x1 - 2.0) < 0.06
            col = GOLD if at_min else CYAN
            conn = DashedLine(p, pt2(3, 2), color=col, stroke_width=3.2)
            dp = Dot(p, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p)
            # Mini height bar on the right side of stage showing phi(x1) in [0, 10]
            bar_x = 2.45
            bar_y0 = -1.35
            bar_h = (phi / 10.0) * 3.4
            bar_bg = Line([bar_x, bar_y0, 0], [bar_x, bar_y0 + 3.4, 0], color=WHITE, stroke_opacity=0.20, stroke_width=10.0)
            bar_fg = Line([bar_x, bar_y0, 0], [bar_x, bar_y0 + bar_h, 0], color=col, stroke_width=10.0)
            bar_t = Text(f"φ={phi:.1f}", font=SANS, font_size=16, color=col).next_to([bar_x, bar_y0 + bar_h, 0], UP, buff=0.08)
            read = fit_readout(f"x = ({x1:.2f}, {x2:.2f})  ·  φ(x₁) = 2x₁² − 8x₁ + 10 = {phi:.2f}", col)
            return VGroup(conn, dp, ring, bar_bg, bar_fg, bar_t, read)

        edge_probe = always_redraw(make_edge_probe)
        self.add(edge_probe)
        self.play(x1_tr.animate.set_value(2.90), run_time=12.5, rate_func=smooth)
        self.play(x1_tr.animate.set_value(2.00), run_time=10.0, rate_func=smooth)
        self.wait(4.5)
        self.play(x1_tr.animate.set_value(0.50), run_time=6.0, rate_func=smooth)
        self.play(x1_tr.animate.set_value(2.00), run_time=5.5, rate_func=smooth)
        self.wait(2.0)
        self.remove(edge_probe)
        self.play(FadeOut(Group(cap2, card2, edge_hi)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): First-Order Optimality Condition grad f(x*)^T (y - x*) >= 0
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Điều kiện tối ưu bậc 1: ∇f(x*)ᵀ(y − x*) ≥ 0", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Kiểm tra bất đẳng thức biến phân tại x* = (2, 1):", GOLD, 21),
            ("• Gradient:  ∇f(2, 1) = (2(2−3), 2(1−2)) = (−2, −2).", PINK, 20),
            ("• Với mọi y ∈ ℱ:  ∇f(x*)ᵀ(y − x*) = −2(y₁ + y₂ − 3) ≥ 0.", MINT, 20),
            ("• Góc giữa ∇f(x*) và hướng vào miền (y − x*) luôn ≤ 90° ✓", CYAN, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Draw gradient vector at (2, 1) scaled to unit-ish length in stage
        grad_arr = Arrow(pt2(2, 1), pt2(1.1, 0.1), buff=0, color=PINK, stroke_width=4.5, max_tip_length_to_length_ratio=0.18)
        grad_lbl = Text("∇f(x*)=(−2,−2)", font=SANS, font_size=17, color=PINK).next_to(grad_arr.get_end(), DOWN, buff=0.06)
        self.play(Create(grad_arr), FadeIn(grad_lbl), run_time=1.4)

        # Sweep test point y along a closed loop inside feasible triangle F
        t_tr = ValueTracker(0.0)
        path_pts = [
            (0.0, 0.0), (0.0, 3.0), (1.0, 2.0), (3.0, 0.0), (1.5, 0.5), (0.3, 0.4), (0.0, 0.0)
        ]

        def sample_y(t):
            seg_f = t * (len(path_pts) - 1)
            idx = min(len(path_pts) - 2, int(seg_f))
            frac = seg_f - idx
            p0, p1 = path_pts[idx], path_pts[idx + 1]
            return (p0[0] + frac * (p1[0] - p0[0]), p0[1] + frac * (p1[1] - p0[1]))

        def make_vi():
            y1, y2 = sample_y(t_tr.get_value())
            dot_val = -2.0 * (y1 - 2.0) - 2.0 * (y2 - 1.0)
            col = MINT if dot_val >= -1e-6 else CORAL
            py = pt2(y1, y2)
            vec = Arrow(pt2(2, 1), py, buff=0, color=CYAN, stroke_width=3.8, max_tip_length_to_length_ratio=0.14)
            dy = Dot(py, radius=0.095, color=CYAN)
            ly = Text("y", font=SANS, font_size=18, color=CYAN).next_to(dy, UP + LEFT, buff=0.06)
            read = fit_readout(f"y=({y1:.2f},{y2:.2f})  ·  ∇f(x*)ᵀ(y−x*) = {dot_val:+.2f} ≥ 0 ✓", col)
            return VGroup(vec, dy, ly, read)

        vi_obj = always_redraw(make_vi)
        self.add(vi_obj)
        self.play(t_tr.animate.set_value(1.0), run_time=28.0, rate_func=linear)
        self.play(t_tr.animate.set_value(0.25), run_time=6.5, rate_func=smooth)
        self.wait(3.0)
        self.remove(vi_obj)
        self.play(FadeOut(Group(cap3, card3, grad_arr, grad_lbl, d_star, l_star, base_2d)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Paraboloid Bowl Over Feasible Triangle
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Mặt paraboloid f(x) cắt trên tam giác khả thi", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Bốn trụ cột xuyên suốt Chương 04:", GOLD, 21),
            ("• (1) Hình học tập khả thi lồi (gᵢ ≤ 0, hⱼ = 0 affine).", CYAN, 20),
            ("• (2) Điều kiện tối ưu bậc 1 & bậc 2 trên miền có ràng buộc.", MINT, 20),
            ("• (3) Biến đổi tương đương & (4) Nghệ thuật Nới lỏng lồi.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.35)
        th_ring = np.linspace(0, 2 * math.pi, 44, endpoint=False)
        # Paraboloid centered at (1.0, 0.5) in local 3D coords, scaled nicely
        rings_3d = [
            np.column_stack([
                0.75 + r * np.cos(th_ring),
                0.35 + r * np.sin(th_ring),
                np.full_like(th_ring, 0.42 * r * r - 1.15),
            ])
            for r in (0.65, 1.25, 1.85)
        ]
        # Feasible triangle in z = -1.15 plane: mapped from (0,0),(3,0),(0,3) shifted by (-1.5,-1.0)*0.75
        tri_3d = np.array([
            [-1.35, -1.05, -1.15],
            [0.75, -1.05, -1.15],
            [-1.35, 1.05, -1.15],
            [-1.35, -1.05, -1.15],
        ])
        # Elevated active edge curve above x1 + x2 = 3
        u_edge = np.linspace(0.0, 1.0, 32)
        edge_x = 0.75 * (1 - u_edge) + (-1.35) * u_edge
        edge_y = (-1.05) * (1 - u_edge) + 1.05 * u_edge
        edge_r2 = (edge_x - 0.75)**2 + (edge_y - 0.35)**2
        edge_3d = np.column_stack([edge_x, edge_y, 0.42 * edge_r2 - 1.15])
        # Minimum on edge: nearest point to (0.75, 0.35) on line x + y = -0.30 -> (0.05, -0.35)
        opt_3d = np.array([0.05, -0.35, 0.42 * ((0.05 - 0.75)**2 + (-0.35 - 0.35)**2) - 1.15])

        def make_3d_scene():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(rings_3d, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.5, stroke_opacity=0.82).set_points_smoothly(pts2))
            # Base triangle
            trot = tri_3d @ R.T
            tpts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in trot]
            g.add(Polygon(*tpts2[:3], fill_color=TEAL, fill_opacity=0.22, stroke_color=TEAL, stroke_width=3.2))
            # Elevated edge curve
            erot = edge_3d @ R.T
            epts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in erot]
            g.add(VMobject(color=GOLD, stroke_width=4.6).set_points_smoothly(epts2))
            # Glowing minimum bead
            orot = opt_3d @ R.T
            op2 = np.array([orot[0] * 0.92, 0.35 + orot[1] * 0.92, 0.0])
            g.add(Dot(op2, radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to(op2))
            return g

        bowl_3d = always_redraw(make_3d_scene)
        self.add(bowl_3d)
        self.play(az_tr.animate.set_value(0.35 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.8)
        self.remove(bowl_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Kiến trúc bài toán Tối ưu hóa Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Mọi cực tiểu địa phương đều là CỰC TIỂU TOÀN CỤC.", GOLD, 21),
            ("• Dạng chuẩn:  min f(x)   s.t.   gᵢ(x) ≤ 0 (lồi),  hⱼ(x) = 0 (affine).", CYAN, 20),
            ("• Điều kiện bậc 1:  ∇f(x*)ᵀ(y − x*) ≥ 0  với mọi y khả thi.", MINT, 20),
            ("• Ví dụ 04-00:  x_free=(3,2) ∉ ℱ  →  x*=(2,1),  f* = 2.", LAVENDER, 20),
            ("• Bài học 04-00 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
