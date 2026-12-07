"""Manim 3D-neon reel (>= 3 min): QCQP — Ellipsoid Intersection, Disk Projection, KKT & 3D Cylinder Cut.
Lesson: 05-03 Quadratically Constrained Quadratic Programming (QCQP).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-03 ────────────────────────────────
# min (x1 - 3)^2 + (x2 - 4)^2  s.t.  x1^2 + x2^2 <= 4 (R = 2)
# x_free = (3, 4), ||a||_2 = 5 > 2
# x* = 2 * (3, 4) / 5 = (1.2, 1.6), f0* = (5 - 2)^2 = 9
# grad f0(x*) = 2(x* - a) = (-3.6, -4.8), grad g1(x*) = 2x* = (2.4, 3.2)
# grad f0(x*) + 1.5 * grad g1(x*) = (0, 0) => lambda* = 1.5 > 0
X_FREE = np.array([3.0, 4.0])
X_STAR = np.array([1.2, 1.6])
THETA_STAR = math.atan2(4.0, 3.0)
assert abs(np.linalg.norm(X_STAR) - 2.0) < 1e-12
assert abs(np.sum((X_STAR - X_FREE) ** 2) - 9.0) < 1e-12
assert np.allclose(2.0 * (X_STAR - X_FREE) + 1.5 * (2.0 * X_STAR), [0.0, 0.0])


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


def fit_readout(txt, color, y=-2.22, max_w=5.30, sz=18):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptQCQP(Scene):
    def construct(self):
        stars = make_starfield(90, seed=503)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-03", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch QCQP", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Ràng Buộc Bậc Hai · Chiếu Lên Hình Cầu · KKT", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt2(x1, x2):
            return np.array([-0.55 + x1 * 0.58, -0.55 + x2 * 0.58, 0.0])

        ax_x1 = Arrow(pt2(-2.6, 0), pt2(4.4, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=1.8)
        ax_x2 = Arrow(pt2(0, -2.5), pt2(0, 4.8), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=1.8)
        disk = Circle(radius=2.0 * 0.58, color=TEAL, fill_color=TEAL, fill_opacity=0.22, stroke_width=3.0).move_to(pt2(0, 0))
        d_free = Dot(pt2(3, 4), radius=0.095, color=CORAL)
        l_free = Text("a = (3, 4)", font=SANS, font_size=15, color=CORAL).next_to(pt2(3, 4), RIGHT, buff=0.06)
        ray_a = DashedLine(pt2(0, 0), pt2(3, 4), color=WHITE, stroke_opacity=0.35, stroke_width=1.6)
        base1 = VGroup(ax_x1, ax_x2, disk, ray_a, d_free, l_free)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Expanding Objective Circles & Tangency at x*=(1.2, 1.6)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Ví dụ bài học: min ‖x − (3,4)‖₂²  s.t.  x₁² + x₂² ≤ 4", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Chiếu điểm a = (3, 4) lên hình tròn bán kính R = 2:", GOLD, 20),
            ("• Điểm tự do x_free = (3, 4) có ‖a‖₂ = 5 > 2 (nằm ngoài miền khả thi!).", CORAL, 20),
            ("• Phồng đường đồng mức tròn tâm (3, 4) đến khi tiếp xúc đĩa x₁²+x₂² ≤ 4.", CYAN, 20),
            ("• Nghiệm tối ưu: x* = 2·(3, 4)/5 = (1.2, 1.6),  f₀* = (5 − 2)² = 9 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        rad_tr = ValueTracker(0.5)

        def make_qcqp_circles():
            r = rad_tr.get_value()
            at_opt = abs(r - 3.0) < 0.08
            col = GOLD if at_opt else PINK
            c_obj = Circle(radius=r * 0.58, color=col, stroke_width=3.2).move_to(pt2(3, 4))
            g = VGroup(c_obj)
            if r >= 2.92:
                g.add(Dot(pt2(1.2, 1.6), radius=0.095, color=GOLD))
                if at_opt:
                    g.add(Text("x*=(1.2,1.6)", font=SANS, font_size=15, color=GOLD).next_to(pt2(1.2, 1.6), LEFT, buff=0.08))
            fval = r * r
            msg = f"Bán kính r = {r:.2f}  ·  f₀ = {fval:.2f}  {'✓ TIẾP XÚC x* (f₀*=9)' if at_opt else ''}"
            g.add(fit_readout(msg, col))
            return g

        circ_obj = always_redraw(make_qcqp_circles)
        self.add(circ_obj)
        self.play(rad_tr.animate.set_value(3.0), run_time=14.0, rate_func=smooth)
        self.wait(2.5)
        self.play(rad_tr.animate.set_value(4.2), run_time=8.5, rate_func=smooth)
        self.play(rad_tr.animate.set_value(3.0), run_time=13.5, rate_func=smooth)
        self.wait(1.5)
        self.remove(circ_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): KKT Alignment on Disk Boundary (∇f0 + λ∇g1 = 0)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Kiểm chứng KKT: ∇f₀(x*) + λ∇g₁(x*) = 0  (λ = 1.5)", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Điều kiện KKT tại biên hình tròn x₁² + x₂² = 4:", GOLD, 20),
            ("• ∇f₀(x) = 2(x − a) (đỏ) hướng ra khỏi tâm mục tiêu a = (3, 4).", CORAL, 20),
            ("• ∇g₁(x) = 2x (xanh) là pháp tuyến hướng ra ngoài hình tròn.", CYAN, 20),
            ("• Chỉ tại x* = (1.2, 1.6): ∇f₀ = (−3.6, −4.8) = −1.5·(2.4, 3.2) ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt_kkt(x1, x2):
            return np.array([-0.25 + x1 * 0.72, 0.05 + x2 * 0.72, 0.0])

        disk2 = Circle(radius=2.0 * 0.72, color=TEAL, fill_color=TEAL, fill_opacity=0.20, stroke_width=2.8).move_to(pt_kkt(0, 0))
        a2 = Dot(pt_kkt(3.0, 4.0), radius=0.075, color=CORAL)
        base2 = VGroup(disk2, a2)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base2), run_time=1.4)

        th_tr = ValueTracker(-0.4)

        def make_kkt_vecs():
            th = th_tr.get_value()
            x = np.array([2.0 * math.cos(th), 2.0 * math.sin(th)])
            gf0 = 2.0 * (x - X_FREE)
            gg1 = 2.0 * x
            # Scale vectors for clear visibility
            p0 = pt_kkt(x[0], x[1])
            v_f0 = Arrow(p0, pt_kkt(x[0] + 0.25 * gf0[0], x[1] + 0.25 * gf0[1]), buff=0, color=CORAL, stroke_width=3.2)
            v_g1 = Arrow(p0, pt_kkt(x[0] + 0.25 * gg1[0], x[1] + 0.25 * gg1[1]), buff=0, color=CYAN, stroke_width=3.2)
            at_kkt = abs(th - THETA_STAR) < 0.06
            col = GOLD if at_kkt else WHITE
            dot_x = Dot(p0, radius=0.095, color=col)
            # Cosine similarity between gf0 and -gg1
            cos_sim = float(np.dot(gf0, -gg1) / (np.linalg.norm(gf0) * np.linalg.norm(gg1) + 1e-9))
            msg = f"θ={math.degrees(th):.0f}°  ·  cos(∇f₀, −∇g₁) = {cos_sim:.3f}  {'✓ KKT (λ=1.5)' if at_kkt else ''}"
            return VGroup(v_f0, v_g1, dot_x, fit_readout(msg, col))

        kkt_obj = always_redraw(make_kkt_vecs)
        self.add(kkt_obj)
        self.play(th_tr.animate.set_value(2.4), run_time=15.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(THETA_STAR), run_time=12.0, rate_func=smooth)
        self.wait(2.5)
        self.play(th_tr.animate.set_value(0.2), run_time=4.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(THETA_STAR), run_time=4.5, rate_func=smooth)
        self.remove(kkt_obj)
        self.play(FadeOut(Group(cap2, card2, base2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Ellipsoid Intersection & Convexity (P_i ≽ 0)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Miền khả thi QCQP: Giao của các hình Elip (Pᵢ ≽ 0)", color=PINK, size=21, y=4.08)
        card3 = badge_box([
            ("Hình học tổng quát của QCQP lồi:", PINK, 20),
            ("• Mỗi ràng buộc ½xᵀPᵢx + qᵢᵀx + rᵢ ≤ 0 (Pᵢ ≽ 0) là một hình Elip lồi.", CYAN, 20),
            ("• Giao của các hình Elip vẫn là một tập LỒI (tính chất bảo toàn lồi!).", MINT, 20),
            ("• Bao hàm trực tiếp LP ⊂ QP ⊂ QCQP ⊂ SOCP (nón bậc hai).", GOLD, 20),
        ], y=-4.85, h=2.65, accent=PINK)

        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        shift_tr = ValueTracker(-1.3)

        def make_ellipsoids():
            dx = shift_tr.get_value()
            e1 = Ellipse(width=3.2, height=2.0, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.0).move_to([0.2, 0.35, 0]).rotate(0.35)
            e2 = Ellipse(width=2.2, height=3.1, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.14, stroke_width=3.0).move_to([dx, 0.35, 0]).rotate(-0.25)
            l1 = Text("g₁(x) ≤ 0", font=SANS, font_size=15, color=CYAN).next_to(e1, RIGHT, buff=0.06)
            l2 = Text("g₂(x) ≤ 0", font=SANS, font_size=15, color=LAVENDER).next_to(e2, LEFT, buff=0.06)
            read = fit_readout(f"Khoảng dịch Δ = {dx:+.2f}  ·  Giao các Elip luôn LỒI (Pᵢ ≽ 0)", MINT)
            return VGroup(e1, e2, l1, l2, read)

        ell_obj = always_redraw(make_ellipsoids)
        self.add(ell_obj)
        self.play(shift_tr.animate.set_value(0.95), run_time=15.0, rate_func=smooth)
        self.play(shift_tr.animate.set_value(-0.85), run_time=11.0, rate_func=smooth)
        self.play(shift_tr.animate.set_value(0.45), run_time=11.0, rate_func=smooth)
        self.remove(ell_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Paraboloid Sliced by Constraint Cylinder
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Mặt parabol f₀(x) bị cắt bởi hình trụ x₁² + x₂² ≤ 4", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Góc nhìn 3D của bài toán QCQP:", LAVENDER, 20),
            ("• Mặt parabol lồi f₀(x) = (x₁−3)² + (x₂−4)² có đáy tại (3, 4, 0).", CORAL, 20),
            ("• Hình trụ thẳng đứng x₁² + x₂² ≤ 4 cắt qua mặt parabol tạo đường cong biên.", CYAN, 20),
            ("• Điểm thấp nhất trên đường cắt chính là x* = (1.2, 1.6),  f₀* = 9 ✓", GOLD, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        ang = ValueTracker(0.4)
        c3 = np.array([-0.25, 0.25, 0.0])

        def p3(x, y, z):
            R = rot_matrix(elev=0.64, azim=ang.get_value())
            return c3 + (R @ np.array([x, y, z])) * 0.44

        def make_qcqp3d():
            g = VGroup()
            # Base disk x^2 + y^2 = 4 at z=0
            base_pts = [p3(2.0 * math.cos(t), 2.0 * math.sin(t), 0) for t in np.linspace(0, TAU, 48)]
            c_base = VMobject(color=TEAL, stroke_width=2.6)
            c_base.set_points_as_corners(base_pts)
            g.add(c_base)
            # Top cylinder ring at z=4.5
            top_pts = [p3(2.0 * math.cos(t), 2.0 * math.sin(t), 4.5) for t in np.linspace(0, TAU, 48)]
            c_top = VMobject(color=TEAL, stroke_width=1.8, stroke_opacity=0.55)
            c_top.set_points_as_corners(top_pts)
            g.add(c_top)
            # Vertical cylinder ribs
            for t in np.linspace(0, TAU, 8, endpoint=False):
                g.add(Line(p3(2 * math.cos(t), 2 * math.sin(t), 0), p3(2 * math.cos(t), 2 * math.sin(t), 4.5), color=TEAL, stroke_opacity=0.32, stroke_width=1.4))
            # Paraboloid level rings centered at (3, 4)
            for rad, col in [(1.0, CORAL), (2.0, PINK), (3.0, GOLD)]:
                pts = [p3(3.0 + rad * math.cos(t), 4.0 + rad * math.sin(t), (rad ** 2) * 0.16) for t in np.linspace(0, TAU, 48)]
                ring = VMobject(color=col, stroke_width=2.2, stroke_opacity=0.80)
                ring.set_points_as_corners(pts)
                g.add(ring)
            # Intersection curve on cylinder wall: z = ((2cos t - 3)^2 + (2sin t - 4)^2) * 0.16
            inter_pts = []
            for t in np.linspace(0, TAU, 60):
                x1, x2 = 2.0 * math.cos(t), 2.0 * math.sin(t)
                z = ((x1 - 3.0) ** 2 + (x2 - 4.0) ** 2) * 0.16
                inter_pts.append(p3(x1, x2, z))
            inter_c = VMobject(color=CYAN, stroke_width=3.4)
            inter_c.set_points_as_corners(inter_pts)
            g.add(inter_c)
            g.add(Dot(p3(3.0, 4.0, 0.0), radius=0.075, color=CORAL))
            g.add(Dot(p3(1.2, 1.6, 9.0 * 0.16), radius=0.10, color=GOLD))
            g.add(fit_readout("Điểm thấp nhất trên trụ cắt: x* = (1.2, 1.6),  f₀* = 9 ✓", GOLD))
            return g

        q3_obj = always_redraw(make_qcqp3d)
        self.add(q3_obj)
        self.play(ang.animate.set_value(0.4 + TAU * 0.7), run_time=19.0, rate_func=linear)
        self.play(ang.animate.set_value(0.4 + TAU * 1.25), run_time=18.0, rate_func=linear)
        self.remove(q3_obj)
        self.play(FadeOut(Group(cap4, card4)), FadeOut(stage), run_time=1.5)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~21s): Summary Formula Card (Formulas at the end)
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Quy hoạch QCQP", color=GOLD, size=24, y=4.05)
        summary = badge_box([
            ("• Dạng chuẩn: min ½xᵀP₀x + q₀ᵀx + r₀  s.t.  ½xᵀPᵢx + qᵢᵀx + rᵢ ≤ 0.", CYAN, 21),
            ("• Điều kiện LỒI: P₀ ≽ 0 và mọi Pᵢ ≽ 0 (giao các hình Elip).", GOLD, 21),
            ("• Ví dụ bài học: min ‖x − (3,4)‖₂² s.t. ‖x‖₂² ≤ 4 ⇒ x*=(1.2, 1.6), f₀*=9.", MINT, 21),
            ("• KKT: ∇f₀(x*) + λ∇g₁(x*) = (−3.6,−4.8) + 1.5(2.4,3.2) = 0.", PINK, 21),
            ("• Phân cấp: LP ⊂ QP ⊂ QCQP ⊂ SOCP (đổi qua phân rã Cholesky Pᵢ = LᵢᵀLᵢ).", LAVENDER, 21),
            ("• Bài học 05-03 · Tối ưu hóa cho Khoa học Dữ liệu.", TEAL, 20),
        ], y=0.25, w=8.2, h=5.0, accent=GOLD)

        self.play(FadeIn(cap5), FadeIn(summary), run_time=1.8)
        self.play(summary[1].animate.scale(1.02), run_time=5.0, rate_func=there_and_back)
        self.play(summary[0].animate.set_stroke(color=CYAN, width=2.8), run_time=5.0, rate_func=there_and_back)
        self.play(summary[1].animate.scale(1.015), run_time=7.0, rate_func=there_and_back)
        self.wait(1.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.5)
        self.wait(0.3)
