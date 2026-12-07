"""Manim 3D-neon reel (>= 3 min): Chapter 04 Quiz — 4 Classic Traps & 30-Second Optimality Test.
Lesson: 04-10 Quiz Convex Optimization Basics (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-10 ───────────────────────────────────
# Sample question: min f(x) = x1^2 + x2 on C = {x1 >= 0, x2 >= 0, x1 + x2 >= 1}
# At x* = (0.5, 0.5): grad f = (2*0.5, 1) = (1, 1) != 0
# grad f(x*)^T (y - x*) = (y1 - 0.5) + (y2 - 0.5) = (y1 + y2) - 1 >= 0 for all y in C
x_star = np.array([0.5, 0.5])
grad_star = np.array([2.0 * x_star[0], 1.0])
f_star = x_star[0] ** 2 + x_star[1]
assert np.allclose(grad_star, [1.0, 1.0]) and abs(f_star - 0.75) < 1e-9
for y in ([1.0, 0.0], [0.0, 1.0], [1.5, 1.2], [0.5, 0.5]):
    assert float(np.dot(grad_star, np.array(y) - x_star)) >= -1e-9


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


class OptCh04Quiz(Scene):
    def construct(self):
        stars = make_starfield(90, seed=410)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-10 · TRẮC NGHIỆM CHẨN ĐOÁN", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bốn Cạm Bẫy Chương 04", size=45, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Phản Xạ 30 Giây · Biên · Tập Nghiệm Lồi", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): 30-Second Boundary Optimality Test (f = x1^2 + x2)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bẫy 2 · ∇f(x*) ≠ 0 nhưng vẫn là Cực Tiểu Toàn Cục!", color=MINT, size=23, y=4.08)
        card1 = badge_box([
            ("Câu mẫu bài học · min f(x) = x₁² + x₂  trên C: x₁,x₂ ≥ 0, x₁+x₂ ≥ 1:", GOLD, 20),
            ("• Tại x* = (0.5, 0.5):  ∇f(x*) = (2x₁, 1)ᵀ = (1, 1)ᵀ ≠ 0!", CORAL, 20),
            ("• Kiểm tra tích vô hướng: ∇f(x*)ᵀ(y − x*) = (y₁ + y₂) − 1 ≥ 0 ∀y ∈ C.", MINT, 20),
            ("• Kết luận: x* = (0.5, 0.5) là CỰC TIỂU TOÀN CỤC (f* = 0.75) ✓", CYAN, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt_q(x1, x2):
            return np.array([-1.95 + x1 * 1.85, -1.55 + x2 * 1.85, 0.0])

        ax1 = Arrow(pt_q(-0.2, 0), pt_q(2.4, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax2 = Arrow(pt_q(0, -0.2), pt_q(0, 2.4), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=18, color=WHITE).next_to(ax1.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=18, color=WHITE).next_to(ax2.get_end(), RIGHT, buff=0.08)

        # Feasible region C: x1>=0, x2>=0, x1+x2>=1 (clipped to box [0, 2.2]^2)
        poly_c = Polygon(
            pt_q(1.0, 0.0), pt_q(2.2, 0.0), pt_q(2.2, 2.2), pt_q(0.0, 2.2), pt_q(0.0, 1.0),
            fill_color=TEAL, fill_opacity=0.20, stroke_color=CYAN, stroke_width=3.0,
        )
        # Level curve f(x) = 0.75 -> x2 = 0.75 - x1^2
        xs_lv = np.linspace(-0.1, 1.05, 60)
        lv_curve = VMobject(color=GOLD, stroke_width=3.2).set_points_smoothly([pt_q(x, 0.75 - x * x) for x in xs_lv])
        d_star = Dot(pt_q(0.5, 0.5), radius=0.11, color=GOLD)
        grad_arr = Arrow(pt_q(0.5, 0.5), pt_q(1.15, 1.15), buff=0, color=GOLD, stroke_width=4.2)
        t_grad = Text("∇f=(1,1)", font=SANS, font_size=17, color=GOLD).next_to(grad_arr.get_end(), UP + RIGHT, buff=0.06)
        q1_base = VGroup(ax1, ax2, lx1, lx2, poly_c, lv_curve, d_star, grad_arr, t_grad)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(q1_base), FadeIn(card1), run_time=2.2,
        )

        # Sweep probe y in C along an arc inside C
        ang_tr = ValueTracker(0.0)

        def make_vi_probe():
            t = ang_tr.get_value()
            # Parameterize y inside C: y1+y2 >= 1
            y1 = 0.95 + 0.85 * math.cos(t)
            y2 = 0.95 + 0.85 * math.sin(t)
            # Keep y inside feasible region C
            if y1 < 0.05:
                y1 = 0.05
            if y2 < 0.05:
                y2 = 0.05
            if y1 + y2 < 1.02:
                diff = 1.02 - (y1 + y2)
                y1 += 0.5 * diff
                y2 += 0.5 * diff
            py = pt_q(y1, y2)
            vec_y = Arrow(pt_q(0.5, 0.5), py, buff=0, color=MINT, stroke_width=3.6)
            dy = Dot(py, radius=0.10, color=MINT)
            dot_prod = (y1 - 0.5) + (y2 - 0.5)
            read = Text(
                f"y=({y1:.2f},{y2:.2f}) · ∇f(x*)ᵀ(y−x*) = {dot_prod:+.2f} ≥ 0 ✓",
                font=SANS, font_size=19, color=MINT,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(vec_y, dy, read)

        vi_probe = always_redraw(make_vi_probe)
        self.add(vi_probe)
        self.play(ang_tr.animate.set_value(2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.play(ang_tr.animate.set_value(3.2 * math.pi), run_time=14.0, rate_func=smooth)
        self.wait(2.6)

        self.remove(vi_probe)
        self.play(FadeOut(Group(cap1, card1, q1_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Trap 1 — Non-Affine Equality x1^2+x2^2=1 vs Affine Line
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bẫy 1 · Đẳng thức x₁² + x₂² = 1 KHÔNG lồi (chỉ affine mới lồi!)", color=CORAL, size=22, y=4.08)
        card2 = badge_box([
            ("Cạm bẫy trắc nghiệm Câu 1 · Ràng buộc đẳng thức h(x) = 0:", GOLD, 21),
            ("• x₁² + x₂² − 1 là hàm lồi, NHƯNG đẳng thức x₁² + x₂² = 1 phi lồi!", CORAL, 20),
            ("• Đoạn nối hai điểm trên đường tròn chui vào vùng RỖNG bên trong ✗", PINK, 20),
            ("• Chỉ đẳng thức AFFINE aᵀx = b (đường thẳng) mới giữ tính lồi ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)

        # Left half: Circle x1^2+x2^2=1 (non-convex); Right half: Affine line (convex)
        c_left = np.array([-1.35, 0.45, 0.0])
        c_right = np.array([1.35, 0.45, 0.0])
        circ = Circle(radius=1.12, color=CORAL, stroke_width=4.4).move_to(c_left)
        t_cl = Text("x₁²+x₂²=1 (✗)", font=SANS, font_size=18, color=CORAL).move_to([-1.35, 2.05, 0])
        aff_l = Line(c_right + np.array([-1.05, -0.95, 0]), c_right + np.array([1.05, 0.95, 0]), color=MINT, stroke_width=4.4)
        t_cr = Text("aᵀx = b (✓)", font=SANS, font_size=18, color=MINT).move_to([1.35, 2.05, 0])
        div_l = DashedLine([0, -1.5, 0], [0, 2.4, 0], color=WHITE, stroke_opacity=0.25, stroke_width=1.8)
        trap1_base = VGroup(circ, t_cl, aff_l, t_cr, div_l)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(trap1_base), run_time=1.6)

        th_tr = ValueTracker(0.15)

        def make_trap1_chords():
            th = th_tr.get_value()
            # Left: chord between angle 0.4 and angle 2.5 on circle
            a1, a2 = 0.35, 2.55
            p1 = c_left + 1.12 * np.array([math.cos(a1), math.sin(a1), 0.0])
            p2 = c_left + 1.12 * np.array([math.cos(a2), math.sin(a2), 0.0])
            pm = (1.0 - th) * p1 + th * p2
            ch_l = Line(p1, p2, color=GOLD, stroke_width=3.2)
            dm_l = Dot(pm, radius=0.10, color=PINK)
            # Right: chord on affine line
            q1 = c_right + np.array([-0.85, -0.77, 0.0])
            q2 = c_right + np.array([0.85, 0.77, 0.0])
            qm = (1.0 - th) * q1 + th * q2
            dm_r = Dot(qm, radius=0.10, color=GOLD)
            r_sq = ((pm[0] - c_left[0]) / 1.12) ** 2 + ((pm[1] - c_left[1]) / 1.12) ** 2
            read = Text(
                f"Trái: x₁²+x₂² = {r_sq:.2f} ≠ 1 (✗)   |   Phải: luôn nằm trên aᵀx=b (✓)",
                font=SANS, font_size=18, color=GOLD,
            ).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(ch_l, Dot(p1, radius=0.08, color=GOLD), Dot(p2, radius=0.08, color=GOLD), dm_l, dm_r, read)

        t1_probe = always_redraw(make_trap1_chords)
        self.add(t1_probe)
        self.play(th_tr.animate.set_value(0.85), run_time=12.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.50), run_time=10.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.15), run_time=7.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.50), run_time=6.5, rate_func=smooth)
        self.wait(1.7)

        self.remove(t1_probe)
        self.play(FadeOut(Group(cap2, card2, trap1_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Trap 3 — Solution Set X_opt: Never Exactly 2 Isolated Minima!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bẫy 3 · Tập nghiệm X_opt lồi: 0, 1 hoặc ∞ nghiệm — KHÔNG BAO GIỜ đúng 2!", color=CYAN, size=21, y=4.08)
        card3 = badge_box([
            ("Tính chất tập nghiệm (Câu 5 & 6):", GOLD, 21),
            ("• f lồi (đáy phẳng): vô số nghiệm tạo thành ĐOẠN THẲNG lồi.", CYAN, 20),
            ("• f lồi chặt (Hessian ≻ 0): nhiều nhất 1 NGHIỆM DUY NHẤT ✓", MINT, 20),
            ("• Hai hố cực tiểu tách rời? Chắc chắn là hàm PHI LỒI ✗", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Morph parameter m_tr: 0 = flat-bottom convex (inf minima) -> 1 = strictly convex (1 min) -> 2 = double-well (non-convex)
        m_tr = ValueTracker(0.0)
        xs_m = np.linspace(-2.2, 2.2, 120)

        def make_sol_morph():
            m = m_tr.get_value()
            pts = []
            for x in xs_m:
                # Flat convex: max(0, |x| - 0.8)^2
                y_flat = max(0.0, abs(x) - 0.85) ** 2 * 1.15
                # Strictly convex: 0.48 * x^2
                y_strict = 0.48 * x * x
                # Double-well non-convex: 0.22*(x^2 - 1.35)^2
                y_dbl = 0.28 * (x * x - 1.35) ** 2
                if m <= 1.0:
                    y = (1.0 - m) * y_flat + m * y_strict
                else:
                    u = m - 1.0
                    y = (1.0 - u) * y_strict + u * y_dbl
                pts.append(np.array([x * 1.08, -0.85 + y * 1.05, 0.0]))
            col = CYAN if m < 0.5 else (MINT if m < 1.35 else CORAL)
            curve = VMobject(color=col, stroke_width=4.6).set_points_smoothly(pts)
            glow = VMobject(color=col, stroke_width=11.0, stroke_opacity=0.16).set_points_smoothly(pts)
            if m < 0.5:
                txt = "Lồi thường · Đáy phẳng → Vô số nghiệm (tập lồi ✓)"
            elif m < 1.35:
                txt = "Lồi chặt · ∇²f ≻ 0 → Đúng 1 nghiệm duy nhất ✓"
            else:
                txt = "2 cực tiểu rời rạc → BẮT BUỘC là hàm PHI LỒI ✗"
            read = Text(txt, font=SANS, font_size=19, color=col).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(glow, curve, read)

        morph_obj = always_redraw(make_sol_morph)
        self.add(morph_obj)
        self.wait(3.0)
        self.play(m_tr.animate.set_value(1.0), run_time=10.5, rate_func=smooth)
        self.wait(3.5)
        self.play(m_tr.animate.set_value(2.0), run_time=10.5, rate_func=smooth)
        self.wait(3.5)
        self.play(m_tr.animate.set_value(1.0), run_time=6.5, rate_func=smooth)

        self.remove(morph_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon Paraboloid f(x1,x2) = x1^2 + x2 Over C
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Hình học 3D: Paraboloid f(x) = x₁² + x₂ bị chặn bởi C", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Nhìn toàn cảnh 3D câu hỏi mẫu Chương 04:", GOLD, 21),
            ("• Mặt cong lồi f(x₁, x₂) = x₁² + x₂ dốc xuống phía x₁ + x₂ < 1.", CYAN, 20),
            ("• Bức tường biên x₁ + x₂ = 1 giữ viên bi dừng lại ở (0.5, 0.5, 0.75).", MINT, 20),
            ("• Tại đó dốc ≠ 0, nhưng mọi hướng vào C đều đi LÊN!", GOLD, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        us_3d = np.linspace(0.0, 1.8, 22)
        curves_x = []
        for x2_v in (0.2, 0.6, 1.0, 1.4, 1.8):
            x1_min = max(0.0, 1.0 - x2_v)
            u_arr = np.linspace(x1_min, 1.8, 20)
            curves_x.append(np.column_stack([u_arr - 0.9, np.full_like(u_arr, x2_v - 0.9), 0.42 * (u_arr**2 + x2_v) - 1.0]))
        # Boundary wall line x1 + x2 = 1
        t_b = np.linspace(0.0, 1.0, 24)
        bnd_3d = np.column_stack([t_b - 0.9, (1.0 - t_b) - 0.9, 0.42 * (t_b**2 + (1.0 - t_b)) - 1.0])
        opt_3d = np.array([0.5 - 0.9, 0.5 - 0.9, 0.42 * 0.75 - 1.0])

        az_tr = ValueTracker(0.4)

        def make_3d_quiz():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for arr in curves_x:
                rot = arr @ R.T
                pts = [np.array([p[0] * 1.35, 0.35 + p[1] * 1.35, 0.0]) for p in rot]
                g.add(VMobject(color=CYAN, stroke_width=3.2, stroke_opacity=0.85).set_points_smoothly(pts))
            rot_b = bnd_3d @ R.T
            pts_b = [np.array([p[0] * 1.35, 0.35 + p[1] * 1.35, 0.0]) for p in rot_b]
            g.add(VMobject(color=CORAL, stroke_width=4.6).set_points_smoothly(pts_b))
            op = opt_3d @ R.T
            op2 = np.array([op[0] * 1.35, 0.35 + op[1] * 1.35, 0.0])
            g.add(Dot(op2, radius=0.13, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.6).move_to(op2))
            return g

        q3d_obj = always_redraw(make_3d_quiz)
        self.add(q3d_obj)
        self.play(az_tr.animate.set_value(0.4 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.2)
        self.remove(q3d_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Checklist 4 bước · Chinh phục Trắc nghiệm Chương 04", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("• 1. Kiểm tra lồi:  f, gᵢ lồi;  hⱼ(x) = 0 BẮT BUỘC phải AFFINE.", CYAN, 20),
            ("• 2. Trên biên C:   Dùng ∇f(x*)ᵀ(y − x*) ≥ 0 (không chỉ ∇f = 0!).", GOLD, 20),
            ("• 3. Tập nghiệm:    X_opt luôn lồi;  f lồi chặt ⇒ nghiệm duy nhất.", MINT, 20),
            ("• 4. Biến đổi vs Nới lỏng:  Biến phụ affine (đúng) | C̃ ⊇ C (cận dưới).", LAVENDER, 19),
            ("• Bài học 04-10 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
