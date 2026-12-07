"""Manim 3D-neon reel (>= 3 min): Chapter 05 Overview — Canonical Problems Hierarchy.
Lesson: 05-00 Canonical Problems (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-00 ───────────────────────────────────
# Budget triangle: x1 + x2 <= 4, x1 >= 0, x2 >= 0
# 1. LP: min -2*x1 - 3*x2 -> vertex (0, 4), f* = -12
assert -2 * 0 - 3 * 4 == -12
# 2. QP: min -2*x1 - 3*x2 + 0.5*(x1^2 + x2^2)
# Free min at (2, 3), 2 + 3 = 5 > 4 -> project onto x1 + x2 = 4:
# phi(x1) = x1^2 - 3*x1 - 4 -> x1* = 1.5, x2* = 2.5, f* = -6.25
assert abs((-2 * 1.5 - 3 * 2.5 + 0.5 * (1.5**2 + 2.5**2)) - (-6.25)) < 1e-12
# 3. QCQP/SOCP: min -2*x1 - 3*x2 s.t. x1 + x2 <= 4, sqrt(x1^2 + x2^2) <= 2
# x* = (2 / sqrt(13)) * (2, 3), f* = -2 * sqrt(13)
x_socp = 2.0 / math.sqrt(13.0) * np.array([2.0, 3.0])
assert x_socp[0] + x_socp[1] <= 4.0
assert abs((-2 * x_socp[0] - 3 * x_socp[1]) - (-2 * math.sqrt(13.0))) < 1e-12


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


class OptCh05Overview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=500)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · CÁC BÀI TOÁN CHUẨN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hệ Phân Cấp Tối Ưu Chuẩn", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("LP ⊂ QP ⊂ QCQP ⊂ SOCP ⊂ SDP ⊂ CP", size=29, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coordinate helper: x1 in [-0.3, 4.6], x2 in [-0.3, 4.6]
        def pt2(x1, x2):
            px = -2.05 + x1 * 0.90
            py = -1.65 + x2 * 0.90
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt2(-0.3, 0), pt2(4.6, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.3), pt2(0, 4.6), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.08)

        tri = Polygon(
            pt2(0, 0), pt2(4, 0), pt2(0, 4),
            fill_color=TEAL, fill_opacity=0.20,
            stroke_color=TEAL, stroke_width=3.2,
        )
        edge_lbl = Text("x₁ + x₂ = 4", font=SANS, font_size=17, color=TEAL).move_to(pt2(2.65, 2.15))
        base_2d = VGroup(ax_x, ax_y, lx1, lx2, tri, edge_lbl)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Tầng LP — Trượt mặt phẳng mức đến đỉnh (0, 4)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Tầng 1 (LP) · Mục tiêu tuyến tính chạm đỉnh (0, 4)", color=CYAN, size=23, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · Tam giác x₁ + x₂ ≤ 4,  x₁, x₂ ≥ 0:", GOLD, 21),
            ("• Tầng LP:  min f(x) = −2x₁ − 3x₂  (đường đồng mức song song).", WHITE, 20),
            ("• Đẩy mặt phẳng −2x₁ − 3x₂ = c theo hướng (2, 3) tới biên.", CYAN, 20),
            ("• Chạm cuối cùng tại đỉnh (0, 4)  ⇒  f* = −12.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_2d), FadeIn(card1), run_time=2.2,
        )

        # Sweep level line 2*x1 + 3*x2 = k from k=1.5 to k=12.0
        k_tr = ValueTracker(1.5)

        def make_lp_sweep():
            k = k_tr.get_value()
            # Line 2*x1 + 3*x2 = k -> endpoints clipped cleanly
            p_a = pt2(-0.2, (k + 0.4) / 3.0)
            p_b = pt2(min(4.5, k / 2.0 + 0.2), max(-0.2, (k - 2.0 * min(4.5, k / 2.0 + 0.2)) / 3.0))
            at_opt = abs(k - 12.0) < 0.25
            col = GOLD if at_opt else CYAN
            line = Line(p_a, p_b, color=col, stroke_width=4.0)
            glow = Line(p_a, p_b, color=col, stroke_width=10.0, stroke_opacity=0.18)
            # Best feasible point along sweep
            if k <= 8.0:
                bx, by = 0.0, k / 3.0
            elif k <= 12.0:
                bx, by = 0.0, k / 3.0
            else:
                bx, by = 0.0, 4.0
            dp = Dot(pt2(bx, by), radius=0.095, color=col)
            status = "ĐỈNH TỐI ƯU (0,4) ✓" if at_opt else "ĐANG TRƯỢT..."
            read = fit_readout(f"f = −{k:.2f}  ·  Đỉnh (0, {by:.2f})  [{status}]", col)
            return VGroup(glow, line, dp, read)

        lp_obj = always_redraw(make_lp_sweep)
        self.add(lp_obj)
        self.play(k_tr.animate.set_value(12.0), run_time=14.0, rate_func=smooth)
        d_lp = Dot(pt2(0, 4), radius=0.11, color=GOLD)
        l_lp = Text("LP: (0,4), f*=−12", font=SANS, font_size=17, color=GOLD).next_to(d_lp, RIGHT, buff=0.12)
        self.play(FadeIn(d_lp), FadeIn(l_lp), run_time=1.0)
        self.wait(4.5)
        self.play(k_tr.animate.set_value(6.0), run_time=7.0, rate_func=smooth)
        self.play(k_tr.animate.set_value(12.0), run_time=8.0, rate_func=smooth)
        self.wait(2.5)
        self.remove(lp_obj)
        self.play(FadeOut(Group(cap1, card1, d_lp, l_lp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Tầng QP — Phạt bậc hai kéo nghiệm vào giữa cạnh (1.5, 2.5)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Tầng 2 (QP) · Đường tròn quanh (2, 3) chạm cạnh tại (1.5, 2.5)", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Thêm phạt rủi ro bậc hai:  min −2x₁ − 3x₂ + ½(x₁² + x₂²):", GOLD, 21),
            ("• Nghiệm tự do x_free = (2, 3) có 2 + 3 = 5 > 4 (ngoài miền).", CORAL, 20),
            ("• Chiếu lên cạnh x₁ + x₂ = 4:  φ(x₁) = x₁² − 3x₁ − 4.", CYAN, 20),
            ("• Cực tiểu nằm GIỮA cạnh:  x* = (1.5, 2.5),  f* = −6.25.", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        d_free = Dot(pt2(2, 3), radius=0.095, color=CORAL)
        l_free = Text("x_free=(2,3)", font=SANS, font_size=17, color=CORAL).next_to(d_free, UP, buff=0.08)
        self.play(FadeIn(d_free), FadeIn(l_free), run_time=1.0)

        r_tr = ValueTracker(0.18)
        r_qp = math.sqrt(0.5)

        def make_qp_circ():
            r = r_tr.get_value()
            hit = abs(r - r_qp) < 0.05
            col = GOLD if hit else CYAN
            circ = Circle(radius=r * 0.90, color=col, stroke_width=3.6).move_to(pt2(2, 3))
            glow = Circle(radius=r * 0.90, color=col, stroke_width=10.0, stroke_opacity=0.16).move_to(pt2(2, 3))
            px = 2.0 - r / math.sqrt(2.0)
            py = 3.0 - r / math.sqrt(2.0)
            seg = Line(pt2(2, 3), pt2(px, py), color=GOLD, stroke_width=2.8)
            dp = Dot(pt2(px, py), radius=0.095, color=col)
            f_val = -6.5 + 0.5 * r * r
            status = "TIẾP XÚC (1.5, 2.5) ✓" if hit else "ĐANG MỞ RỘNG"
            read = fit_readout(f"r = {r:.2f}  ·  f = {f_val:.2f}   [{status}]", col)
            return VGroup(glow, circ, seg, dp, read)

        qp_obj = always_redraw(make_qp_circ)
        self.add(qp_obj)
        self.play(r_tr.animate.set_value(r_qp), run_time=12.0, rate_func=smooth)
        d_qp = Dot(pt2(1.5, 2.5), radius=0.11, color=GOLD)
        l_qp = Text("QP: (1.5, 2.5), f*=−6.25", font=SANS, font_size=16, color=GOLD).next_to(d_qp, LEFT, buff=0.10)
        self.play(FadeIn(d_qp), FadeIn(l_qp), run_time=1.0)
        self.wait(4.5)
        self.play(r_tr.animate.set_value(1.55), run_time=9.0, rate_func=smooth)
        self.play(r_tr.animate.set_value(r_qp), run_time=9.0, rate_func=smooth)
        self.wait(2.5)
        self.remove(qp_obj)
        self.play(FadeOut(Group(cap2, card2, d_free, l_free, d_qp, l_qp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Tầng QCQP/SOCP — Giao hình tròn năng lượng ||x||₂ ≤ 2
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Tầng 3 (QCQP / SOCP) · Thêm hình tròn năng lượng ‖x‖₂ ≤ 2", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Thêm ràng buộc nón bậc hai:  √(x₁² + x₂²) ≤ 2  (tức x₁² + x₂² ≤ 4):", GOLD, 21),
            ("• Miền khả thi mới là giao tam giác với hình tròn bán kính 2.", CYAN, 20),
            ("• Theo Cauchy–Schwarz:  −2x₁ − 3x₂ ≥ −2√13 ≈ −7.211.", MINT, 20),
            ("• Đạt tại biên cong:  x* = (2/√13)(2, 3) ≈ (1.11, 1.66).", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        disk = Sector(
            radius=2.0 * 0.90, angle=PI / 2, start_angle=0,
            arc_center=pt2(0, 0),
            fill_color=MINT, fill_opacity=0.22,
            stroke_color=MINT, stroke_width=3.6,
        )
        self.play(Create(disk), run_time=1.6)

        ang_tr = ValueTracker(0.05)

        def make_socp_probe():
            th = ang_tr.get_value()
            x1 = 2.0 * math.cos(th)
            x2 = 2.0 * math.sin(th)
            val = -2.0 * x1 - 3.0 * x2
            opt_th = math.atan2(3.0, 2.0)
            at_opt = abs(th - opt_th) < 0.06
            col = GOLD if at_opt else LAVENDER
            dp = Dot(pt2(x1, x2), radius=0.105, color=col)
            rad_line = Line(pt2(0, 0), pt2(x1, x2), color=col, stroke_width=2.8)
            # Tangent/level line through (x1, x2): 2*u1 + 3*u2 = -val
            c_lvl = -val
            p_l1 = pt2(-0.1, (c_lvl + 0.2) / 3.0)
            p_l2 = pt2(min(4.2, c_lvl / 2.0 + 0.1), max(-0.1, (c_lvl - 2.0 * min(4.2, c_lvl / 2.0 + 0.1)) / 3.0))
            lvl = DashedLine(p_l1, p_l2, color=col, stroke_width=2.8)
            status = "TỐI ƯU −2√13 ✓" if at_opt else "QUÉT TRÊN CUNG ‖x‖₂=2"
            read = fit_readout(f"x=({x1:.2f},{x2:.2f})  ·  f = {val:.3f}  [{status}]", col)
            return VGroup(rad_line, lvl, dp, read)

        socp_obj = always_redraw(make_socp_probe)
        self.add(socp_obj)
        opt_th = math.atan2(3.0, 2.0)
        self.play(ang_tr.animate.set_value(PI / 2 - 0.05), run_time=14.0, rate_func=smooth)
        self.play(ang_tr.animate.set_value(opt_th), run_time=10.0, rate_func=smooth)
        d_socp = Dot(pt2(x_socp[0], x_socp[1]), radius=0.11, color=GOLD)
        l_socp = Text("SOCP: (1.11, 1.66)", font=SANS, font_size=16, color=GOLD).next_to(d_socp, RIGHT, buff=0.12)
        self.play(FadeIn(d_socp), FadeIn(l_socp), run_time=1.0)
        self.wait(4.5)
        self.play(ang_tr.animate.set_value(0.35), run_time=4.5, rate_func=smooth)
        self.play(ang_tr.animate.set_value(opt_th), run_time=4.5, rate_func=smooth)
        self.wait(1.5)
        self.remove(socp_obj)
        self.play(FadeOut(Group(cap3, card3, disk, d_socp, l_socp, base_2d)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Lorentz Cone & Nested Hierarchy
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Nón bậc hai (Lorentz Cone) & Hệ phân cấp", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Tại sao phải chọn tầng THẤP NHẤT có thể?", GOLD, 21),
            ("• LP ⊂ QP ⊂ QCQP ⊂ SOCP ⊂ SDP ⊂ CP (sức biểu diễn tăng dần).", CYAN, 20),
            ("• LP giải hàng triệu biến trong vài giây; SDP tốn bộ nhớ bậc cao.", CORAL, 20),
            ("• Bộ giải nón (Clarabel, OSQP, CVXPY) tự động khớp cấu trúc nón.", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        th_c = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        cone_rings = [
            np.column_stack([
                r * np.cos(th_c),
                r * np.sin(th_c),
                np.full_like(th_c, r - 1.1),
            ])
            for r in (0.55, 1.15, 1.75)
        ]
        gen_angles = [0, math.pi / 3, 2 * math.pi / 3, math.pi, 4 * math.pi / 3, 5 * math.pi / 3]

        def make_3d_cone():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.05, azim=az)
            g = VGroup()
            apex = np.array([0.0, 0.0, -1.1]) @ R.T
            ap2 = np.array([apex[0] * 0.95, 0.35 + apex[1] * 0.95, 0.0])
            for pts3, col in zip(cone_rings, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.6, stroke_opacity=0.85).set_points_smoothly(pts2))
            for ga in gen_angles:
                top3 = np.array([1.75 * math.cos(ga), 1.75 * math.sin(ga), 1.75 - 1.1]) @ R.T
                tp2 = np.array([top3[0] * 0.95, 0.35 + top3[1] * 0.95, 0.0])
                g.add(Line(ap2, tp2, color=TEAL, stroke_width=2.0, stroke_opacity=0.55))
            g.add(Dot(ap2, radius=0.10, color=GOLD))
            return g

        cone_3d = always_redraw(make_3d_cone)
        self.add(cone_3d)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(cone_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hệ phân cấp Bài toán Chuẩn", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Bao hàm:  LP ⊂ QP ⊂ QCQP ⊂ SOCP ⊂ SDP ⊂ CP.", GOLD, 21),
            ("• Tầng LP:  đa diện + mục tiêu tuyến tính  →  f* = −12 tại (0, 4).", CYAN, 20),
            ("• Tầng QP:  phạt bậc hai  →  f* = −6.25 tại giữa cạnh (1.5, 2.5).", MINT, 20),
            ("• Tầng SOCP:  nón ‖x‖₂ ≤ 2  →  f* = −2√13 ≈ −7.211 tại (1.11, 1.66).", LAVENDER, 20),
            ("• Bài học 05-00 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
