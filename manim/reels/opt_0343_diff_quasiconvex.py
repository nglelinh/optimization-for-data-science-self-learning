"""Manim 3D-neon reel (>= 3 min): Differentiable Quasiconvex Functions.
Lesson: 03-04-03 Ham gia loi kha vi (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-04-03 ────────────────────────────────
# 1) f(x) = x^3, f'(x) = 3x^2 >= 0
f_cub = lambda x: x ** 3
df_cub = lambda x: 3.0 * x ** 2
assert f_cub(-1.0) <= f_cub(1.0) and df_cub(1.0) * (-1.0 - 1.0) == -6.0 <= 0.0
assert df_cub(0.0) == 0.0 and f_cub(-0.5) < f_cub(0.0)  # inflection, not min

# 2) g(x) = -x^2, g'(x) = -2x (NOT quasiconvex)
g_neg = lambda x: -(x ** 2)
dg_neg = lambda x: -2.0 * x
assert g_neg(-2.0) == -4.0 <= g_neg(1.0) == -1.0
assert dg_neg(1.0) * (-2.0 - 1.0) == 6.0 > 0.0

# 3) 2D quasiconvex function with negative radial curvature: h(x1,x2) = 1 - exp(-(x1^2 + 2x2^2)/2)
# At x = (1.5, 0): grad = (1.5*e^{-1.125}, 0), H = e^{-1.125} * diag(1 - 2.25, 2) = e^{-1.125} * diag(-1.25, 2)
_e = math.exp(-1.125)
H_RAD = -1.25 * _e   # < 0 along gradient!
H_TAN = 2.0 * _e     # > 0 orthogonal to gradient!
assert H_RAD < 0.0 and H_TAN > 0.0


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


class OptDiffQuasiconvex(Scene):
    def construct(self):
        stars = make_starfield(90, seed=343)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · HÀM GIẢ LỒI KHẢ VI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hình Học Vi Phân Giả Lồi", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Siêu Phẳng Hỗ Trợ & Hessian", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): 1st-Order Geometry — Supporting Hyperplane of Sublevel
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bậc 1: ∇f(x) làm pháp tuyến siêu phẳng hỗ trợ tập mức dưới", color=CYAN, size=22, y=4.05)
        card1 = badge_box([
            ("Trực giác hình học của Điều kiện Bậc Nhất:", GOLD, 22),
            ("• Quanh tập mức dưới S = {y : f(y) ≤ f(x)} luôn lồi.", CYAN, 20),
            ("• Gradient ∇f(x) hướng ra ngoài, vuông góc đường mức f(x)=c.", WHITE, 20),
            ("• Mọi y ∈ S đều nằm về phía âm: ∇f(x)ᵀ(y − x) ≤ 0 ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=CYAN)

        ell_outer = Ellipse(width=4.6, height=3.1, color=TEAL, stroke_width=2.0, stroke_opacity=0.45).move_to(O)
        ell_mid = Ellipse(width=3.3, height=2.2, color=CYAN, stroke_width=3.2, fill_color=CYAN, fill_opacity=0.14).move_to(O)
        ell_in = Ellipse(width=1.8, height=1.2, color=MINT, stroke_width=2.0, stroke_opacity=0.55).move_to(O)
        lbl_s = Text("S = {y : f(y) ≤ f(x)}", font=SANS, font_size=19, color=CYAN).move_to(O + DOWN * 0.1)

        self.play(FadeIn(cap1), FadeIn(card1), FadeIn(ell_outer), FadeIn(ell_mid), FadeIn(ell_in), FadeIn(lbl_s), run_time=1.8)

        ang = ValueTracker(0.4)
        a_rx, b_ry = 1.65, 1.10

        def make_level_probe():
            th = ang.get_value()
            px = a_rx * math.cos(th)
            py = b_ry * math.sin(th)
            p = O + np.array([px, py, 0.0])
            # Normal to (x/a)^2 + (y/b)^2 = 1 is (x/a^2, y/b^2)
            nx, ny = px / (a_rx ** 2), py / (b_ry ** 2)
            n_norm = math.hypot(nx, ny)
            nx, ny = nx / n_norm, ny / n_norm
            n_vec = np.array([nx, ny, 0.0])
            t_vec = np.array([-ny, nx, 0.0])

            # Tangent line (supporting hyperplane)
            t_line = Line(p - t_vec * 2.1, p + t_vec * 2.1, color=GOLD, stroke_width=3.2)
            grad_arr = Arrow(p, p + n_vec * 1.05, buff=0, color=PINK, stroke_width=4.5, max_tip_length_to_length_ratio=0.25)
            # Sample point y inside sublevel set
            y_pt = O + np.array([-0.55, -0.25, 0.0])
            y_dot = Dot(y_pt, radius=0.085, color=MINT)
            chord = Arrow(p, y_pt, buff=0.06, color=MINT, stroke_width=2.6, max_tip_length_to_length_ratio=0.16)
            dot_x = Dot(p, radius=0.10, color=GOLD)
            dot_val = float(np.dot(n_vec[:2], (y_pt - p)[:2]))
            read = Text(f"∇f(x)ᵀ(y − x) = {dot_val:+.2f} ≤ 0  (y nằm phía trong ✓)", font=SANS, font_size=20, color=MINT).move_to([0, -2.95, 0])
            return VGroup(t_line, grad_arr, chord, y_dot, dot_x, read)

        probe1 = always_redraw(make_level_probe)
        self.add(probe1)
        self.play(ang.animate.set_value(0.4 + 2.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(4.5)
        self.remove(probe1)
        self.play(FadeOut(Group(cap1, card1, ell_outer, ell_mid, ell_in, lbl_s)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Worked Example f(x) = x^3 (Quasiconvex + Saddle Trap)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Ví dụ 1: f(x) = x³ — Giả lồi, nhưng f'(0) = 0 không phải cực tiểu!", color=MINT, size=22, y=4.05)
        card2 = badge_box([
            ("Kiểm tra bài học trên f(x) = x³  (f'(x) = 3x² ≥ 0):", GOLD, 22),
            ("• Chọn x = 1, y = −1:  f(−1) = −1 ≤ f(1) = 1.", WHITE, 20),
            ("• Vế phải: f'(1)(y − x) = 3(1)²(−1 − 1) = −6 ≤ 0  ✓!", MINT, 20),
            ("• Bẫy tinh tế: f'(0) = 0 nhưng x = 0 là điểm uốn (không tối ưu)!", PINK, 20),
        ], y=-4.95, h=2.70, accent=MINT)

        def pt_c(x, y):
            return O + np.array([x * 1.45, y * 0.68, 0.0])

        ax_x = Arrow(pt_c(-1.75, 0), pt_c(1.75, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt_c(0, -3.5), pt_c(0, 3.5), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        xs = np.linspace(-1.48, 1.48, 120)
        cub_pts = [pt_c(x, x ** 3) for x in xs]
        cub_curve = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly(cub_pts)
        # Tangent at x = 1: y = 1 + 3(x - 1)
        tan1 = Line(pt_c(0.15, 1 + 3 * (0.15 - 1)), pt_c(1.45, 1 + 3 * (1.45 - 1)), color=GOLD, stroke_width=2.8, stroke_opacity=0.8)
        dx1 = Dot(pt_c(1.0, 1.0), radius=0.095, color=GOLD)
        lx1 = Text("x=1, f'(1)=3", font=SANS, font_size=17, color=GOLD).next_to(dx1, RIGHT, buff=0.10)
        d_inf = Dot(pt_c(0.0, 0.0), radius=0.09, color=PINK)
        l_inf = Text("f'(0)=0 (điểm uốn)", font=SANS, font_size=17, color=PINK).next_to(d_inf, UL, buff=0.12)
        g2_base = VGroup(ax_x, ax_y, cub_curve, tan1, dx1, lx1, d_inf, l_inf)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(g2_base), run_time=1.8)

        y_tr = ValueTracker(1.25)

        def make_cub_probe():
            yv = y_tr.get_value()
            fy = yv ** 3
            lhs_ok = fy <= 1.0 + 1e-6
            rhs = 3.0 * (yv - 1.0)
            col = MINT if lhs_ok else SKY
            dy = Dot(pt_c(yv, fy), radius=0.10, color=col)
            ring = Circle(radius=0.19, color=col, stroke_width=2.5).move_to(pt_c(yv, fy))
            # Horizontal segment on x-axis from x=1 to y
            seg = Line(pt_c(1.0, 0.0), pt_c(yv if abs(yv - 1.0) > 0.02 else 1.02, 0.0), color=col, stroke_width=5.5, stroke_opacity=1.0 if abs(yv - 1.0) > 0.02 else 0.0)
            read = Text(f"y={yv:+.2f}: f(y)={fy:+.2f} | f'(1)(y−1)={rhs:+.2f} {'≤ 0 ✓' if lhs_ok else '(f(y)>1)'}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(seg, dy, ring, read)

        cub_obj = always_redraw(make_cub_probe)
        self.add(cub_obj)
        self.play(y_tr.animate.set_value(-1.0), run_time=12.0, rate_func=smooth)
        hit2 = Text("y=−1: f'(1)(−2) = −6 ≤ 0 ✓", font=SANS, font_size=18, color=MINT).next_to(pt_c(-1.0, -1.0), RIGHT, buff=0.14)
        self.play(FadeIn(hit2), run_time=0.8)
        self.wait(5.0)
        self.play(y_tr.animate.set_value(-1.35), run_time=5.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(0.0), run_time=7.0, rate_func=smooth)
        self.wait(4.5)
        self.remove(cub_obj)
        self.play(FadeOut(Group(cap2, card2, g2_base, hit2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Counterexample g(x) = -x^2 (Breaks 1st-Order Test!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phản ví dụ: g(x) = −x² vi phạm điều kiện bậc nhất!", color=CORAL, size=23, y=4.05)
        card3 = badge_box([
            ("Bác bỏ g(x) = −x²  (g'(x) = −2x, tập mức dưới tách đôi!):", GOLD, 21),
            ("• Chọn x = 1, y = −2:  g(−2) = −4 ≤ g(1) = −1 (vế trái ĐÚNG).", WHITE, 20),
            ("• Nhưng g'(1)(y − x) = (−2)(−2 − 1) = +6 > 0  (MÂU THUẪN ✗)!", CORAL, 20),
            ("• Tập {−x² ≤ −1} = (−∞, −1] ∪ [1, ∞) bị tách làm 2 mảnh rời!", PINK, 20),
        ], y=-4.95, h=2.70, accent=CORAL)

        def pt_g(x, y):
            return O + np.array([x * 1.05, (y + 1.8) * 0.56, 0.0])

        ax_x3 = Arrow(pt_g(-2.45, 0), pt_g(2.45, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y3 = Arrow(pt_g(0, -5.0), pt_g(0, 1.3), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        xs3 = np.linspace(-2.22, 2.22, 120)
        neg_curve = VMobject(color=CORAL, stroke_width=4.0).set_points_smoothly([pt_g(x, -(x ** 2)) for x in xs3])
        lvl_line = DashedLine(pt_g(-2.35, -1.0), pt_g(2.35, -1.0), color=GOLD, stroke_width=2.2, stroke_opacity=0.7)
        # Disconnected sublevel intervals on x-axis
        sub_l = Line(pt_g(-2.35, 0), pt_g(-1.0, 0), color=PINK, stroke_width=7.0)
        sub_r = Line(pt_g(1.0, 0), pt_g(2.35, 0), color=PINK, stroke_width=7.0)
        gap_lbl = Text("Tách 2 mảnh rời!", font=SANS, font_size=17, color=PINK).move_to(pt_g(0.0, 0.55))
        gx1 = Dot(pt_g(1.0, -1.0), radius=0.095, color=GOLD)
        gl1 = Text("x=1, g'(1)=−2", font=SANS, font_size=17, color=GOLD).next_to(gx1, RIGHT, buff=0.10)
        g3_base = VGroup(ax_x3, ax_y3, neg_curve, lvl_line, sub_l, sub_r, gap_lbl, gx1, gl1)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(g3_base), run_time=1.8)

        yg_tr = ValueTracker(1.8)

        def make_neg_probe():
            yv = yg_tr.get_value()
            gy = -(yv ** 2)
            rhs = -2.0 * (yv - 1.0)
            bad = (gy <= -1.0 + 1e-6) and (rhs > 0.05)
            col = CORAL if bad else (MINT if gy <= -1.0 + 1e-6 else SKY)
            dy = Dot(pt_g(yv, gy), radius=0.10, color=col)
            ring = Circle(radius=0.19, color=col, stroke_width=2.8).move_to(pt_g(yv, gy))
            status = "VI PHẠM > 0 ✗" if bad else ("≤ 0 ✓" if gy <= -1.0 + 1e-6 else "g(y) > −1")
            read = Text(f"y={yv:+.2f}: g(y)={gy:+.2f} | g'(1)(y−1)={rhs:+.2f}  {status}", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(dy, ring, read)

        neg_obj = always_redraw(make_neg_probe)
        self.add(neg_obj)
        self.play(yg_tr.animate.set_value(-2.0), run_time=15.0, rate_func=smooth)
        hit3 = Text("y=−2: (−2)(−3) = +6 > 0 ✗", font=SANS, font_size=18, color=CORAL).next_to(pt_g(-2.0, -4.0), RIGHT, buff=0.14)
        self.play(FadeIn(hit3), run_time=0.8)
        self.wait(6.0)
        self.play(yg_tr.animate.set_value(1.6), run_time=8.0, rate_func=smooth)
        self.play(yg_tr.animate.set_value(-2.0), run_time=5.0, rate_func=smooth)
        self.wait(2.0)
        self.remove(neg_obj)
        self.play(FadeOut(Group(cap3, card3, g3_base, hit3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): 2nd-Order Condition on Orthogonal Subspace ∇f(x)⊥
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bậc 2: Hessian chỉ cần ≥ 0 theo phương vuông góc ∇f(x)", color=LAVENDER, size=22, y=4.05)
        card4 = badge_box([
            ("Điều kiện Bậc Hai trên siêu phẳng tiếp xúc mức ∇f(x)⊥:", GOLD, 21),
            ("• Xét f(x₁,x₂) = 1 − exp(−(x₁² + 2x₂²)/2) tại x = (1.5, 0).", WHITE, 20),
            ("• Dọc ∇f(x): độ cong âm (vᵀ∇²f v = −0.41 < 0) — vẫn giả lồi!", CORAL, 20),
            ("• Vuông góc ∇f(x): yᵀ∇²f y = +0.65 ≥ 0 ✓ (tối đa 1 λ âm!).", MINT, 20),
        ], y=-4.95, h=2.70, accent=LAVENDER)

        # Draw elliptical level curve at x=(1.5,0), plus rotating probe vector v(phi)
        e4a = Ellipse(width=4.2, height=2.96, color=TEAL, stroke_width=2.2, stroke_opacity=0.5).move_to(O + LEFT * 0.45)
        e4b = Ellipse(width=2.8, height=1.98, color=LAVENDER, stroke_width=3.2, fill_color=LAVENDER, fill_opacity=0.12).move_to(O + LEFT * 0.45)
        p4 = O + LEFT * 0.45 + RIGHT * 1.40
        grad4 = Arrow(p4, p4 + RIGHT * 1.15, buff=0, color=CORAL, stroke_width=4.0, max_tip_length_to_length_ratio=0.22)
        gl4 = Text("∇f(x)", font=SANS, font_size=18, color=CORAL).next_to(grad4.get_end(), UP, buff=0.08)
        tan4 = DashedLine(p4 + DOWN * 1.75, p4 + UP * 1.75, color=MINT, stroke_width=2.8)
        tl4 = Text("∇f(x)⊥ (yᵀ∇f=0)", font=SANS, font_size=18, color=MINT).next_to(tan4.get_end(), LEFT, buff=0.10)
        dp4 = Dot(p4, radius=0.10, color=GOLD)
        g4_base = VGroup(e4a, e4b, tan4, tl4, grad4, gl4, dp4)

        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(g4_base), run_time=1.8)

        phi_tr = ValueTracker(0.0)

        def make_hess_probe():
            ph = phi_tr.get_value()
            vx, vy = math.cos(ph), math.sin(ph)
            curv = H_RAD * (vx ** 2) + H_TAN * (vy ** 2)
            on_tan = abs(vx) < 0.14
            col = MINT if on_tan else (GOLD if curv >= 0 else CORAL)
            v_arr = Arrow(p4, p4 + np.array([vx * 1.35, vy * 1.35, 0.0]), buff=0, color=col, stroke_width=4.8, max_tip_length_to_length_ratio=0.20)
            # Curvature mini-bar below p4
            tag_str = "VUÔNG GÓC ∇f: ≥ 0 ✓" if on_tan else ("≥ 0" if curv >= 0 else "< 0 (dọc ∇f!)")
            read = Text(f"Góc={math.degrees(ph)%360:05.1f}°  |  yᵀ∇²f(x)y = {curv:+.2f}  ({tag_str})", font=SANS, font_size=19, color=col).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            return VGroup(v_arr, read)

        hess_obj = always_redraw(make_hess_probe)
        self.add(hess_obj)
        self.play(phi_tr.animate.set_value(math.pi / 2), run_time=7.0, rate_func=smooth)
        self.wait(3.5)
        self.play(phi_tr.animate.set_value(2.5 * math.pi), run_time=21.5, rate_func=linear)
        self.wait(4.5)
        self.remove(hess_obj)
        self.play(FadeOut(Group(cap4, card4, g4_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Formula Synthesis (Formulas Last!)
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hai tiêu chuẩn Hàm giả lồi khả vi", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("1. Điều kiện bậc nhất (cần & đủ trên miền lồi):", GOLD, 22),
            ("   f(y) ≤ f(x)  ⇒  ∇f(x)ᵀ(y − x) ≤ 0   (siêu phẳng hỗ trợ)", CYAN, 20),
            ("2. Lưu ý quan trọng: ∇f(x*) = 0 KHÔNG đủ suy ra cực tiểu!", CORAL, 20),
            ("3. Điều kiện bậc hai (khả vi cấp 2):", GOLD, 22),
            ("   yᵀ∇f(x) = 0  ⇒  yᵀ∇²f(x)y ≥ 0   (Hessian ≥ 0 trên ∇f⊥)", MINT, 20),
            ("4. Nếu ∇f(x) = 0 ⇒ ∇²f(x) ⪰ 0. Tối đa 1 giá trị riêng âm!", LAVENDER, 20),
        ], y=0.20, w=8.2, h=5.1, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
