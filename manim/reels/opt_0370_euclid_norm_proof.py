"""Manim 3D-neon reel (>= 3 min): Euclidean Norm Convexity Proof (3 Methods).
Lesson: 03-07 Chuan Euclidean - L2 - la Loi (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 03-07 ───────────────────────────────────
# Worked example at x = (3, 4)^T: ||x||_2 = 5
X_EX = np.array([3.0, 4.0])
NORM_X = float(np.linalg.norm(X_EX))
GRAD_X = X_EX / NORM_X                           # (0.6, 0.8)
H_EX = (1.0 / NORM_X) * (np.eye(2) - np.outer(X_EX, X_EX) / (NORM_X ** 2))
# H_EX = (1/125) * [[16, -12], [-12, 9]]
assert abs(NORM_X - 5.0) < 1e-9
assert np.allclose(GRAD_X, [0.6, 0.8])
assert np.allclose(H_EX, np.array([[16.0, -12.0], [-12.0, 9.0]]) / 125.0)
assert abs(np.trace(H_EX) - 0.2) < 1e-9 and abs(np.linalg.det(H_EX)) < 1e-12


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


class OptEuclidNormProof(Scene):
    def construct(self):
        stars = make_starfield(90, seed=370)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · CHỨNG MINH CHUẨN EUCLID LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ba Góc Nhìn Về Chuẩn ‖x‖₂", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Mặt Nón · Tam Giác · Hessian", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): 3D Neon Cone z = ||x||_2 Rotating Smoothly
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Đồ thị 3D của ‖x‖₂ là mặt nón nhọn tại gốc — lồi nhưng không khả vi ở 0!", color=CYAN, size=21, y=4.05)
        card1 = badge_box([
            ("Hình học mặt nón z = √(x₁² + x₂²):", GOLD, 22),
            ("• Tại đỉnh x = (0, 0), mặt nón nhọn → không tồn tại gradient!", CORAL, 20),
            ("• Dọc mọi tia xuất phát từ gốc, mặt nón là đường thẳng (độ cong = 0).", WHITE, 20),
            ("• Nhờ vậy ‖x‖₂ lồi nhưng KHÔNG lồi chặt (khác hẳn ‖x‖₂²)!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CYAN)
        self.play(FadeIn(cap1), FadeIn(card1), run_time=1.6)

        az_tr = ValueTracker(0.3)

        def make_cone_3d():
            az = az_tr.get_value()
            R = rot_matrix(0.52, az)
            sc = 0.86
            base_c = O + UP * 0.35
            g = VGroup()
            # 5 horizontal neon rings z = r in [0.4, 0.8, 1.2, 1.6, 2.0]
            ts = np.linspace(0, 2 * math.pi, 48)
            for idx, r in enumerate([0.45, 0.90, 1.35, 1.80, 2.15]):
                pts3 = np.column_stack([r * np.cos(ts), r * np.sin(ts), np.full_like(ts, r)])
                rot = pts3 @ R.T
                p2 = [base_c + np.array([p[0] * sc, p[1] * sc, 0.0]) for p in rot]
                col = interpolate_color(ManimColor(MINT), ManimColor(CYAN), idx / 4.0)
                g.add(VMobject(color=col, stroke_width=2.8).set_points_smoothly(p2))
            # 8 straight generator rays from apex (0,0,0) to top ring
            apex = base_c
            for k in range(8):
                a = k * math.pi / 4.0
                tip3 = np.array([2.15 * math.cos(a), 2.15 * math.sin(a), 2.15])
                tip_r = R @ tip3
                p_tip = base_c + np.array([tip_r[0] * sc, tip_r[1] * sc, 0.0])
                col_ray = GOLD if k == 0 else LAVENDER
                g.add(Line(apex, p_tip, color=col_ray, stroke_width=2.8 if k == 0 else 1.8, stroke_opacity=0.95 if k == 0 else 0.55))
            g.add(Dot(apex, radius=0.095, color=CORAL))
            read = Text(f"Góc xoay={math.degrees(az)%360:05.1f}°  |  Tia vàng: f(tv) = |t|‖v‖₂ (đường thẳng!)", font=SANS, font_size=19, color=GOLD).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            g.add(read)
            return g

        cone_obj = always_redraw(make_cone_3d)
        self.add(cone_obj)
        self.play(az_tr.animate.set_value(0.3 + 2.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.5)
        self.remove(cone_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Method 1 & 3 — Triangle Inequality & Cauchy-Schwarz
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Cách 1 & 3: Bất đẳng thức Tam giác ‖θx + (1−θ)y‖₂ ≤ θ‖x‖₂ + (1−θ)‖y‖₂", color=MINT, size=21, y=4.05)
        card2 = badge_box([
            ("Chứng minh đúng tại mọi x ∈ ℝⁿ (kể cả đỉnh nhọn x = 0!):", GOLD, 21),
            ("• Đặt u = θx, v = (1−θ)y. Cạnh thứ 3 u + v luôn ngắn hơn tổng hai cạnh!", CYAN, 20),
            ("• Cauchy–Schwarz: xᵀy ≤ ‖x‖₂‖y‖₂ ⇒ ‖u+v‖₂² ≤ (‖u‖₂ + ‖v‖₂)².", WHITE, 20),
            ("• Đẳng thức xảy ra đúng khi x, y cùng hướng tia (không lồi chặt)!", PINK, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        O2 = O + np.array([-1.6, -1.25, 0.0])
        sc2 = 1.05
        d_o2 = Dot(O2, radius=0.08, color=WHITE)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(d_o2), run_time=1.6)

        ang_y = ValueTracker(1.9)  # angle between x=(3.2, 0.3) and y

        def make_tri_probe():
            a = ang_y.get_value()
            vx = np.array([3.0, 0.4])
            vy = np.array([2.6 * math.cos(a), 2.6 * math.sin(a)])
            th = 0.5
            u = th * vx
            v = (1.0 - th) * vy
            uv = u + v
            pu = O2 + np.array([u[0] * sc2, u[1] * sc2, 0.0])
            puv = O2 + np.array([uv[0] * sc2, uv[1] * sc2, 0.0])
            arr_u = Arrow(O2, pu, buff=0, color=CYAN, stroke_width=4.0, max_tip_length_to_length_ratio=0.18)
            arr_v = Arrow(pu, puv, buff=0, color=GOLD, stroke_width=4.0, max_tip_length_to_length_ratio=0.18)
            arr_uv = Arrow(O2, puv, buff=0, color=MINT, stroke_width=5.0, max_tip_length_to_length_ratio=0.16)
            lhs = float(np.linalg.norm(uv))
            rhs = float(np.linalg.norm(u) + np.linalg.norm(v))
            gap = rhs - lhs
            read = Text(f"‖u+v‖₂ = {lhs:.2f}  ≤  ‖u‖₂+‖v‖₂ = {rhs:.2f}   (chênh lệch {gap:.2f} ≥ 0 ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(arr_u, arr_v, arr_uv, read)

        tri_obj = always_redraw(make_tri_probe)
        self.add(tri_obj)
        self.play(ang_y.animate.set_value(0.13), run_time=15.0, rate_func=smooth)
        self.wait(3.5)
        self.play(ang_y.animate.set_value(2.15), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.remove(tri_obj)
        self.play(FadeOut(Group(cap2, card2, d_o2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Method 2 — Worked Hessian Example at x = (3, 4)^T
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Cách 2 (Ví dụ bài học): Hessian tại x = (3, 4)ᵀ có λ₁ = 0.2, λ₂ = 0!", color=GOLD, size=21, y=4.05)
        card3 = badge_box([
            ("Tính tay tại x = (3, 4)ᵀ  (‖x‖₂ = 5, ∇f = (0.6, 0.8)ᵀ):", GOLD, 21),
            ("• H = (1/125)[[16, −12], [−12, 9]]  →  tr(H) = 0.2,  det(H) = 0.", CYAN, 20),
            ("• Theo phương tiếp tuyến t = (−0.8, 0.6):  tᵀHt = λ₁ = 0.2 > 0 (cong tròn).", MINT, 20),
            ("• Theo phương bán kính r = (0.6, 0.8):  rᵀHr = λ₂ = 0 (tia thẳng) ⇒ H ⪰ 0 ✓!", PINK, 19),
        ], y=-4.95, h=2.70, accent=GOLD)

        O3 = O + np.array([-1.35, -1.35, 0.0])
        sc3 = 0.56
        pt3 = lambda x, y: O3 + np.array([x * sc3, y * sc3, 0.0])
        ax_x3 = Arrow(pt3(-0.5, 0), pt3(6.2, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y3 = Arrow(pt3(0, -0.5), pt3(0, 6.2), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        # Level circle ||x||_2 = 5 (arc in Q1)
        arc_ts = np.linspace(-0.08, math.pi / 2 + 0.08, 60)
        arc_lvl = VMobject(color=CYAN, stroke_width=2.8, stroke_opacity=0.70).set_points_smoothly([pt3(5 * math.cos(t), 5 * math.sin(t)) for t in arc_ts])
        px3 = pt3(3.0, 4.0)
        ray3 = DashedLine(pt3(0, 0), pt3(4.2, 5.6), color=PINK, stroke_width=2.4)
        dx3 = Dot(px3, radius=0.10, color=GOLD)
        lx3 = Text("x=(3,4), ‖x‖₂=5", font=SANS, font_size=17, color=GOLD).next_to(dx3, UL, buff=0.12)
        g3_base = VGroup(ax_x3, ax_y3, arc_lvl, ray3, dx3, lx3)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(g3_base), run_time=1.8)

        # Rotate unit test vector v(phi) = cos(phi)*e_r + sin(phi)*e_t around x=(3,4)
        e_r = np.array([0.6, 0.8])
        e_t = np.array([-0.8, 0.6])
        ph3 = ValueTracker(0.0)

        def make_hess3():
            ph = ph3.get_value()
            v = math.cos(ph) * e_r + math.sin(ph) * e_t
            curv = float(v @ H_EX @ v)  # = 0.2 * sin^2(phi) >= 0
            on_r = abs(math.sin(ph)) < 0.14
            on_t = abs(math.cos(ph)) < 0.14
            col = PINK if on_r else (MINT if on_t else CYAN)
            v_arr = Arrow(px3, px3 + np.array([v[0] * 1.35, v[1] * 1.35, 0.0]), buff=0, color=col, stroke_width=4.6, max_tip_length_to_length_ratio=0.22)
            note = "Bán kính: λ₂ = 0" if on_r else ("Tiếp tuyến: λ₁ = 0.20" if on_t else "≥ 0 ✓")
            read = Text(f"vᵀ H v = {curv:.3f} ≥ 0   ({note})", font=SANS, font_size=19, color=col).scale_to_fit_width(7.2).move_to([0, -2.95, 0])
            return VGroup(v_arr, read)

        h3_obj = always_redraw(make_hess3)
        self.add(h3_obj)
        self.play(ph3.animate.set_value(math.pi / 2), run_time=7.0, rate_func=smooth)
        self.wait(3.5)
        self.play(ph3.animate.set_value(2.5 * math.pi), run_time=23.5, rate_func=linear)
        self.wait(4.5)
        self.remove(h3_obj)
        self.play(FadeOut(Group(cap3, card3, g3_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Compare ||x||_2 (Convex) vs ||x||_2^2 (2-Strongly Convex)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phân biệt quan trọng: ‖x‖₂ (lồi, có góc nhọn) vs. ‖x‖₂² (2-lồi mạnh)", color=LAVENDER, size=21, y=4.05)
        card4 = badge_box([
            ("So sánh lát cắt 1D dọc theo đường thẳng qua gốc x = t·v:", GOLD, 21),
            ("• ‖t·v‖₂ = |t| (chữ V): đạo hàm nhảy bậc tại 0, f'' = 0 trên hai nhánh.", CYAN, 20),
            ("• ‖t·v‖₂² = t² (parabol): trơn khắp nơi, f'' = 2 > 0 (2-lồi mạnh ✓).", LAVENDER, 20),
            ("• Ứng dụng: phạt ‖x‖₂ (Group Lasso) & bình phương tối thiểu ‖Ax−b‖₂²!", MINT, 20),
        ], y=-4.95, h=2.70, accent=LAVENDER)

        def pt4(x, y):
            return O + np.array([x * 1.15, (y - 1.55) * 1.05, 0.0])

        ax_x4 = Arrow(pt4(-2.2, 0), pt4(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y4 = Arrow(pt4(0, -0.3), pt4(0, 3.8), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs4 = np.linspace(-1.95, 1.95, 100)
        v_crv = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt4(x, abs(x)) for x in xs4])
        q_crv = VMobject(color=LAVENDER, stroke_width=3.8).set_points_smoothly([pt4(x, min(3.7, x * x)) for x in xs4])
        l_v = Text("‖x‖₂ (Lồi, không lồi chặt)", font=SANS, font_size=17, color=CYAN).move_to(pt4(1.35, 1.0))
        l_q = Text("‖x‖₂² (2-Lồi mạnh!)", font=SANS, font_size=17, color=LAVENDER).move_to(pt4(-1.25, 3.25))
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(ax_x4), FadeIn(ax_y4), FadeIn(v_crv), FadeIn(q_crv), FadeIn(l_v), FadeIn(l_q), run_time=1.8)

        m_tr = ValueTracker(0.0)  # morph between |x| and x^2

        def make_morph4():
            a = m_tr.get_value()
            col = interpolate_color(ManimColor(CYAN), ManimColor(LAVENDER), a)
            pts = [pt4(x, min(3.7, (1.0 - a) * abs(x) + a * (x * x))) for x in xs4]
            crv = VMobject(color=col, stroke_width=5.2).set_points_smoothly(pts)
            # Highlight chord between x=0.5 and x=1.7
            xa, xb = 0.4, 1.7
            ya = (1.0 - a) * xa + a * (xa * xa)
            yb = (1.0 - a) * xb + a * (xb * xb)
            chd = Line(pt4(xa, ya), pt4(xb, yb), color=GOLD, stroke_width=2.8)
            xm = 0.5 * (xa + xb)
            ym_crv = (1.0 - a) * xm + a * (xm * xm)
            ym_chd = 0.5 * (ya + yb)
            gap = ym_chd - ym_crv
            read = Text(f"Chênh lệch dây cung trên [0.4, 1.7]: Δ = {gap:.3f}  ({'= 0 (thẳng!)' if gap < 0.02 else '> 0 (cong chặt!)'})", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(crv, chd, read)

        m4_obj = always_redraw(make_morph4)
        self.add(m4_obj)
        self.play(m_tr.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(4.0)
        self.play(m_tr.animate.set_value(0.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.remove(m4_obj)
        self.play(FadeOut(Group(cap4, card4, ax_x4, ax_y4, v_crv, q_crv, l_v, l_q)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Formula Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 3 Cách chứng minh ‖x‖₂ là hàm lồi", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("1. Định nghĩa + Cauchy–Schwarz:  ‖θx+(1−θ)y‖₂² ≤ (θ‖x‖₂+(1−θ)‖y‖₂)².", CYAN, 20),
            ("2. Hessian (x ≠ 0):  ∇²‖x‖₂ = (1/‖x‖₂)(I − xxᵀ/‖x‖₂²) ⪰ 0.", GOLD, 20),
            ("3. Bất đẳng thức tam giác + Thuần nhất:  đúng cho MỌI chuẩn ‖·‖_p!", MINT, 20),
            ("4. Phân biệt:  ‖x‖₂ lồi (không lồi chặt);  ‖x‖₂² là 2-lồi mạnh & trơn.", LAVENDER, 20),
            ("5. Nền tảng cho Group Lasso, Fermat–Weber và SOCP!", PINK, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
