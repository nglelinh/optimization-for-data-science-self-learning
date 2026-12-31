"""Manim 3D-neon reel (>= 3 min): Second-Order Cone Programming (SOCP).
Lesson: 05-04 Quy Hoach Non Bac Hai (SOCP) (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-04 ───────────────────────────────────
# 1) Quadratic constraint x^2 <= t  <=>  ||(2x, t-1)||_2 <= t+1
assert abs(math.hypot(2 * 2, 4 - 1) - (4 + 1)) < 1e-12   # x=2, t=4: 5 == 5
assert math.hypot(2 * 3, 4 - 1) > (4 + 1)                 # x=3, t=4: sqrt(45) > 5
# 2) Robust LP: sup_{||u||_2 <= 1} (a_bar + P u)^T x = a_bar^T x + ||P^T x||_2
a_bar = np.array([1.0, 1.0])
P_mat = np.array([[0.45, 0.0], [0.0, 0.30]])
x_test = np.array([1.2, 0.6])
worst_val = float(a_bar @ x_test + np.linalg.norm(P_mat.T @ x_test))
assert abs(worst_val - (1.8 + math.hypot(0.54, 0.18))) < 1e-12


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


class OptSOCP(Scene):
    def construct(self):
        stars = make_starfield(90, seed=504)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · QUY HOẠCH NÓN BẬC HAI (SOCP)", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Nón Bậc Hai", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nón Kem 3D · Biến Đổi Đại Số · Tối Ưu Bền Vững", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): 3D Rotating Lorentz / Ice-Cream Cone Q3
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Hình học Nón bậc hai Q₃:  ‖u‖₂ ≤ t", color=CYAN, size=24, y=4.08)
        card1 = badge_box([
            ("Nón Lorentz (Nón kem) trong ℝ³:  Q₃ = {(x₁, x₂, t) : √(x₁² + x₂²) ≤ t}", GOLD, 20),
            ("• Đỉnh nhọn tại gốc (0, 0, 0), miệng nón mở dần theo chiều cao t ≥ 0.", WHITE, 20),
            ("• Là nón lồi, đóng, nhọn và TỰ ĐỐI NGẪU (Q* = Q).", MINT, 20),
            ("• Điểm xanh nằm trong nón; vượt biên đỏ là vi phạm ràng buộc!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        az_tr = ValueTracker(0.4)
        r_tr = ValueTracker(0.55)
        th_vals = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        t_levels = [0.55, 1.10, 1.65, 2.20]
        ring_cols = (TEAL, CYAN, LAVENDER, PINK)

        def make_cone_3d():
            az = az_tr.get_value()
            r_probe = r_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            apex3 = np.array([0.0, 0.0, -1.25])
            ap = apex3 @ R.T
            ap2 = np.array([ap[0] * 0.92, 0.35 + ap[1] * 0.92, 0.0])

            for h_val, col in zip(t_levels, ring_cols):
                pts3 = np.column_stack([
                    h_val * 0.85 * np.cos(th_vals),
                    h_val * 0.85 * np.sin(th_vals),
                    np.full_like(th_vals, -1.25 + h_val * 1.15),
                ])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.85).set_points_smoothly(pts2))

            # 6 generator rays from apex to top ring
            top_h = t_levels[-1]
            for k in range(6):
                ang = k * math.pi / 3.0
                tip3 = np.array([top_h * 0.85 * math.cos(ang), top_h * 0.85 * math.sin(ang), -1.25 + top_h * 1.15])
                tp = tip3 @ R.T
                tp2 = np.array([tp[0] * 0.92, 0.35 + tp[1] * 0.92, 0.0])
                g.add(Line(ap2, tp2, color=TEAL, stroke_width=2.0, stroke_opacity=0.55))

            # Probe point at height t = 1.65 (radius limit = 1.65)
            h_p = 1.65
            ang_p = 0.75
            u_norm = r_probe
            p3 = np.array([u_norm * 0.85 * math.cos(ang_p), u_norm * 0.85 * math.sin(ang_p), -1.25 + h_p * 1.15])
            c3 = np.array([0.0, 0.0, -1.25 + h_p * 1.15])
            pr = p3 @ R.T
            cr = c3 @ R.T
            p2 = np.array([pr[0] * 0.92, 0.35 + pr[1] * 0.92, 0.0])
            c2 = np.array([cr[0] * 0.92, 0.35 + cr[1] * 0.92, 0.0])

            inside = u_norm <= h_p + 1e-4
            pcol = MINT if inside else CORAL
            g.add(Line(c2, p2, color=pcol, stroke_width=3.4))
            g.add(Dot(p2, radius=0.11, color=pcol))
            g.add(Circle(radius=0.22, color=pcol, stroke_width=2.4).move_to(p2))
            status = "THUỘC NÓN Q₃ ✓" if inside else "NGOÀI NÓN Q₃ ✗"
            g.add(fit_readout(f"t = {h_p:.2f}  ·  ‖u‖₂ = {u_norm:.2f}   [{status}]", pcol))
            return g

        cone_obj = always_redraw(make_cone_3d)
        self.add(cone_obj)
        self.play(
            az_tr.animate.set_value(0.4 + 2.5 * math.pi),
            r_tr.animate.set_value(1.65),
            run_time=15.0, rate_func=linear,
        )
        self.play(
            az_tr.animate.set_value(0.4 + 4.0 * math.pi),
            r_tr.animate.set_value(2.15),
            run_time=10.5, rate_func=smooth,
        )
        self.play(
            az_tr.animate.set_value(0.4 + 5.5 * math.pi),
            r_tr.animate.set_value(1.10),
            run_time=9.5, rate_func=smooth,
        )
        self.wait(1.8)
        self.remove(cone_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Worked Example x^2 <= t  <=>  ||(2x, t-1)||_2 <= t+1
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Biến đổi x² ≤ t  ⇔  ‖(2x, t − 1)‖₂ ≤ t + 1", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Ví dụ bài học · Hằng đẳng thức 4t = (t + 1)² − (t − 1)²:", GOLD, 20),
            ("• x² ≤ t  ⇔  (2x)² + (t − 1)² ≤ (t + 1)²  ⇔  ‖(2x, t − 1)‖₂ ≤ t + 1.", CYAN, 20),
            ("• Với t = 4, x = 2:  √(4² + 3²) = 5 ≤ 4 + 1 = 5  (khớp chính xác ✓).", MINT, 20),
            ("• Với t = 4, x = 3:  √(6² + 3²) = √45 ≈ 6.71 > 5  (vi phạm ✗).", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # 2D coordinate mapping: x in [-3.5, 3.5], t in [0, 6.5]
        def pt_xt(x, t_val):
            return np.array([x * 0.72, -1.35 + t_val * 0.56, 0.0])

        ax_x = Arrow(pt_xt(-3.4, 0), pt_xt(3.4, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax_t = Arrow(pt_xt(0, -0.3), pt_xt(0, 6.2), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lbl_x = Text("x", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        lbl_t = Text("t", font=SANS, font_size=19, color=WHITE).next_to(ax_t.get_end(), RIGHT, buff=0.06)

        xs_par = np.linspace(-2.45, 2.45, 60)
        par_pts = [pt_xt(xv, xv * xv) for xv in xs_par]
        par_curve = VMobject(color=TEAL, stroke_width=3.6).set_points_smoothly(par_pts)
        # Shaded epigraph t >= x^2
        epi_pts = [pt_xt(-2.45, 6.0)] + par_pts + [pt_xt(2.45, 6.0)]
        epi_poly = Polygon(*epi_pts, fill_color=TEAL, fill_opacity=0.18, stroke_width=0)
        t4_line = DashedLine(pt_xt(-3.3, 4.0), pt_xt(3.3, 4.0), color=GOLD, stroke_width=2.4)
        t4_lbl = Text("t = 4", font=SANS, font_size=18, color=GOLD).next_to(pt_xt(-3.2, 4.0), UP, buff=0.06)
        base_xt = VGroup(epi_poly, ax_x, ax_t, lbl_x, lbl_t, par_curve, t4_line, t4_lbl)
        self.play(FadeIn(base_xt), run_time=1.4)

        x_tr = ValueTracker(-2.5)

        def make_socp_check():
            xv = x_tr.get_value()
            tv = 4.0
            lhs = math.hypot(2.0 * xv, tv - 1.0)
            rhs = tv + 1.0
            ok = lhs <= rhs + 1e-3
            on_bd = abs(abs(xv) - 2.0) < 0.08
            col = GOLD if on_bd else (MINT if ok else CORAL)
            p = pt_xt(xv, tv)
            dp = Dot(p, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p)
            # Gauge bar at bottom of stage comparing LHS vs RHS=5
            bar_x0, bar_y = -2.2, -1.78
            bar_w = 4.4
            rhs_w = bar_w * (rhs / 7.5)
            lhs_w = min(bar_w, bar_w * (lhs / 7.5))
            bg_b = Line([bar_x0, bar_y, 0], [bar_x0 + bar_w, bar_y, 0], color=WHITE, stroke_opacity=0.20, stroke_width=10.0)
            fg_b = Line([bar_x0, bar_y, 0], [bar_x0 + lhs_w, bar_y, 0], color=col, stroke_width=10.0)
            lim_tick = Line([bar_x0 + rhs_w, bar_y - 0.14, 0], [bar_x0 + rhs_w, bar_y + 0.14, 0], color=GOLD, stroke_width=3.2)
            tag_sym = "≤ 5 ✓" if ok else "> 5 ✗"
            read = fit_readout(f"x = {xv:+.2f}, t = 4  ·  ‖(2x, 3)‖₂ = {lhs:.2f} {tag_sym}", col)
            return VGroup(dp, ring, bg_b, fg_b, lim_tick, read)

        check_obj = always_redraw(make_socp_check)
        self.add(check_obj)
        self.play(x_tr.animate.set_value(2.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(x_tr.animate.set_value(3.0), run_time=7.5, rate_func=smooth)
        self.wait(4.5)
        self.play(x_tr.animate.set_value(2.0), run_time=7.0, rate_func=smooth)
        self.wait(3.5)
        self.remove(check_obj)
        self.play(FadeOut(Group(cap2, card2, base_xt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Robust LP with Ellipsoid Uncertainty
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Tối ưu bền vững:  aᵀx ≤ b ∀a ∈ E  ⇔  āᵀx + ‖Pᵀx‖₂ ≤ b", color=MINT, size=21, y=4.08)
        card3 = badge_box([
            ("Nhiễu ellipsoid trên hệ số ràng buộc:  a = ā + Pu,  ‖u‖₂ ≤ 1:", GOLD, 20),
            ("• Trường hợp xấu nhất:  sup (ā + Pu)ᵀx = āᵀx + ‖Pᵀx‖₂ ≤ b.", CYAN, 20),
            ("• Mọi véc-tơ nhiễu u quay trên đĩa đơn vị đều bị chặn bởi đúng 1 nón SOCP!", MINT, 20),
            ("• Vùng an toàn bền vững thu hẹp lại bên trong đa giác gốc.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt_r(vx, vy):
            return np.array([-0.55 + vx * 1.45, -0.35 + vy * 1.45, 0.0])

        ax1 = Arrow(pt_r(-1.2, 0), pt_r(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax2 = Arrow(pt_r(0, -1.2), pt_r(0, 2.0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        # Ellipsoid E around a_bar = (1.0, 1.0) with P = diag(0.45, 0.30)
        e_pts = [pt_r(1.0 + 0.45 * math.cos(th), 1.0 + 0.30 * math.sin(th)) for th in np.linspace(0, 2 * math.pi, 48)]
        e_poly = Polygon(*e_pts, fill_color=LAVENDER, fill_opacity=0.22, stroke_color=LAVENDER, stroke_width=3.0)
        d_abar = Dot(pt_r(1.0, 1.0), radius=0.09, color=GOLD)
        l_abar = Text("ā", font=SANS, font_size=19, color=GOLD).next_to(d_abar, DOWN + LEFT, buff=0.06)
        # Fixed decision vector x = (1.2, 0.6)
        arr_x = Arrow(pt_r(0, 0), pt_r(1.2, 0.6), buff=0, color=CYAN, stroke_width=3.8)
        l_x = Text("x", font=SANS, font_size=19, color=CYAN).next_to(arr_x.get_end(), RIGHT, buff=0.08)
        base_rob = VGroup(ax1, ax2, e_poly, d_abar, l_abar, arr_x, l_x)
        self.play(FadeIn(base_rob), run_time=1.4)

        ang_tr = ValueTracker(0.0)

        def make_robust_sweep():
            ang = ang_tr.get_value()
            u1, u2 = math.cos(ang), math.sin(ang)
            ax_v = 1.0 + 0.45 * u1
            ay_v = 1.0 + 0.30 * u2
            dot_val = ax_v * 1.2 + ay_v * 0.6
            is_worst = abs(dot_val - worst_val) < 0.04
            col = GOLD if is_worst else TEAL
            pa = pt_r(ax_v, ay_v)
            arr_a = Arrow(pt_r(0, 0), pa, buff=0, color=col, stroke_width=3.6)
            vec_u = Arrow(pt_r(1.0, 1.0), pa, buff=0, color=PINK, stroke_width=2.8)
            da = Dot(pa, radius=0.095, color=col)
            read = fit_readout(f"aᵀx = {dot_val:.2f}   (Tối đa xấu nhất: āᵀx + ‖Pᵀx‖₂ = {worst_val:.2f})", col)
            return VGroup(arr_a, vec_u, da, read)

        rob_obj = always_redraw(make_robust_sweep)
        self.add(rob_obj)
        self.play(ang_tr.animate.set_value(2.0 * math.pi), run_time=22.0, rate_func=linear)
        # Point directly to worst-case direction u* = P^T x / ||P^T x||
        ang_worst = math.atan2(0.18, 0.54)
        self.play(ang_tr.animate.set_value(2.0 * math.pi + ang_worst), run_time=9.0, rate_func=smooth)
        self.wait(5.0)
        self.remove(rob_obj)
        self.play(FadeOut(Group(cap3, card3, base_rob)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): QCQP -> SOCP Geometric Morph (Ellipse to Unit Disk)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Bao hàm QCQP ⊆ SOCP:  Hoàn thiện bình phương", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Mọi bài toán QCQP lồi (Pᵢ ≻ 0) đều biến đổi được thành SOCP:", GOLD, 20),
            ("• Phân tích trị riêng Pᵢ = Qᵢ Λᵢ² Qᵢᵀ  ⇒  xoay và co giãn trục.", CYAN, 20),
            ("• Ràng buộc bậc hai biến thành chuẩn:  ‖ΛᵢQᵢᵀx + Λᵢ⁻¹Qᵢᵀqᵢ‖₂ ≤ rᵢ.", MINT, 20),
            ("• Đưa mục tiêu bậc hai vào biến phụ t  ⇒  100% dạng chuẩn SOCP!", PINK, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        morph_tr = ValueTracker(0.0)
        th_e = np.linspace(0, 2 * math.pi, 64)

        def make_morph():
            s = morph_tr.get_value()
            # Morph from tilted ellipse (semi-axes 2.2, 0.9, angle 35 deg) to circle (radius 1.45)
            rx = 2.2 * (1 - s) + 1.45 * s
            ry = 0.9 * (1 - s) + 1.45 * s
            phi = 0.61 * (1 - s)
            cx = -0.35 * (1 - s)
            cy = 0.25 * (1 - s)
            cphi, sphi = math.cos(phi), math.sin(phi)
            pts = []
            for th in th_e:
                lx, ly = rx * math.cos(th), ry * math.sin(th)
                gx = cx + lx * cphi - ly * sphi
                gy = 0.35 + cy + lx * sphi + ly * cphi
                pts.append(np.array([gx, gy, 0.0]))
            col = interpolate_color(ManimColor(CORAL), ManimColor(MINT), s)
            curve = Polygon(*pts, fill_color=col, fill_opacity=0.20, stroke_color=col, stroke_width=3.6)
            u_ax = Arrow([cx, 0.35 + cy, 0], [cx + rx * cphi, 0.35 + cy + rx * sphi, 0], buff=0, color=GOLD, stroke_width=3.0)
            v_ax = Arrow([cx, 0.35 + cy, 0], [cx - ry * sphi, 0.35 + cy + ry * cphi, 0], buff=0, color=CYAN, stroke_width=3.0)
            pct = int(round(s * 100))
            lbl = "ELIP QCQP  →  ĐĨA CHUẨN SOCP ✓" if s > 0.95 else f"Biến đổi Λ Qᵀx + Λ⁻¹ Qᵀq   ({pct}%)"
            read = fit_readout(lbl, col)
            return VGroup(curve, u_ax, v_ax, read)

        morph_obj = always_redraw(make_morph)
        self.add(morph_obj)
        self.play(morph_tr.animate.set_value(1.0), run_time=18.0, rate_func=smooth)
        self.wait(4.5)
        self.play(morph_tr.animate.set_value(0.0), run_time=7.5, rate_func=smooth)
        self.play(morph_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(1.5)
        self.remove(morph_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Formula & Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Dạng chuẩn Quy hoạch Nón Bậc Hai", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("Dạng chuẩn SOCP:", GOLD, 22),
            ("  min fᵀx   s.t.   ‖Aᵢx + bᵢ‖₂ ≤ cᵢᵀx + dᵢ  (i = 1..m),   Fx = g", CYAN, 20),
            ("• Chuỗi bao hàm nghiêm ngặt:  LP  ⊂  QP  ⊂  QCQP  ⊂  SOCP.", MINT, 20),
            ("• Chuyển đổi vàng:  u² ≤ v·w  ⇔  ‖(2u, v − w)‖₂ ≤ v + w.", LAVENDER, 20),
            ("• Giải siêu nhanh nhờ tính tự đối ngẫu (Clarabel, ECOS, MOSEK).", WHITE, 20),
        ], y=0.2, w=8.2, h=4.8, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
