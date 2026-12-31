"""Curated Batch 3: 4 high-craft, motion-first 9:16 Manim reels for Optimization.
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


class Opt2203FrankWolfe(Scene):
    """Frank-Wolfe zigzagging toward the boundary of an L1 diamond using linear oracle vertices."""
    def construct(self):
        add_backdrop(self, seed=22)
        hdr = header_block("Thuật toán Frank–Wolfe", "Tối ưu tuyến tính trên đỉnh đa diện", CYAN)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        ax = Axes(
            x_range=[-1.6, 2.2, 1],
            y_range=[-1.5, 1.8, 1],
            x_length=6.6,
            y_length=5.6,
            axis_config={"color": "#475569", "stroke_width": 2.0},
        ).move_to([0, 1.35, 0])

        # L1 diamond: |x| + |y| <= 1
        diamond = Polygon(
            ax.c2p(1, 0), ax.c2p(0, 1), ax.c2p(-1, 0), ax.c2p(0, -1),
            fill_color=TEAL, fill_opacity=0.18, stroke_color=TEAL, stroke_width=3.6
        )
        # Unconstrained minimum outside at (1.5, 0.7) -> f(x, y) = 0.5*((x-1.5)^2 + (y-0.7)^2)
        target = np.array([1.5, 0.7])
        # Constrained minimum on edge x + y = 1: shift target along (-1,-1) => (0.9, 0.1)
        x_star = np.array([0.9, 0.1])
        assert abs(x_star[0] + x_star[1] - 1.0) < 1e-9

        rings = VGroup()
        for r, op in [(0.45, 0.28), (0.85, 0.36), (1.3, 0.44)]:
            pts = [ax.c2p(target[0] + r * math.cos(th), target[1] + r * math.sin(th)) for th in np.linspace(0, TAU, 70)]
            rings.add(VMobject(color=BLUE, stroke_width=2.0, stroke_opacity=op).set_points_as_corners(pts))

        t_dot = Dot(ax.c2p(*target), radius=0.09, color=CORAL)
        t_lbl = Text("Đáy tự do", font=FONT, font_size=18, color=CORAL).next_to(t_dot, UR, buff=0.08)
        opt_dot = Dot(ax.c2p(*x_star), radius=0.11, color=AMBER)
        opt_lbl = Text("x*", font=FONT, font_size=20, weight=BOLD, color=AMBER).next_to(opt_dot, RIGHT, buff=0.12)

        self.play(Create(ax), FadeIn(diamond), FadeIn(rings), FadeIn(t_dot), FadeIn(t_lbl), FadeIn(opt_dot), FadeIn(opt_lbl), run_time=1.1)

        # Simulate FW steps from (-0.6, 0.3) using gamma_k = 2 / (k + 2)
        verts = np.array([[1, 0], [0, 1], [-1, 0], [0, -1]], dtype=float)
        x = np.array([-0.6, 0.3])
        traj = [x.copy()]
        s_list = []
        for k in range(10):
            g = x - target
            s = verts[np.argmin(verts @ g)]
            gamma = 2.0 / (k + 2.0)
            s_list.append(s.copy())
            x = (1.0 - gamma) * x + gamma * s
            traj.append(x.copy())

        cap1 = caption_pill("Mỗi bước giải LP trên đa diện → chọn 1 đỉnh sₖ rồi kéo gần!", CYAN)
        self.play(FadeIn(cap1), run_time=0.6)

        cur_dot = Dot(ax.c2p(*traj[0]), radius=0.11, color=WHITE_SOFT)
        self.play(FadeIn(cur_dot), run_time=0.4)
        segs = VGroup()
        for k in range(7):
            s_dot = Dot(ax.c2p(*s_list[k]), radius=0.12, color=VIOLET)
            ray = DashedLine(ax.c2p(*traj[k]), ax.c2p(*s_list[k]), color=VIOLET, stroke_width=2.2, dash_length=0.12)
            step = Line(ax.c2p(*traj[k]), ax.c2p(*traj[k + 1]), color=LIME, stroke_width=3.8)
            segs.add(step)
            self.play(FadeIn(s_dot, scale=1.3), Create(ray), run_time=0.35)
            self.play(Create(step), cur_dot.animate.move_to(ax.c2p(*traj[k + 1])), FadeOut(ray), FadeOut(s_dot), run_time=0.55)

        self.play(Flash(ax.c2p(*x_star), color=AMBER, flash_radius=0.45), run_time=0.7)
        fcard = formula_card("xₖ₊₁ = (1 − γₖ) xₖ + γₖ sₖ   |   γₖ = 2 / (k + 2)", "Không cần phép chiếu — hội tụ O(1/k) theo khe hở đối ngẫu", AMBER, y=-2.95)
        self.play(FadeOut(cap1), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt2304PathwiseLasso(Scene):
    """Lasso regularization path beta_j(lambda) turning active smoothly from right to left."""
    def construct(self):
        add_backdrop(self, seed=23)
        hdr = header_block("Pathwise Lasso", "Quỹ đạo hệ số & kích hoạt từng biến theo λ", VIOLET)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        # Construct real synthetic Lasso path (4 features) via coordinate descent
        lam_grid = np.linspace(0.05, 1.0, 60)[::-1]  # high -> low lambda
        # Exact piecewise-linear orthogonal-design Lasso trajectories for crystal-clear intuition
        # beta_j(lam) = sign(z_j) * max(|z_j| - lam, 0)
        z = np.array([0.92, -0.74, 0.50, -0.26])
        colors = [CYAN, CORAL, LIME, AMBER]
        labels = ["β₁ (mạnh nhất)", "β₂", "β₃", "β₄ (yếu nhất)"]
        paths = [np.sign(zj) * np.maximum(np.abs(zj) - lam_grid, 0.0) for zj in z]

        ax = Axes(
            x_range=[0.0, 1.05, 0.25],
            y_range=[-0.85, 0.95, 0.4],
            x_length=6.6,
            y_length=5.6,
            axis_config={"color": "#475569", "stroke_width": 2.2, "include_tip": True},
        ).move_to([0, 1.35, 0])
        xl = Text("λ (giảm dần từ phải → trái)", font=FONT, font_size=18, color=MUTED).next_to(ax, DOWN, buff=0.22)
        yl = Text("Hệ số βⱼ", font=FONT, font_size=19, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.12).align_to(ax.y_axis, UP)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.9)

        # Sweep active index from 0 (lam=1.0) to 59 (lam=0.05)
        idx_t = ValueTracker(0.0)

        def draw_paths():
            i = max(2, int(idx_t.get_value()) + 1)
            grp = VGroup()
            for j in range(4):
                pts = [ax.c2p(lam_grid[k], paths[j][k]) for k in range(i)]
                grp.add(VMobject(color=colors[j], stroke_width=4.0).set_points_as_corners(pts))
                grp.add(Dot(pts[-1], radius=0.09, color=colors[j]))
            return grp

        def scan_line():
            i = min(len(lam_grid) - 1, int(idx_t.get_value()))
            lv = lam_grid[i]
            return DashedLine(ax.c2p(lv, -0.8), ax.c2p(lv, 0.9), color=WHITE_SOFT, stroke_width=2.0, stroke_opacity=0.6)

        def stat():
            i = min(len(lam_grid) - 1, int(idx_t.get_value()))
            lv = lam_grid[i]
            active = sum(1 for j in range(4) if abs(paths[j][i]) > 1e-6)
            return Text(f"λ = {lv:.2f}   |   Số biến khác 0 (Active Set) = {active} / 4", font=FONT, font_size=20, weight=BOLD, color=WHITE_SOFT).move_to([0, -2.1, 0])

        dp = always_redraw(draw_paths)
        sl = always_redraw(scan_line)
        st = always_redraw(stat)

        cap1 = caption_pill("Warm-start: dùng nghiệm tại λₖ để giải cực nhanh λₖ₊₁!", VIOLET)
        self.play(FadeIn(dp), FadeIn(sl), FadeIn(st), FadeIn(cap1), run_time=0.8)
        self.play(idx_t.animate.set_value(len(lam_grid) - 1), run_time=5.0, rate_func=linear)
        self.wait(0.8)

        fcard = formula_card("λₘₐₓ → ... → λₘᵢₙ   (warm-start + active set)", "Hầu hết hệ số bằng 0 nên mỗi bước CD chỉ tốn vài phép tính", AMBER, y=-2.95)
        self.play(FadeOut(cap1), FadeOut(st), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt2605SVRGVariance(Scene):
    """Compare noisy SGD gradient cloud vs variance-reduced SVRG cloud shrinking to zero."""
    def construct(self):
        add_backdrop(self, seed=26)
        hdr = header_block("Giảm phương sai SVRG", "Đám mây gradient co gọn về đúng tâm thật", TEAL)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        # Two side-by-side panels inside frame
        left_box = RoundedRectangle(width=3.6, height=4.4, corner_radius=0.2, fill_color=PANEL, fill_opacity=0.8, stroke_color=CORAL, stroke_width=2.4).move_to([-2.0, 1.5, 0])
        right_box = RoundedRectangle(width=3.6, height=4.4, corner_radius=0.2, fill_color=PANEL, fill_opacity=0.8, stroke_color=LIME, stroke_width=2.4).move_to([2.0, 1.5, 0])
        l_title = Text("SGD thường", font=FONT, font_size=23, weight=BOLD, color=CORAL).next_to(left_box, UP, buff=0.2)
        r_title = Text("SVRG (biến kiểm soát)", font=FONT, font_size=23, weight=BOLD, color=LIME).next_to(right_box, UP, buff=0.2)

        l_center = Dot(left_box.get_center(), radius=0.09, color=AMBER)
        r_center = Dot(right_box.get_center(), radius=0.09, color=AMBER)

        self.play(Create(left_box), Create(right_box), FadeIn(l_title), FadeIn(r_title), FadeIn(l_center), FadeIn(r_center), run_time=0.9)

        rng = np.random.default_rng(26)
        angles = rng.uniform(0, TAU, 26)
        radii = rng.uniform(0.35, 1.35, 26)

        scale_t = ValueTracker(1.0)

        def sgd_cloud():
            # stays permanently noisy!
            grp = VGroup()
            for a, r in zip(angles, radii):
                p = left_box.get_center() + np.array([r * math.cos(a), r * math.sin(a), 0])
                grp.add(Dot(p, radius=0.075, color=CORAL, fill_opacity=0.82))
            return grp

        def svrg_cloud():
            sc = scale_t.get_value()
            grp = VGroup()
            for a, r in zip(angles, radii):
                rr = r * sc
                p = right_box.get_center() + np.array([rr * math.cos(a), rr * math.sin(a), 0])
                grp.add(Dot(p, radius=0.075, color=LIME, fill_opacity=0.88))
            return grp

        def svrg_ring():
            sc = scale_t.get_value()
            return Circle(radius=max(0.08, 1.35 * sc), color=LIME, stroke_width=2.0, stroke_opacity=0.5).move_to(right_box.get_center())

        def stat():
            sc = scale_t.get_value()
            return Text(f"Tiến gần nghiệm x*  |  Bán kính phương sai SVRG: {sc*100:4.0f}%", font=FONT, font_size=19, weight=BOLD, color=WHITE_SOFT).move_to([0, -1.65, 0])

        sc1 = always_redraw(sgd_cloud)
        sc2 = always_redraw(svrg_cloud)
        sr = always_redraw(svrg_ring)
        st = always_redraw(stat)

        cap1 = caption_pill("SGD luôn dao động dù sát nghiệm; SVRG trừ nhiễu bằng mốc w̃!", TEAL, y=-3.75)
        self.play(FadeIn(sc1), FadeIn(sc2), FadeIn(sr), FadeIn(st), FadeIn(cap1), run_time=0.8)
        self.play(scale_t.animate.set_value(0.08), run_time=4.2, rate_func=smooth)
        self.wait(0.8)

        fcard = formula_card("vₖ = gᵢ(wₖ) − gᵢ(w̃) + μ", "Phương sai → 0 khi wₖ → w*, mở khóa hội tụ tuyến tính!", AMBER, y=-2.85)
        self.play(FadeOut(cap1), FadeOut(st), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt3001Concentration(Scene):
    """Gaussian concentration in high dimension: ||g||/sqrt(d) concentrates sharply around 1."""
    def construct(self):
        add_backdrop(self, seed=30)
        hdr = header_block("Tập trung Xác suất Chiều cao", "Chuẩn vector ngẫu nhiên tụ chặt quanh √d", AMBER)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        rng = np.random.default_rng(30)
        dims = [2, 8, 32, 128]
        hists = {}
        bins = np.linspace(0.0, 2.0, 25)
        for d in dims:
            g = rng.normal(size=(3000, d))
            norms = np.linalg.norm(g, axis=1) / math.sqrt(d)
            counts, _ = np.histogram(norms, bins=bins, density=True)
            hists[d] = counts

        ax = Axes(
            x_range=[0.0, 2.0, 0.5],
            y_range=[0.0, 6.2, 2.0],
            x_length=6.8,
            y_length=5.4,
            axis_config={"color": "#475569", "stroke_width": 2.2, "include_tip": True},
        ).move_to([0, 1.35, 0])
        xl = Text("||g||₂ / √d", font=FONT, font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.18).align_to(ax.x_axis, RIGHT)
        yl = Text("Mật độ", font=FONT, font_size=19, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.12).align_to(ax.y_axis, UP)
        ref = DashedLine(ax.c2p(1.0, 0), ax.c2p(1.0, 6.0), color=AMBER, stroke_width=2.6)
        ref_lbl = Text("Kỳ vọng ≈ 1", font=FONT, font_size=18, color=AMBER).next_to(ref, UP, buff=0.12)

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), Create(ref), FadeIn(ref_lbl), run_time=1.0)

        def make_bars(counts, color):
            bars = VGroup()
            bw = (bins[1] - bins[0])
            for i, h in enumerate(counts):
                h_clamped = min(h, 6.0)
                x0, x1 = bins[i], bins[i + 1]
                p_bl = ax.c2p(x0, 0)
                p_tr = ax.c2p(x1, h_clamped)
                rect = Rectangle(
                    width=max(0.02, p_tr[0] - p_bl[0] - 0.02),
                    height=max(0.01, p_tr[1] - p_bl[1]),
                    fill_color=color, fill_opacity=0.72, stroke_color=WHITE_SOFT, stroke_width=0.6
                )
                rect.move_to([(p_bl[0] + p_tr[0]) / 2, (p_bl[1] + p_tr[1]) / 2, 0])
                bars.add(rect)
            return bars

        d_colors = {2: CORAL, 8: VIOLET, 32: CYAN, 128: LIME}
        cur_bars = make_bars(hists[2], d_colors[2])
        d_badge = Text("Chiều d = 2   (rất phân tán)", font=FONT, font_size=22, weight=BOLD, color=CORAL).move_to([0, -2.1, 0])
        cap1 = caption_pill("Khi chiều d tăng, khối lượng xác suất dồn cực chặt về lớp vỏ!", AMBER)

        self.play(FadeIn(cur_bars), FadeIn(d_badge), FadeIn(cap1), run_time=0.9)
        self.wait(0.8)

        descs = {
            8: "Chiều d = 8   (bắt đầu tụ lại)",
            32: "Chiều d = 32   (nhọn rõ rệt)",
            128: "Chiều d = 128   (nhọn như mũi kim!)",
        }
        for d in [8, 32, 128]:
            nb = make_bars(hists[d], d_colors[d])
            nt = Text(descs[d], font=FONT, font_size=22, weight=BOLD, color=d_colors[d]).move_to([0, -2.1, 0])
            self.play(ReplacementTransform(cur_bars, nb), ReplacementTransform(d_badge, nt), run_time=1.3)
            cur_bars, d_badge = nb, nt
            self.wait(0.75)

        fcard = formula_card("P( | ||g||₂/√d − 1 | ≥ ε ) ≤ 2·exp(−c·d·ε²)", "Độ lệch chuẩn co theo O(1/√d) — nền tảng của JL Lemma", AMBER, y=-2.95)
        self.play(FadeOut(cap1), FadeOut(d_badge), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)
