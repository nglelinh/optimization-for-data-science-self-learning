"""Curated Batch 2: 4 high-craft, motion-first 9:16 Manim reels for Optimization.
NO chapter/lesson numbers on screen. Unicode Text only (no LaTeX/MathTex).
"""
import math
import numpy as np
from manim import *
from opt_curated_b1 import (
    FONT, CYAN, BLUE, TEAL, AMBER, CORAL, VIOLET, LIME, WHITE_SOFT, MUTED, PANEL,
    add_backdrop, header_block, caption_pill, formula_card,
)

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24
config.background_color = "#070a12"


class Opt0905FISTA(Scene):
    """Compare ISTA O(1/k) vs FISTA O(1/k^2) error decay curves on ill-conditioned Lasso."""
    def construct(self):
        add_backdrop(self, seed=9)
        hdr = header_block("FISTA Tăng tốc Gần kề", "Quán tính Nesterov vượt trội ISTA", CYAN)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        # Simulate real 1D/2D proximal gradient on ill-conditioned quadratic + L1
        rng = np.random.default_rng(7)
        # f(x) = 0.5*(x1^2 + 25*x2^2) + 0.5*(|x1|+|x2|), L=25, step=1/25
        def prox_l1(v, thr):
            return np.sign(v) * np.maximum(np.abs(v) - thr, 0.0)

        def obj(x):
            return 0.5 * (x[0] ** 2 + 25.0 * x[1] ** 2) + 0.3 * (abs(x[0]) + abs(x[1]))

        def grad(x):
            return np.array([x[0], 25.0 * x[1]])

        L = 25.0
        eta = 1.0 / L
        lam = 0.3
        x0 = np.array([4.0, 0.6])
        K = 60

        # Reference optimum (separable!)
        # x1* = prox(0, lam) = 0; Wait: min 0.5 x1^2 + lam |x1| => x1*=0, shift center to (2.5, 0.3)!
        c = np.array([2.5, 0.3])
        def obj(x):
            return 0.5 * ((x[0] - c[0]) ** 2 + 25.0 * (x[1] - c[1]) ** 2) + lam * (abs(x[0]) + abs(x[1]))
        def grad(x):
            return np.array([x[0] - c[0], 25.0 * (x[1] - c[1])])

        # Exact separable solution:
        x_star = np.array([prox_l1(c[0], lam), prox_l1(25.0 * c[1], lam) / 25.0])
        f_star = obj(x_star)

        # Run ISTA
        xi = x0.copy()
        ista_err = [obj(xi) - f_star]
        for _ in range(K):
            xi = prox_l1(xi - eta * grad(xi), eta * lam)
            ista_err.append(max(obj(xi) - f_star, 1e-8))

        # Run FISTA
        xf = x0.copy()
        yf = x0.copy()
        tk = 1.0
        fista_err = [obj(xf) - f_star]
        for _ in range(K):
            x_next = prox_l1(yf - eta * grad(yf), eta * lam)
            t_next = 0.5 * (1.0 + math.sqrt(1.0 + 4.0 * tk * tk))
            yf = x_next + ((tk - 1.0) / t_next) * (x_next - xf)
            xf = x_next
            tk = t_next
            fista_err.append(max(obj(xf) - f_star, 1e-8))

        assert fista_err[-1] < ista_err[-1] * 0.2

        # Plot log10 error vs iteration k
        ax = Axes(
            x_range=[0, K, 15],
            y_range=[-4.5, 1.0, 1],
            x_length=6.8,
            y_length=5.6,
            axis_config={"color": "#475569", "stroke_width": 2.2, "include_tip": True},
        ).move_to([0, 1.35, 0])
        xl = Text("Vòng lặp k", font=FONT, font_size=19, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.18).align_to(ax.x_axis, RIGHT)
        yl = Text("log₁₀(F − F*)", font=FONT, font_size=19, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.12).align_to(ax.y_axis, UP)

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.9)

        k_t = ValueTracker(0.0)

        def ista_curve():
            n = max(2, int(k_t.get_value()) + 1)
            pts = [ax.c2p(i, max(-4.4, math.log10(ista_err[i]))) for i in range(n)]
            return VMobject(color=CORAL, stroke_width=4.0).set_points_as_corners(pts)

        def fista_curve():
            n = max(2, int(k_t.get_value()) + 1)
            pts = [ax.c2p(i, max(-4.4, math.log10(fista_err[i]))) for i in range(n)]
            return VMobject(color=LIME, stroke_width=4.2).set_points_as_corners(pts)

        def ista_dot():
            i = int(k_t.get_value())
            return Dot(ax.c2p(i, max(-4.4, math.log10(ista_err[i]))), radius=0.10, color=CORAL)

        def fista_dot():
            i = int(k_t.get_value())
            return Dot(ax.c2p(i, max(-4.4, math.log10(fista_err[i]))), radius=0.10, color=LIME)

        def live_stat():
            i = int(k_t.get_value())
            return Text(
                f"k = {i:2d}  |  ISTA: {ista_err[i]:.2e}  |  FISTA: {fista_err[i]:.2e}",
                font=FONT, font_size=19, weight=BOLD, color=WHITE_SOFT
            ).move_to([0, -2.1, 0])

        leg = VGroup(
            VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=CORAL, stroke_width=4), Text("ISTA  O(1/k)", font=FONT, font_size=19, color=CORAL)).arrange(RIGHT, buff=0.12),
            VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=LIME, stroke_width=4), Text("FISTA  O(1/k²)", font=FONT, font_size=19, color=LIME)).arrange(RIGHT, buff=0.12),
        ).arrange(RIGHT, buff=0.6).move_to([0, 4.55, 0])

        ic, fc = always_redraw(ista_curve), always_redraw(fista_curve)
        id_, fd_ = always_redraw(ista_dot), always_redraw(fista_dot)
        ls = always_redraw(live_stat)

        cap1 = caption_pill("Cùng bước prox-gradient, thêm quán tính βₖ·(xₖ − xₖ₋₁)!", CYAN)
        self.play(FadeIn(leg), FadeIn(cap1), FadeIn(ic), FadeIn(fc), FadeIn(id_), FadeIn(fd_), FadeIn(ls), run_time=0.8)
        self.play(k_t.animate.set_value(K), run_time=4.8, rate_func=linear)
        self.wait(0.8)

        cap2 = caption_pill("FISTA có thể gợn sóng nhỏ nhưng giảm sai số nhanh vượt bậc!", LIME)
        self.play(FadeOut(cap1), FadeIn(cap2), run_time=0.8)
        self.wait(0.7)

        fcard = formula_card("yₖ = xₖ + ((tₖ₋₁ − 1) / tₖ)·(xₖ − xₖ₋₁)", "Hội tụ O(1/k²) đạt được với gần như không thêm chi phí", AMBER, y=-2.95)
        self.play(FadeOut(cap2), FadeOut(ls), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt1603FenchelConjugate(Scene):
    """Visualize Fenchel conjugate f*(y) = sup_x (y·x - f(x)) as max vertical gap."""
    def construct(self):
        add_backdrop(self, seed=16)
        hdr = header_block("Đối ngẫu Fenchel", "Khoảng cách dọc lớn nhất theo độ dốc y", VIOLET)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        ax = Axes(
            x_range=[-2.4, 2.4, 1],
            y_range=[-1.5, 4.5, 1],
            x_length=6.6,
            y_length=5.8,
            axis_config={"color": "#475569", "stroke_width": 2.2, "include_tip": True},
        ).move_to([0, 1.35, 0])
        xl = Text("x", font=FONT, font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.14).align_to(ax.x_axis, RIGHT)
        yl = Text("giá trị", font=FONT, font_size=19, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.12).align_to(ax.y_axis, UP)

        # f(x) = 0.5 * x^2  => f*(y) = 0.5 * y^2, maximizer x* = y
        f_curve = ax.plot(lambda x: 0.5 * x * x, x_range=[-2.2, 2.2], color=CYAN, stroke_width=4.0)
        f_lbl = Text("f(x) = ½x²", font=FONT, font_size=20, color=CYAN).move_to(ax.c2p(-1.55, 2.35))

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(f_curve), FadeIn(f_lbl), run_time=1.2)

        y_t = ValueTracker(-1.4)

        def slope_line():
            y = y_t.get_value()
            return ax.plot(lambda x: y * x, x_range=[-2.2, 2.2], color=CORAL, stroke_width=3.2)

        def tangent_line():
            y = y_t.get_value()
            # tangent at x* = y has height f(y) + y*(x - y) = y*x - 0.5*y^2
            return ax.plot(lambda x: y * x - 0.5 * y * y, x_range=[-2.2, 2.2], color=AMBER, stroke_width=2.8)

        def gap_seg():
            y = y_t.get_value()
            return Line(ax.c2p(y, 0.5 * y * y), ax.c2p(y, y * y), color=LIME, stroke_width=5.5)

        def star_dot():
            y = y_t.get_value()
            return Dot(ax.c2p(y, 0.5 * y * y), radius=0.10, color=AMBER)

        def intercept_dot():
            y = y_t.get_value()
            return Dot(ax.c2p(0, -0.5 * y * y), radius=0.10, color=AMBER)

        def live_info():
            y = y_t.get_value()
            return Text(
                f"Độ dốc y = {y:+.2f}   |   x* = {y:+.2f}   |   f*(y) = {0.5*y*y:.2f}",
                font=FONT, font_size=20, weight=BOLD, color=WHITE_SOFT
            ).move_to([0, -2.1, 0])

        sl = always_redraw(slope_line)
        tl = always_redraw(tangent_line)
        gs = always_redraw(gap_seg)
        sd = always_redraw(star_dot)
        ind = always_redraw(intercept_dot)
        li = always_redraw(live_info)

        cap1 = caption_pill("Đoạn xanh = max (y·x − f(x)) chính là giá trị f*(y)!", LIME)
        self.play(FadeIn(cap1), Create(sl), Create(tl), Create(gs), FadeIn(sd), FadeIn(ind), FadeIn(li), run_time=1.0)
        self.play(y_t.animate.set_value(1.8), run_time=4.5, rate_func=smooth)
        self.play(y_t.animate.set_value(1.0), run_time=1.8, rate_func=smooth)
        self.wait(0.6)

        fcard = formula_card("f*(y) = sup (yᵀx − f(x))  ⇒  f(x) + f*(y) ≥ yᵀx", "Luôn lồi và đóng dù f ban đầu không lồi!", AMBER, y=-2.95)
        self.play(FadeOut(cap1), FadeOut(li), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt1702CentralPathNewton(Scene):
    """Visualize barrier central path curving smoothly toward vertex of a 2D feasible polytope."""
    def construct(self):
        add_backdrop(self, seed=17)
        hdr = header_block("Đường Trung tâm & Newton", "Điểm trong băng qua lõi đa diện", TEAL)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        ax = Axes(
            x_range=[-0.3, 3.2, 1],
            y_range=[-0.3, 3.2, 1],
            x_length=6.4,
            y_length=5.8,
            axis_config={"color": "#475569", "stroke_width": 2.2},
        ).move_to([0, 1.35, 0])

        # Feasible polygon: x >= 0, y >= 0, x + y <= 3, x <= 2.2
        poly = Polygon(
            ax.c2p(0, 0), ax.c2p(2.2, 0), ax.c2p(2.2, 0.8), ax.c2p(0, 3.0),
            fill_color=TEAL, fill_opacity=0.18, stroke_color=TEAL, stroke_width=3.2
        )
        # Objective: minimize -(x + 1.6 y) -> optimal vertex is (0, 3)
        opt_dot = Dot(ax.c2p(0, 3.0), radius=0.13, color=AMBER)
        opt_lbl = Text("Nghiệm x*", font=FONT, font_size=20, weight=BOLD, color=AMBER).next_to(opt_dot, RIGHT, buff=0.15)

        self.play(Create(ax), FadeIn(poly), FadeIn(opt_dot), FadeIn(opt_lbl), run_time=1.0)

        # Compute exact central path points for min t*(-x - 1.6y) - log(x) - log(y) - log(3-x-y) - log(2.2-x)
        def solve_center(t_val):
            x, y = 0.8, 0.8
            for _ in range(40):
                s1, s2, s3, s4 = x, y, 3.0 - x - y, 2.2 - x
                gx = -t_val - 1.0 / s1 + 1.0 / s3 + 1.0 / s4
                gy = -1.6 * t_val - 1.0 / s2 + 1.0 / s3
                h11 = 1.0 / s1**2 + 1.0 / s3**2 + 1.0 / s4**2
                h22 = 1.0 / s2**2 + 1.0 / s3**2
                h12 = 1.0 / s3**2
                H = np.array([[h11, h12], [h12, h22]])
                d = -np.linalg.solve(H, np.array([gx, gy]))
                alpha = 1.0
                while True:
                    xn, yn = x + alpha * d[0], y + alpha * d[1]
                    if xn > 1e-4 and yn > 1e-4 and 3.0 - xn - yn > 1e-4 and 2.2 - xn > 1e-4:
                        break
                    alpha *= 0.5
                x, y = xn, yn
                if np.linalg.norm(d) < 1e-7:
                    break
            return (x, y)

        t_grid = np.geomspace(0.25, 28.0, 45)
        cp_pts = [solve_center(tv) for tv in t_grid]
        # Verify final point is close to (0, 3)
        assert cp_pts[-1][0] < 0.15 and cp_pts[-1][1] > 2.8

        path_vm = VMobject(color=CORAL, stroke_width=4.2)
        path_vm.set_points_smoothly([ax.c2p(px, py) for px, py in cp_pts])

        # Also draw analytic center marker (t -> 0)
        ac_dot = Dot(ax.c2p(*cp_pts[0]), radius=0.10, color=CYAN)
        ac_lbl = Text("Tâm giải tích", font=FONT, font_size=18, color=CYAN).next_to(ac_dot, DOWN, buff=0.16)

        cap1 = caption_pill("Tâm giải tích nằm sâu bên trong miền khả thi", CYAN)
        self.play(FadeIn(ac_dot), FadeIn(ac_lbl), FadeIn(cap1), run_time=0.9)

        # Animate bead moving along central path with live Newton tangent arrows
        idx_t = ValueTracker(0.0)
        def bead():
            i = min(len(cp_pts) - 1, int(idx_t.get_value()))
            return Dot(ax.c2p(*cp_pts[i]), radius=0.12, color=AMBER)

        def sub_path():
            i = max(2, min(len(cp_pts), int(idx_t.get_value()) + 1))
            return VMobject(color=CORAL, stroke_width=4.2).set_points_as_corners([ax.c2p(px, py) for px, py in cp_pts[:i]])

        def t_readout():
            i = min(len(cp_pts) - 1, int(idx_t.get_value()))
            tv = t_grid[i]
            return Text(f"t = {tv:5.2f}   |   gap = m/t = {4.0/tv:.3f}", font=FONT, font_size=21, weight=BOLD, color=WHITE_SOFT).move_to([0, -2.1, 0])

        sp = always_redraw(sub_path)
        bd = always_redraw(bead)
        tr = always_redraw(t_readout)

        cap2 = caption_pill("Mỗi bước Newton gốc–đối ngẫu bám sát đường trung tâm!", CORAL)
        self.play(FadeOut(cap1), FadeIn(cap2), FadeIn(sp), FadeIn(bd), FadeIn(tr), run_time=0.8)
        self.play(idx_t.animate.set_value(len(cp_pts) - 1), run_time=4.5, rate_func=smooth)
        self.play(Flash(ax.c2p(0, 3.0), color=AMBER, flash_radius=0.5), run_time=0.8)

        fcard = formula_card("r_dual = 0,  r_cent = −diag(u)h(x) − (1/t)1", "Hệ tuyến tính Newton đưa (x, u) trượt thẳng về đỉnh x*", AMBER, y=-2.95)
        self.play(FadeOut(cap2), FadeOut(tr), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt1801SecantCurvature(Scene):
    """Show the 1D secant chord approximating curvature and why s^T y > 0 is required."""
    def construct(self):
        add_backdrop(self, seed=18)
        hdr = header_block("Phương trình Secant & Độ cong", "Xấp xỉ Hessian không cần đạo hàm bậc hai", LIME)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        ax = Axes(
            x_range=[-0.4, 3.4, 1],
            y_range=[-0.5, 4.2, 1],
            x_length=6.6,
            y_length=5.6,
            axis_config={"color": "#475569", "stroke_width": 2.2, "include_tip": True},
        ).move_to([0, 1.35, 0])
        xl = Text("x", font=FONT, font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.14).align_to(ax.x_axis, RIGHT)
        yl = Text("f'(x)", font=FONT, font_size=20, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.12).align_to(ax.y_axis, UP)

        # Gradient curve f'(x) = 0.35*x^2 + 0.4*x (convex increasing!)
        def gp(x):
            return 0.35 * x * x + 0.4 * x

        g_curve = ax.plot(gp, x_range=[-0.2, 3.0], color=CYAN, stroke_width=4.0)
        g_lbl = Text("Đạo hàm g(x) = f'(x)", font=FONT, font_size=19, color=CYAN).move_to(ax.c2p(1.3, 3.7))
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(g_curve), FadeIn(g_lbl), run_time=1.1)

        xk = 0.6
        xk_dot = Dot(ax.c2p(xk, gp(xk)), radius=0.11, color=WHITE_SOFT)
        xk_lbl = Text("xₖ", font=FONT, font_size=20, color=WHITE_SOFT).next_to(xk_dot, UL, buff=0.1)

        x_next_t = ValueTracker(2.6)

        def next_dot():
            xn = x_next_t.get_value()
            return Dot(ax.c2p(xn, gp(xn)), radius=0.11, color=AMBER)

        def secant_line():
            xn = x_next_t.get_value()
            slope = (gp(xn) - gp(xk)) / (xn - xk)
            return Line(
                ax.c2p(xk, gp(xk)), ax.c2p(xn, gp(xn)),
                color=LIME, stroke_width=4.2
            )

        def ds_line():
            xn = x_next_t.get_value()
            return Line(ax.c2p(xk, gp(xk)), ax.c2p(xn, gp(xk)), color=VIOLET, stroke_width=2.8)

        def dy_line():
            xn = x_next_t.get_value()
            return Line(ax.c2p(xn, gp(xk)), ax.c2p(xn, gp(xn)), color=CORAL, stroke_width=2.8)

        def stat():
            xn = x_next_t.get_value()
            s = xn - xk
            y = gp(xn) - gp(xk)
            b = y / s
            return Text(
                f"s = {s:.2f}  |  y = {y:.2f}  |  Bₖ₊₁ ≈ y/s = {b:.2f}  |  sᵀy = {s*y:.2f} > 0",
                font=FONT, font_size=18, weight=BOLD, color=WHITE_SOFT
            ).move_to([0, -2.1, 0])

        nd = always_redraw(next_dot)
        sc = always_redraw(secant_line)
        ds = always_redraw(ds_line)
        dy = always_redraw(dy_line)
        st = always_redraw(stat)

        cap1 = caption_pill("Độ dốc dây cung y / s ước lượng độ cong Bₖ₊₁ ≈ ∇²f!", LIME)
        self.play(FadeIn(xk_dot), FadeIn(xk_lbl), FadeIn(nd), Create(ds), Create(dy), Create(sc), FadeIn(st), FadeIn(cap1), run_time=1.0)
        self.play(x_next_t.animate.set_value(1.25), run_time=3.5, rate_func=smooth)
        self.play(x_next_t.animate.set_value(2.2), run_time=2.0, rate_func=smooth)
        self.wait(0.6)

        fcard = formula_card("Bₖ₊₁ · sₖ = yₖ     với điều kiện     sₖᵀ yₖ > 0", "Bảo toàn tính xác định dương cho ma trận BFGS", AMBER, y=-2.95)
        self.play(FadeOut(cap1), FadeOut(st), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)
