"""Manim 3D-neon reel (>= 3 min): Transformations & Change of Variables — Log-Transform Unveiling Hidden Convexity.
Lesson: 04-05 Transformations and Change of Variables (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-05 ───────────────────────────────────
# min_{x1, x2 > 0} f(x1, x2) = 1 / (x1 * x2)  s.t. x1 + 2*x2 <= 4
# Change of variables: x1 = exp(y1), x2 = exp(y2)
# Log objective: f~(y1, y2) = -y1 - y2 (linear!)
# Log constraint: log(exp(y1) + 2*exp(y2)) - log(4) <= 0 (log-sum-exp, convex!)
# Optimal in y-space: y1* = ln(2) ~= 0.6931, y2* = 0
# Recovered in x-space: x1* = 2, x2* = 1, f* = 0.5
y1_star = math.log(2.0)
y2_star = 0.0
assert abs(math.exp(y1_star) - 2.0) < 1e-9 and abs(math.exp(y2_star) - 1.0) < 1e-9
assert abs(math.log(math.exp(y1_star) + 2.0 * math.exp(y2_star)) - math.log(4.0)) < 1e-9
assert abs(1.0 / (2.0 * 1.0) - 0.5) < 1e-9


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


class OptTransformations(Scene):
    def construct(self):
        stars = make_starfield(90, seed=405)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-05 BIẾN ĐỔI & ĐỔI BIẾN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Giải Mã Tính Lồi Ẩn", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Biến Đổi Đơn Điệu · Đổi Biến Log · Quy Hoạch Hình Học", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Stage coords for x-space: x1 in [0, 4.4], x2 in [0, 2.6]
        def pt_x(x1, x2):
            px = -2.15 + x1 * 1.05
            py = -1.35 + x2 * 1.55
            return np.array([px, py, 0.0])

        ax_x1 = Arrow(pt_x(-0.2, 0), pt_x(4.4, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_x2 = Arrow(pt_x(0, -0.2), pt_x(0, 2.55), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x1.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_x2.get_end(), RIGHT, buff=0.08)
        tri_x = Polygon(
            pt_x(0.02, 0.02), pt_x(4.0, 0.02), pt_x(0.02, 2.0),
            fill_color=TEAL, fill_opacity=0.20, stroke_color=TEAL, stroke_width=3.2,
        )
        lbl_cx = Text("x₁ + 2x₂ ≤ 4", font=SANS, font_size=17, color=TEAL).move_to(pt_x(1.05, 0.42))
        base_x = VGroup(ax_x1, ax_x2, lx1, lx2, tri_x, lbl_cx)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Hyperbolic Contours 1/(x1*x2) = c in Original x-Space
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Không gian gốc (x₁, x₂) · Đường đồng mức hypebol 1/(x₁x₂) = c", color=CORAL, size=21, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · min f(x₁, x₂) = 1/(x₁x₂)   (x₁, x₂ > 0):", GOLD, 21),
            ("• Ràng buộc:  x₁ + 2x₂ ≤ 4   (tam giác mở màu ngọc).", WHITE, 20),
            ("• Đường mức f = c là hypebol x₁x₂ = 1/c trượt dần lên góc phải.", CYAN, 20),
            ("• Tiếp xúc biên tại x* = (2, 1) với f* = 1/(2·1) = 0.50!", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_x), FadeIn(card1), run_time=2.2,
        )

        c_tr = ValueTracker(1.80)

        def make_hyp():
            c = c_tr.get_value()
            k = 1.0 / c  # x1 * x2 = k
            xs = np.linspace(max(0.25, k / 2.45), 4.25, 55)
            pts = [pt_x(x, min(2.45, k / x)) for x in xs]
            hit = abs(c - 0.50) < 0.035
            col = GOLD if hit else CORAL
            crv = VMobject(color=col, stroke_width=4.2).set_points_smoothly(pts)
            glow = VMobject(color=col, stroke_width=10.0, stroke_opacity=0.16).set_points_smoothly(pts)
            # Closest point on hyperbola along ray x1 = 2*x2 -> x2 = sqrt(k/2), x1 = 2*x2
            x2p = math.sqrt(k / 2.0)
            x1p = 2.0 * x2p
            dp = Dot(pt_x(min(4.2, x1p), min(2.45, x2p)), radius=0.10, color=col)
            st = "TIẾP XÚC x*=(2,1) ★" if hit else ("NGOÀI MIỀN ✗" if c < 0.50 else "CẮT MIỀN ℱ")
            read = fit_readout(f"f = 1/(x₁x₂) = {c:.2f}  ·  x₁x₂ = {k:.2f}   [{st}]", col)
            return VGroup(glow, crv, dp, read)

        hyp_obj = always_redraw(make_hyp)
        self.add(hyp_obj)
        self.play(c_tr.animate.set_value(0.50), run_time=14.0, rate_func=smooth)
        d_xs = Dot(pt_x(2.0, 1.0), radius=0.115, color=GOLD)
        l_xs = Text("x*=(2,1)", font=SANS, font_size=18, color=GOLD).next_to(d_xs, UP + RIGHT, buff=0.08)
        self.play(FadeIn(d_xs), FadeIn(l_xs), run_time=1.0)
        self.wait(4.5)
        self.play(c_tr.animate.set_value(0.32), run_time=6.5, rate_func=smooth)
        self.play(c_tr.animate.set_value(0.50), run_time=7.5, rate_func=smooth)
        self.wait(2.5)
        self.remove(hyp_obj)
        self.play(FadeOut(Group(cap1, card1, d_xs, l_xs, base_x)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Live Continuous Log-Morph x -> y = log(x)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phép biến hình Log · xᵢ = e^(yᵢ) duỗi hypebol thành ĐƯỜNG THẲNG!", color=CYAN, size=21, y=4.08)
        card2 = badge_box([
            ("Định lý 2 (đổi biến yᵢ = log xᵢ) + Định lý 1 (lấy log mục tiêu):", GOLD, 20),
            ("• Hypebol 1/(x₁x₂) = c  ⟶  đường thẳng  −y₁ − y₂ = log c !", CYAN, 20),
            ("• Biên x₁ + 2x₂ = 4  ⟶  đường cong lồi  log(e^y₁ + 2e^y₂) = log 4.", MINT, 20),
            ("• Bài toán phi lồi lập tức lộ diện là BÀI TOÁN LỒI hoàn hảo!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Coordinate helper for y-space: y1 in [-1.5, 1.8], y2 in [-1.5, 1.2]
        def pt_y(y1, y2):
            px = -0.25 + y1 * 1.45
            py = 0.55 + y2 * 1.45
            return np.array([px, py, 0.0])

        # Precompute boundary curve in x-space and y-space (same parameter t in [0.10, 0.92])
        ts_b = np.linspace(0.08, 0.92, 50)
        bx_pts = [pt_x(4.0 * t, 2.0 * (1.0 - t)) for t in ts_b]
        by_pts = [pt_y(math.log(4.0 * t), math.log(2.0 * (1.0 - t))) for t in ts_b]

        # Precompute 3 objective contours (c = 1.0, 0.5, 0.35) in x-space and y-space
        c_levels = [1.0, 0.5, 0.35]
        cx_curves, cy_curves = [], []
        for cv in c_levels:
            kv = 1.0 / cv
            # Parametrize y1 in [-0.65, 1.35], y2 = ln(k) - y1
            y1s = np.linspace(-0.55, 1.30, 45)
            y2s = np.log(kv) - y1s
            pts_c_x = [pt_x(min(4.2, math.exp(a)), min(2.45, math.exp(b))) for a, b in zip(y1s, y2s)]
            pts_c_y = [pt_y(a, max(-1.55, min(1.35, b))) for a, b in zip(y1s, y2s)]
            cx_curves.append(pts_c_x)
            cy_curves.append(pts_c_y)

        p_opt_x = pt_x(2.0, 1.0)
        p_opt_y = pt_y(y1_star, y2_star)

        m_tr = ValueTracker(0.0)

        def make_morph():
            m = m_tr.get_value()
            g = VGroup()
            # Boundary curve morphing from straight x1+2x2=4 to log-sum-exp curve
            b_pts = [(1.0 - m) * p0 + m * p1 for p0, p1 in zip(bx_pts, by_pts)]
            g.add(VMobject(color=TEAL, stroke_width=4.4).set_points_smoothly(b_pts))
            # 3 objective curves morphing from hyperbolas to parallel straight lines
            cols = [CYAN, GOLD, PINK]
            for c0, c1, col in zip(cx_curves, cy_curves, cols):
                c_pts = [(1.0 - m) * p0 + m * p1 for p0, p1 in zip(c0, c1)]
                g.add(VMobject(color=col, stroke_width=3.8 if col == GOLD else 2.8).set_points_smoothly(c_pts))
            # Optimal point moving from (2,1) to (ln2, 0)
            po = (1.0 - m) * p_opt_x + m * p_opt_y
            g.add(Dot(po, radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.6).move_to(po))
            lbl = "Không gian y = log(x)  ·  LỒI ✓" if m > 0.7 else ("Đang biến đổi log..." if m > 0.2 else "Không gian gốc (x₁, x₂)")
            g.add(fit_readout(f"Tiến độ đổi biến: {int(m*100):3d}%   [{lbl}]", MINT if m > 0.7 else CYAN))
            return g

        morph_obj = always_redraw(make_morph)
        self.add(morph_obj)
        self.play(m_tr.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.wait(5.0)
        self.play(m_tr.animate.set_value(0.0), run_time=9.5, rate_func=smooth)
        self.play(m_tr.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        self.wait(2.5)
        self.remove(morph_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Solving Linear Objective in y-Space & Recovering x*
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Giải trong không gian y → Khôi phục x* = (e^y₁*, e^y₂*)", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Giải bài toán lồi mới min (−y₁ − y₂)  s.t.  log(e^y₁+2e^y₂) ≤ log 4:", GOLD, 20),
            ("• BĐT AM-GM:  e^y₁ + 2e^y₂ ≥ 2√(2e^(y₁+y₂)), dấu bằng khi e^y₁ = 2e^y₂ = 2.", WHITE, 19),
            ("• Nghiệm y-space:  y₁* = log 2 ≈ 0.693,   y₂* = 0.", CYAN, 20),
            ("• Khôi phục nghiệm gốc:  x₁* = e^(log 2) = 2,   x₂* = e⁰ = 1 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        ax_y1 = Arrow(pt_y(-1.45, 0), pt_y(1.85, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y2 = Arrow(pt_y(0, -1.45), pt_y(0, 1.35), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ly1 = Text("y₁", font=SANS, font_size=19, color=WHITE).next_to(ax_y1.get_end(), DOWN, buff=0.08)
        ly2 = Text("y₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y2.get_end(), RIGHT, buff=0.08)
        lse_crv = VMobject(color=TEAL, stroke_width=4.4).set_points_smoothly(by_pts)
        # Shaded feasible convex region below/left of log-sum-exp boundary
        lse_poly = Polygon(
            pt_y(-1.45, -1.45), pt_y(1.30, -1.45), *by_pts, pt_y(-1.45, 0.68),
            fill_color=TEAL, fill_opacity=0.20, stroke_width=0,
        )
        base_y = VGroup(lse_poly, ax_y1, ax_y2, ly1, ly2, lse_crv)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base_y), run_time=1.6)

        k_tr = ValueTracker(-0.80)  # y1 + y2 = k, optimal at k* = ln(2) ~= 0.693

        def make_lin_sweep():
            k = k_tr.get_value()
            p0 = pt_y(k - 1.20, 1.20)
            p1 = pt_y(k + 1.20, -1.20)
            hit = abs(k - y1_star) < 0.04
            col = GOLD if hit else CYAN
            ln = Line(p0, p1, color=col, stroke_width=4.2)
            glow = Line(p0, p1, color=col, stroke_width=10.0, stroke_opacity=0.16)
            dp = Dot(pt_y(y1_star, y2_star), radius=0.11, color=GOLD if hit else TEAL)
            st = "TỐI ƯU y*=(0.693, 0) → x*=(2,1) ★" if hit else f"−y₁−y₂ = {-k:+.2f}"
            read = fit_readout(f"y₁ + y₂ = {k:+.2f}   [{st}]", col)
            return VGroup(glow, ln, dp, read)

        lin_obj = always_redraw(make_lin_sweep)
        self.add(lin_obj)
        self.play(k_tr.animate.set_value(y1_star), run_time=13.5, rate_func=smooth)
        l_ys = Text("y*=(ln2, 0)", font=SANS, font_size=17, color=GOLD).next_to(pt_y(y1_star, y2_star), UP, buff=0.18)
        self.play(FadeIn(l_ys), run_time=0.9)
        self.wait(5.0)
        self.play(k_tr.animate.set_value(1.15), run_time=6.5, rate_func=smooth)
        self.play(k_tr.animate.set_value(y1_star), run_time=7.0, rate_func=smooth)
        self.wait(3.0)
        self.remove(lin_obj)
        self.play(FadeOut(Group(cap3, card3, l_ys, base_y)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Log-Sum-Exp Convex Surface (Geometric Program)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Mô phỏng 3D · Mặt lồi Log-Sum-Exp trong Quy hoạch Hình học", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Tổng quát · Quy hoạch Hình học (Geometric Programming):", GOLD, 21),
            ("• Đơn thức dương γx₁^a₁…xₙ^aₙ  ⟶  e^(aᵀy + b)  (lồi theo y).", CYAN, 20),
            ("• Đa thức dương ∑e^(aₖᵀy+bₖ)  ⟶  log(∑e^(aₖᵀy+bₖ))  (log-sum-exp!).", MINT, 20),
            ("• Ràng buộc đẳng thức đơn thức  ⟶  siêu phẳng affine cᵀy + d = 0.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.35)
        ys_3 = np.linspace(-1.2, 1.2, 22)
        slices = [-0.9, -0.3, 0.3, 0.9]

        def make_3d_lse():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            cols = [TEAL, CYAN, LAVENDER, PINK]
            for s0, col in zip(slices, cols):
                z_v = np.log(np.exp(ys_3) + 2.0 * np.exp(s0)) - math.log(4.0)
                pts3 = np.column_stack([ys_3, np.full_like(ys_3, s0), z_v * 0.72])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 1.12, 0.35 + p[1] * 1.12, 0.0]) for p in rot]
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.82).set_points_smoothly(pts2))
            # Level curve z = 0 (feasible boundary)
            ts_l = np.linspace(0.12, 0.88, 30)
            b3 = np.column_stack([np.log(4.0 * ts_l), np.log(2.0 * (1.0 - ts_l)), np.zeros_like(ts_l)])
            brot = b3 @ R.T
            bpts2 = [np.array([p[0] * 1.12, 0.35 + p[1] * 1.12, 0.0]) for p in brot]
            g.add(VMobject(color=GOLD, stroke_width=4.8).set_points_smoothly(bpts2))
            # Optimal dot (ln2, 0, 0)
            op = (np.array([y1_star, 0.0, 0.0]) @ R.T)[:2] * 1.12 + np.array([0, 0.35])
            g.add(Dot([op[0], op[1], 0], radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to([op[0], op[1], 0]))
            return g

        lse3d = always_redraw(make_3d_lse)
        self.add(lse3d)
        self.play(az_tr.animate.set_value(0.35 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.8)
        self.remove(lse3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Biến đổi & Đổi biến trong Tối ưu hóa", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("• Định lý 1:  h tăng ngặt ⇒ min f(x)  ⇔  min h(f(x)).", GOLD, 21),
            ("• Định lý 2:  φ song ánh ⇒ min f(x)  ⇔  min f(φ(y)), x* = φ(y*).", CYAN, 20),
            ("• GP → Lồi:  yᵢ = log xᵢ  &  log(∑e^(aₖᵀy+bₖ)) (log-sum-exp).", MINT, 20),
            ("• Ví dụ 04-05:  min 1/(x₁x₂)  →  y*=(ln 2, 0)  →  x*=(2, 1), f*=0.5.", LAVENDER, 20),
            ("• Bài học 04-05 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
