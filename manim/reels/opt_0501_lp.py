"""Manim 3D-neon reel (>= 3 min): Linear Programming (LP) — Polytope, Simplex Pivots & Farmer Problem.
Lesson: 05-01 Linear Programming (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-01 ───────────────────────────────────
# Problem 1 (Lesson Simplex & Hand calculation):
# min -3*x1 - 2*x2  s.t.  x1 + x2 <= 4,  2*x1 + x2 <= 6,  x1 >= 0, x2 >= 0
# Vertices: A(0,0)->0, B(3,0)->-9, C(0,4)->-8, D(2,2)->-10 (optimal!)
verts = [(0, 0), (3, 0), (0, 4), (2, 2)]
vals = [-3 * x1 - 2 * x2 for (x1, x2) in verts]
assert vals == [0, -9, -8, -10]
assert min(vals) == -10
# Slacks at D(2, 2): s1 = 4 - (2+2) = 0, s2 = 6 - (4+2) = 0
assert 4 - (2 + 2) == 0 and 6 - (2 * 2 + 2) == 0

# Problem 2 (Lesson Farmer Problem):
# max 300*corn + 200*wheat  s.t.  corn + wheat <= 100,  2*corn + wheat <= 150,  corn, wheat >= 0
# Optimal vertex: (50, 50) -> profit = 300*50 + 200*50 = 25000
assert 50 + 50 == 100 and 2 * 50 + 50 == 150
assert 300 * 50 + 200 * 50 == 25000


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


class OptLinearProg(Scene):
    def construct(self):
        stars = make_starfield(90, seed=501)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-01", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Tuyến Tính (LP)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Đa Diện Khả Thi · Thuật Toán Simplex", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coordinate helper: x1 in [-0.3, 4.5], x2 in [-0.3, 6.3]
        def pt2(x1, x2):
            px = -1.95 + x1 * 0.88
            py = -1.75 + x2 * 0.62
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt2(-0.3, 0), pt2(4.5, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.3), pt2(0, 6.3), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.08)

        poly = Polygon(
            pt2(0, 0), pt2(3, 0), pt2(2, 2), pt2(0, 4),
            fill_color=TEAL, fill_opacity=0.22,
            stroke_color=TEAL, stroke_width=3.2,
        )
        l_c1 = DashedLine(pt2(0, 4), pt2(4, 0), color=SKY, stroke_width=2.2, stroke_opacity=0.65)
        l_c2 = DashedLine(pt2(0, 6), pt2(3, 0), color=LAVENDER, stroke_width=2.2, stroke_opacity=0.65)
        t_c1 = Text("x₁+x₂=4", font=SANS, font_size=15, color=SKY).move_to(pt2(3.55, 1.05))
        t_c2 = Text("2x₁+x₂=6", font=SANS, font_size=15, color=LAVENDER).move_to(pt2(1.05, 5.15))

        dA = Dot(pt2(0, 0), radius=0.08, color=WHITE)
        dB = Dot(pt2(3, 0), radius=0.08, color=WHITE)
        dC = Dot(pt2(0, 4), radius=0.08, color=WHITE)
        dD = Dot(pt2(2, 2), radius=0.08, color=GOLD)
        base_lp = VGroup(ax_x, ax_y, lx1, lx2, poly, l_c1, l_c2, t_c1, t_c2, dA, dB, dC, dD)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Polytope Geometry & Sweeping Parallel Level Lines
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Đường đồng mức song song trượt tới đỉnh (2, 2)", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · min (−3x₁ − 2x₂)  với  x₁+x₂ ≤ 4,  2x₁+x₂ ≤ 6:", GOLD, 20),
            ("• 4 đỉnh khả thi: A(0,0)=0,  C(0,4)=−8,  B(3,0)=−9,  D(2,2)=−10.", WHITE, 19),
            ("• Đường đồng mức 3x₁ + 2x₂ = z trượt ra xa theo hướng (3, 2).", CYAN, 20),
            ("• Điểm chạm cuối cùng luôn là một ĐỈNH: D = (2, 2), f* = −10.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_lp), FadeIn(card1), run_time=2.2,
        )

        z_tr = ValueTracker(1.0)

        def make_level_sweep():
            z = z_tr.get_value()
            # Line 3*x1 + 2*x2 = z
            x_r = min(4.2, z / 3.0 + 0.3)
            y_r = (z - 3.0 * x_r) / 2.0
            x_l = max(-0.2, (z - 12.0) / 3.0)
            y_l = (z - 3.0 * x_l) / 2.0
            at_opt = abs(z - 10.0) < 0.25
            col = GOLD if at_opt else CYAN
            line = Line(pt2(x_l, y_l), pt2(x_r, y_r), color=col, stroke_width=4.0)
            glow = Line(pt2(x_l, y_l), pt2(x_r, y_r), color=col, stroke_width=10.0, stroke_opacity=0.16)
            status = "ĐỈNH TỐI ƯU D(2,2) ✓" if at_opt else "ĐANG TRƯỢT..."
            read = fit_readout(f"f = −{z:.2f}  ·  3x₁ + 2x₂ = {z:.2f}  [{status}]", col)
            return VGroup(glow, line, read)

        lvl_obj = always_redraw(make_level_sweep)
        self.add(lvl_obj)
        self.play(z_tr.animate.set_value(10.0), run_time=14.0, rate_func=smooth)
        lD = Text("D(2,2) f*=−10", font=SANS, font_size=17, color=GOLD).next_to(dD, RIGHT, buff=0.12)
        self.play(FadeIn(lD), run_time=1.0)
        self.wait(4.5)
        self.play(z_tr.animate.set_value(5.0), run_time=7.0, rate_func=smooth)
        self.play(z_tr.animate.set_value(10.0), run_time=8.0, rate_func=smooth)
        self.wait(2.5)
        self.remove(lvl_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Simplex Path A(0,0) -> B(3,0) -> D(2,2) with Slacks
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Thuật toán Simplex: (0,0) → (3,0) → (2,2)", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Xoay (Pivot) dọc các cạnh đa diện để giảm hàm mục tiêu:", GOLD, 21),
            ("• Bước 0: A(0,0),  f = 0,  biến phụ s₁ = 4,  s₂ = 6.", WHITE, 20),
            ("• Bước 1: vào x₁, ra s₂ → B(3,0),  f = −9,  s₁ = 1,  s₂ = 0.", CYAN, 20),
            ("• Bước 2: vào x₂, ra s₁ → D(2,2),  f = −10, s₁ = 0,  s₂ = 0 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        t_sim = ValueTracker(0.0)

        def sample_simplex(t):
            if t <= 1.0:
                return (3.0 * t, 0.0)
            u = t - 1.0
            return (3.0 - 1.0 * u, 2.0 * u)

        def make_simplex_probe():
            x1, x2 = sample_simplex(t_sim.get_value())
            f_val = -3.0 * x1 - 2.0 * x2
            s1 = max(0.0, 4.0 - x1 - x2)
            s2 = max(0.0, 6.0 - 2.0 * x1 - x2)
            p = pt2(x1, x2)
            at_opt = abs(x1 - 2.0) < 0.05 and abs(x2 - 2.0) < 0.05
            col = GOLD if at_opt else MINT
            trail1 = Line(pt2(0, 0), pt2(min(3.0, x1), 0) if t_sim.get_value() <= 1.0 else pt2(3, 0), color=MINT, stroke_width=4.2)
            trail2 = Line(pt2(3, 0), p if t_sim.get_value() > 1.0 else pt2(3, 0), color=GOLD, stroke_width=4.2)
            dp = Dot(p, radius=0.115, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p)
            read = fit_readout(f"({x1:.2f},{x2:.2f}) · f={f_val:.2f} · s₁={s1:.2f}, s₂={s2:.2f}", col)
            return VGroup(trail1, trail2, dp, ring, read)

        sim_obj = always_redraw(make_simplex_probe)
        self.add(sim_obj)
        self.play(t_sim.animate.set_value(1.0), run_time=10.5, rate_func=smooth)
        self.wait(3.5)
        self.play(t_sim.animate.set_value(2.0), run_time=11.0, rate_func=smooth)
        self.wait(4.5)
        self.play(t_sim.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.play(t_sim.animate.set_value(2.0), run_time=5.0, rate_func=smooth)
        self.wait(1.5)
        self.remove(sim_obj)
        self.play(FadeOut(Group(cap2, card2, lD, base_lp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Bài toán Nông dân (100 mẫu đất, 150 giờ lao động)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Ví dụ thực tế · Bài toán Nông dân (Ngô & Lúa mì)", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Tối đa hóa lợi nhuận = 300·Ngô + 200·Lúa mì ($):", GOLD, 21),
            ("• Đất: Ngô + Lúa ≤ 100 mẫu  ·  Lao động: 2·Ngô + Lúa ≤ 150 giờ.", WHITE, 19),
            ("• Trượt dọc biên khả thi qua (0,100)→(50,50)→(75,0).", CYAN, 20),
            ("• Tối ưu tại (50 mẫu Ngô, 50 mẫu Lúa): Lợi nhuận = $25,000 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pf(c, w):
            return np.array([-1.95 + (c / 25.0) * 0.90, -1.75 + (w / 25.0) * 0.62, 0.0])

        fax_x = Arrow(pf(-8, 0), pf(112, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        fax_y = Arrow(pf(0, -8), pf(0, 155), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        flx = Text("Ngô", font=SANS, font_size=17, color=WHITE).next_to(fax_x.get_end(), DOWN, buff=0.06)
        fly = Text("Lúa", font=SANS, font_size=17, color=WHITE).next_to(fax_y.get_end(), RIGHT, buff=0.06)
        fpoly = Polygon(
            pf(0, 0), pf(75, 0), pf(50, 50), pf(0, 100),
            fill_color=MINT, fill_opacity=0.22,
            stroke_color=MINT, stroke_width=3.2,
        )
        fbase = VGroup(fax_x, fax_y, flx, fly, fpoly)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(fbase), run_time=1.6)

        u_tr = ValueTracker(0.0)

        def sample_farmer(u):
            # Sweep along upper boundary: (0,100) -> (50,50) -> (75,0)
            if u <= 1.0:
                return (50.0 * u, 100.0 - 50.0 * u)
            v = u - 1.0
            return (50.0 + 25.0 * v, 50.0 - 50.0 * v)

        def make_farmer_probe():
            c, w = sample_farmer(u_tr.get_value())
            prof = 300.0 * c + 200.0 * w
            at_opt = abs(c - 50.0) < 2.0
            col = GOLD if at_opt else CYAN
            p = pf(c, w)
            dp = Dot(p, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p)
            read = fit_readout(f"Ngô={c:.0f}, Lúa={w:.0f}  ·  Lợi nhuận = ${prof:,.0f}", col)
            return VGroup(dp, ring, read)

        f_obj = always_redraw(make_farmer_probe)
        self.add(f_obj)
        self.play(u_tr.animate.set_value(2.0), run_time=16.0, rate_func=smooth)
        self.play(u_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        d_fopt = Dot(pf(50, 50), radius=0.11, color=GOLD)
        l_fopt = Text("(50, 50) $25,000", font=SANS, font_size=16, color=GOLD).next_to(d_fopt, RIGHT, buff=0.12)
        self.play(FadeIn(d_fopt), FadeIn(l_fopt), run_time=1.0)
        self.wait(8.5)
        self.remove(f_obj)
        self.play(FadeOut(Group(cap3, card3, fbase, d_fopt, l_fopt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Simplex Polytope & Sliding Objective Plane
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Đa diện lồi & Mặt phẳng mục tiêu", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Ba trạng thái duy nhất của mọi bài toán LP:", GOLD, 21),
            ("• (1) Vô nghiệm: các nửa không gian giao nhau rỗng.", CORAL, 20),
            ("• (2) Không bị chặn: f* = −∞ dọc theo tia vô hạn.", PINK, 20),
            ("• (3) Có nghiệm hữu hạn: luôn đạt tại ít nhất một ĐỈNH.", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.4)
        # 3D simplex tetrahedron/pyramid in R^3
        v3 = np.array([
            [-1.3, -1.1, -0.9],
            [1.3, -1.1, -0.9],
            [0.0, 1.3, -0.9],
            [0.0, 0.0, 1.45],
        ])
        edges_idx = [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)]

        def make_3d_poly():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.05, azim=az)
            rot = v3 @ R.T
            p2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
            g = VGroup()
            for i, j in edges_idx:
                g.add(Line(p2[i], p2[j], color=CYAN, stroke_width=3.6))
            for k, pt in enumerate(p2):
                col = GOLD if k == 3 else TEAL
                r = 0.12 if k == 3 else 0.085
                g.add(Dot(pt, radius=r, color=col))
            # Glowing objective plane touching top vertex p2[3]
            top = p2[3]
            plane = Polygon(
                top + np.array([-1.4, -0.25, 0]),
                top + np.array([1.4, 0.25, 0]),
                top + np.array([1.1, 0.55, 0]),
                top + np.array([-1.1, -0.55, 0]),
                fill_color=GOLD, fill_opacity=0.16,
                stroke_color=GOLD, stroke_width=2.4,
            )
            g.add(plane)
            return g

        poly_3d = always_redraw(make_3d_poly)
        self.add(poly_3d)
        self.play(az_tr.animate.set_value(0.4 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(poly_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Standard Form & Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Quy hoạch Tuyến tính (LP)", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Dạng chuẩn:  min cᵀx̃   s.t.   Ãx̃ = b̃,   x̃ ≥ 0  (x = x⁺ − x⁻, slack s ≥ 0).", GOLD, 19),
            ("• Định lý cơ bản: nếu có nghiệm hữu hạn, luôn có nghiệm tại ĐỈNH.", CYAN, 20),
            ("• Simplex: xoay qua các đỉnh kề; Điểm trong: đi xuyên phần trong.", MINT, 20),
            ("• Ứng dụng: Diet, Vận tải, Max-Flow, Hồi quy ℓ₁ & Chebyshev ℓ∞.", LAVENDER, 20),
            ("• Bài học 05-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
