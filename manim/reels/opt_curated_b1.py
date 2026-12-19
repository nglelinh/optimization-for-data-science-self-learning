"""Curated Batch 1: 4 high-craft, motion-first 9:16 Manim reels for Optimization.
NO chapter/lesson numbers on screen. Unicode Text only (no LaTeX/MathTex).
Clean bottom safe-zone y in [-8.0, -5.0]. Ambient piano-pad audio muxed post-render.
"""
import math
import numpy as np
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24
config.background_color = "#070a12"

FONT = "DejaVu Sans"
CYAN = "#38bdf8"
BLUE = "#60a5fa"
TEAL = "#2dd4bf"
AMBER = "#fbbf24"
CORAL = "#fb7185"
VIOLET = "#a78bfa"
LIME = "#4ade80"
WHITE_SOFT = "#f1f5f9"
MUTED = "#94a3b8"
PANEL = "#0f172a"
BORDER = "#1e293b"


def add_backdrop(scene, seed=7):
    rng = np.random.default_rng(seed)
    stars = VGroup()
    for _ in range(42):
        x = rng.uniform(-4.3, 4.3)
        y = rng.uniform(-7.6, 7.6)
        r = rng.uniform(0.015, 0.042)
        op = rng.uniform(0.18, 0.55)
        col = rng.choice([CYAN, VIOLET, WHITE_SOFT])
        stars.add(Dot([x, y, 0], radius=r, color=col, fill_opacity=op, stroke_width=0))
    scene.add(stars)


def header_block(title_str, subtitle_str, accent=CYAN):
    t = Text(title_str, font=FONT, font_size=34, weight=BOLD, color=WHITE_SOFT)
    if t.width > 7.8:
        t.scale_to_fit_width(7.8)
    s = Text(subtitle_str, font=FONT, font_size=22, color=accent)
    if s.width > 7.6:
        s.scale_to_fit_width(7.6)
    bar = Line(LEFT * 1.4, RIGHT * 1.4, color=accent, stroke_width=4)
    grp = VGroup(t, bar, s).arrange(DOWN, buff=0.16)
    grp.move_to([0, 6.25, 0])
    return grp


def caption_pill(text_str, accent=CYAN, y=-3.95):
    txt = Text(text_str, font=FONT, font_size=22, color=WHITE_SOFT)
    if txt.width > 7.2:
        txt.scale_to_fit_width(7.2)
    box = RoundedRectangle(
        width=max(txt.width + 0.7, 3.8),
        height=txt.height + 0.36,
        corner_radius=0.18,
        fill_color=PANEL,
        fill_opacity=0.88,
        stroke_color=accent,
        stroke_width=2.0,
    )
    box.move_to([0, y, 0])
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def formula_card(line1, line2="", accent=AMBER, y=-2.55):
    t1 = Text(line1, font=FONT, font_size=26, weight=BOLD, color=accent)
    if t1.width > 7.2:
        t1.scale_to_fit_width(7.2)
    items = [t1]
    if line2:
        t2 = Text(line2, font=FONT, font_size=20, color=WHITE_SOFT)
        if t2.width > 7.2:
            t2.scale_to_fit_width(7.2)
        items.append(t2)
    content = VGroup(*items).arrange(DOWN, buff=0.14)
    bg = RoundedRectangle(
        width=7.8,
        height=content.height + 0.44,
        corner_radius=0.22,
        fill_color="#0b1222",
        fill_opacity=0.92,
        stroke_color=accent,
        stroke_width=2.2,
    )
    bg.move_to([0, y, 0])
    content.move_to(bg.get_center())
    return VGroup(bg, content)


class Opt1106LagrangeDuality(Scene):
    """Supporting hyperplane on epigraph set G = {(u, t)} showing g(lambda) <= p*."""
    def construct(self):
        add_backdrop(self, seed=11)
        hdr = header_block("Trực quan Đối ngẫu Lagrange", "Siêu phẳng đỡ & khe hở đối ngẫu", CYAN)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        # Axes in center stage: u in [-2, 3], t in [-1, 4.5]
        ax = Axes(
            x_range=[-2.0, 2.8, 1],
            y_range=[-0.8, 4.2, 1],
            x_length=6.8,
            y_length=5.8,
            axis_config={"color": "#475569", "stroke_width": 2.2, "include_tip": True},
        ).move_to([0, 1.35, 0])
        u_lbl = Text("u = h(x)", font=FONT, font_size=19, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.18).align_to(ax.x_axis, RIGHT)
        t_lbl = Text("t = f(x)", font=FONT, font_size=19, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.15).align_to(ax.y_axis, UP)

        # Lower boundary of convex set G: t = (u - 0.6)^2 + 0.7  (at u=0 -> p*=1.06)
        # Wait: let p(u) = 0.45*(u - 0.9)^2 + 0.9 -> p(0) = 0.45*0.81 + 0.9 = 1.2645
        def boundary(u):
            return 0.42 * (u - 1.1) ** 2 + 0.85

        p_star = boundary(0.0)
        assert abs(p_star - (0.42 * 1.21 + 0.85)) < 1e-9

        curve = ax.plot(boundary, x_range=[-1.6, 2.5], color=TEAL, stroke_width=4.0)
        # Shaded region above curve representing G
        region = ax.get_area(curve, x_range=[-1.6, 2.5], color=TEAL, opacity=0.14)
        # Overwrite upper fill cleanly via polygon
        pts_c = [ax.c2p(u, boundary(u)) for u in np.linspace(-1.6, 2.5, 60)]
        pts_top = [ax.c2p(2.5, 4.1), ax.c2p(-1.6, 4.1)]
        region = Polygon(*(pts_c + pts_top), stroke_width=0, fill_color=TEAL, fill_opacity=0.16)

        g_label = Text("Tập G = {(h(x), f(x))}", font=FONT, font_size=20, color=TEAL).move_to(ax.c2p(1.0, 2.95))
        p_dot = Dot(ax.c2p(0, p_star), radius=0.11, color=AMBER)
        p_lbl = Text("p* (tại u = 0)", font=FONT, font_size=19, color=AMBER).next_to(p_dot, UR, buff=0.12)

        cap1 = caption_pill("Mọi điểm khả thi nằm bên trái trục tung (u ≤ 0)", TEAL)
        self.play(Create(ax), FadeIn(u_lbl), FadeIn(t_lbl), run_time=0.9)
        self.play(FadeIn(region), Create(curve), FadeIn(g_label), run_time=1.1)
        self.play(FadeIn(p_dot, scale=1.4), FadeIn(p_lbl), FadeIn(cap1), run_time=0.8)
        self.wait(0.8)

        # ValueTracker for dual multiplier lam >= 0: line t + lam*u = g(lam)
        # Minimum of boundary(u) + lam*u occurs at 0.84*(u - 1.1) + lam = 0 => u_opt = 1.1 - lam/0.84
        lam_t = ValueTracker(0.05)

        def tangent_line():
            lam = lam_t.get_value()
            u_opt = 1.1 - lam / 0.84
            g_val = boundary(u_opt) + lam * u_opt
            return ax.plot(lambda u: g_val - lam * u, x_range=[-1.7, 2.55], color=CORAL, stroke_width=3.6)

        def dual_dot():
            lam = lam_t.get_value()
            u_opt = 1.1 - lam / 0.84
            g_val = boundary(u_opt) + lam * u_opt
            return Dot(ax.c2p(0, g_val), radius=0.10, color=CORAL)

        def gap_line():
            lam = lam_t.get_value()
            u_opt = 1.1 - lam / 0.84
            g_val = boundary(u_opt) + lam * u_opt
            return Line(ax.c2p(0, g_val), ax.c2p(0, p_star), color=AMBER, stroke_width=5.0)

        def touch_dot():
            lam = lam_t.get_value()
            u_opt = 1.1 - lam / 0.84
            return Dot(ax.c2p(u_opt, boundary(u_opt)), radius=0.09, color=WHITE_SOFT)

        def info_txt():
            lam = lam_t.get_value()
            u_opt = 1.1 - lam / 0.84
            g_val = boundary(u_opt) + lam * u_opt
            s = f"λ = {lam:.2f}   |   g(λ) = {g_val:.2f}   |   p* = {p_star:.2f}"
            return Text(s, font=FONT, font_size=21, weight=BOLD, color=WHITE_SOFT).move_to([0, -2.15, 0])

        tline = always_redraw(tangent_line)
        ddot = always_redraw(dual_dot)
        gline = always_redraw(gap_line)
        tdot = always_redraw(touch_dot)
        itxt = always_redraw(info_txt)

        cap2 = caption_pill("Tăng λ → siêu phẳng nghiêng đẩy g(λ) chạm sát p*", CORAL)
        self.play(FadeOut(cap1), FadeIn(cap2), Create(tline), FadeIn(ddot), FadeIn(tdot), FadeIn(gline), FadeIn(itxt), run_time=0.9)

        # Sweep lambda up past optimal (optimal lam* = 0.84 * 1.1 = 0.924)
        self.play(lam_t.animate.set_value(0.924), run_time=3.2, rate_func=smooth)
        self.wait(0.8)
        cap3 = caption_pill("Tại λ* = 0.92: g(λ*) = p* — Đối ngẫu mạnh!", AMBER)
        self.play(FadeOut(cap2), FadeIn(cap3), Flash(ax.c2p(0, p_star), color=AMBER, flash_radius=0.55), run_time=0.9)
        self.wait(1.0)

        # Overshoot slightly then come back to lam*
        self.play(lam_t.animate.set_value(1.55), run_time=1.8, rate_func=smooth)
        self.wait(0.4)
        self.play(lam_t.animate.set_value(0.924), run_time=1.6, rate_func=smooth)

        fcard = formula_card("g(λ) = inf (f(x) + λ·h(x)) ≤ p*", "Siêu phẳng đỡ cực đại cho đối ngẫu mạnh khi có Slater", AMBER, y=-2.95)
        self.play(FadeOut(cap3), FadeOut(itxt), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt1204SVMMargin(Scene):
    """Max-margin hyperplane separating 2 classes with active KKT support vectors glowing."""
    def construct(self):
        add_backdrop(self, seed=12)
        hdr = header_block("Hình học SVM & Điều kiện KKT", "Vector hỗ trợ & lề cực đại", VIOLET)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        ax = Axes(
            x_range=[-3.2, 3.2, 1],
            y_range=[-3.0, 3.0, 1],
            x_length=6.6,
            y_length=6.2,
            axis_config={"color": "#334155", "stroke_width": 1.8},
        ).move_to([0, 1.25, 0])

        # Class +1 (CYAN) above y = x + 1, Class -1 (CORAL) below y = x - 1
        pos_pts = [(-1.8, 0.2), (-1.2, 1.5), (-0.6, 2.0), (0.3, 1.3), (1.1, 2.2), (0.0, 2.4)]
        neg_pts = [(-1.3, -2.3), (-0.4, -1.4), (0.8, -0.2), (1.8, -0.6), (2.1, -1.8), (0.5, -2.2)]
        # Support vectors on y = x + 1 and y = x - 1
        sv_pos = [(-1.8, 0.2), (0.3, 1.3)]  # wait: check y - x: 0.2 - (-1.8) = 2; 1.3 - 0.3 = 1
        sv_pos = [(-1.1, -0.1), (0.6, 1.6)]  # exact y - x = +1
        sv_neg = [(-0.2, -1.2), (1.4, 0.4)]  # exact y - x = -1
        pos_pts_other = [(-1.6, 1.2), (-0.7, 1.9), (0.1, 2.3), (1.3, 2.5)]
        neg_pts_other = [(-0.8, -2.4), (0.6, -1.9), (1.7, -1.3), (2.2, -0.4)]

        pos_dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.10, color=CYAN) for x, y in pos_pts_other])
        neg_dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.10, color=CORAL) for x, y in neg_pts_other])
        svp_dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.12, color=CYAN) for x, y in sv_pos])
        svn_dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.12, color=CORAL) for x, y in sv_neg])

        self.play(Create(ax), FadeIn(pos_dots), FadeIn(neg_dots), FadeIn(svp_dots), FadeIn(svn_dots), run_time=1.0)

        # Animate sweeping candidate hyperplane angle until optimal y = x
        ang = ValueTracker(0.45)

        def sep_line():
            m = math.tan(math.pi / 4 + ang.get_value())
            xlim = min(2.8, 2.55 / max(abs(m), 0.1))
            return ax.plot(lambda x: m * x, x_range=[-xlim, xlim], color=WHITE_SOFT, stroke_width=3.6)

        line_m = always_redraw(sep_line)
        cap1 = caption_pill("Nhiều siêu phẳng phân tách được 2 lớp dữ liệu", CYAN)
        self.play(Create(line_m), FadeIn(cap1), run_time=0.8)
        self.play(ang.animate.set_value(-0.35), run_time=1.6, rate_func=smooth)
        self.play(ang.animate.set_value(0.0), run_time=1.6, rate_func=smooth)

        # Draw margin lines y = x + 1 and y = x - 1
        m_pos = ax.plot(lambda x: x + 1, x_range=[-3.0, 2.0], color=CYAN, stroke_width=2.4)
        m_neg = ax.plot(lambda x: x - 1, x_range=[-2.0, 3.0], color=CORAL, stroke_width=2.4)
        margin_band = Polygon(
            ax.c2p(-3.0, -2.0), ax.c2p(2.0, 3.0), ax.c2p(3.0, 2.0), ax.c2p(-2.0, -3.0),
            fill_color=VIOLET, fill_opacity=0.14, stroke_width=0
        )
        m_arrow = DoubleArrow(ax.c2p(-0.5, 0.5), ax.c2p(0.5, -0.5), buff=0, color=AMBER, stroke_width=3.4)
        m_lbl = Text("Lề = 2 / ||w||", font=FONT, font_size=20, weight=BOLD, color=AMBER).next_to(m_arrow, UL, buff=0.08)

        cap2 = caption_pill("Bù yếu KKT: αᵢ · [yᵢ(wᵀxᵢ + b) − 1] = 0", VIOLET)
        self.play(FadeOut(cap1), FadeIn(cap2), FadeIn(margin_band), Create(m_pos), Create(m_neg), run_time=1.1)
        self.play(GrowArrow(m_arrow), FadeIn(m_lbl), run_time=0.8)

        # Highlight support vectors with glowing rings
        rings = VGroup(*[
            Circle(radius=0.26, color=AMBER, stroke_width=3.2).move_to(d.get_center())
            for d in list(svp_dots) + list(svn_dots)
        ])
        cap3 = caption_pill("Điểm ngoài lề: αᵢ = 0 | Vector hỗ trợ trên lề: αᵢ > 0", AMBER)
        self.play(
            FadeOut(cap2), FadeIn(cap3),
            pos_dots.animate.set_opacity(0.35),
            neg_dots.animate.set_opacity(0.35),
            Create(rings),
            run_time=1.2,
        )
        self.wait(1.0)

        fcard = formula_card("w* = Σ αᵢ yᵢ xᵢ  (chỉ cộng vector hỗ trợ)", "Đa số dữ liệu bị loại nhờ điều kiện bù yếu KKT", AMBER, y=-2.95)
        self.play(FadeOut(cap3), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt1401NewtonAffine(Scene):
    """Compare GD (zigzag, perpendicular to contours) vs Newton (straight to center via affine scaling)."""
    def construct(self):
        add_backdrop(self, seed=14)
        hdr = header_block("Newton có đi vuông góc?", "Bất biến affine & biến dạng đường đồng mức", TEAL)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        ax = Axes(
            x_range=[-3.4, 3.4, 1],
            y_range=[-2.8, 2.8, 1],
            x_length=6.8,
            y_length=5.6,
            axis_config={"color": "#334155", "stroke_width": 1.8},
        ).move_to([0, 1.35, 0])

        # Elongated quadratic f(x, y) = x^2 + 9 y^2 (condition number 9)
        def make_contours(scale_y=1.0):
            grps = VGroup()
            for c, op in [(1.0, 0.28), (3.0, 0.36), (6.0, 0.45), (10.0, 0.55)]:
                a = math.sqrt(c)
                b = math.sqrt(c / 9.0) * scale_y
                el = Ellipse(
                    width=2 * a * (6.8 / 6.8),
                    height=2 * b * (5.6 / 5.6),
                    color=BLUE,
                    stroke_width=2.2,
                    stroke_opacity=op,
                ).move_to(ax.c2p(0, 0))
                grps.add(el)
            return grps

        # Better: use parametric curve in ax coordinates so scale matches axes strictly
        def ellipse_curve(c, sy=1.0, op=0.45):
            a = math.sqrt(c)
            b = math.sqrt(c / 9.0) * sy
            pts = [ax.c2p(a * math.cos(th), b * math.sin(th)) for th in np.linspace(0, TAU, 80)]
            return VMobject(color=BLUE, stroke_width=2.2, stroke_opacity=op).set_points_as_corners(pts)

        contours = VGroup(*[ellipse_curve(c, 1.0, op) for c, op in [(1.0, 0.35), (3.5, 0.45), (7.5, 0.55), (12.0, 0.65)]])
        center_dot = Dot(ax.c2p(0, 0), radius=0.10, color=AMBER)
        x0 = np.array([2.6, 0.72])
        x0_dot = Dot(ax.c2p(x0[0], x0[1]), radius=0.11, color=WHITE_SOFT)
        x0_lbl = Text("x₀", font=FONT, font_size=21, color=WHITE_SOFT).next_to(x0_dot, UR, buff=0.1)

        self.play(Create(ax), FadeIn(contours), FadeIn(center_dot), FadeIn(x0_dot), FadeIn(x0_lbl), run_time=1.0)

        # GD path (zigzagging perpendicular to contours) with step t = 0.098
        gd_pts = [x0.copy()]
        cur = x0.copy()
        t_step = 0.098
        for _ in range(9):
            g = np.array([2 * cur[0], 18 * cur[1]])
            cur = cur - t_step * g
            gd_pts.append(cur.copy())

        gd_path = VMobject(color=CORAL, stroke_width=3.4)
        gd_path.set_points_as_corners([ax.c2p(p[0], p[1]) for p in gd_pts])
        gd_tag = Text("GD: vuông góc (zigzag)", font=FONT, font_size=19, color=CORAL).move_to([-2.0, 4.45, 0])

        cap1 = caption_pill("Gradient (−∇f) luôn vuông góc nhưng dao động hình zigzag", CORAL)
        self.play(FadeIn(cap1), FadeIn(gd_tag), Create(gd_path), run_time=2.0)
        self.wait(0.6)

        # Newton direct arrow straight to (0,0)!
        nt_arrow = Arrow(ax.c2p(x0[0], x0[1]), ax.c2p(0, 0), buff=0.06, color=LIME, stroke_width=4.6)
        nt_tag = Text("Newton: thẳng tâm!", font=FONT, font_size=19, weight=BOLD, color=LIME).move_to([2.05, 4.45, 0])
        cap2 = caption_pill("Hướng Newton KHÔNG vuông góc với elip — nó nhìn thấy độ cong!", LIME)
        self.play(FadeOut(cap1), FadeIn(cap2), FadeIn(nt_tag), GrowArrow(nt_arrow), run_time=1.2)
        self.wait(0.9)

        # Morph ellipses into circles (sy: 1 -> 3) showing affine invariance!
        sy_t = ValueTracker(1.0)
        def morphed_contours():
            sy = sy_t.get_value()
            return VGroup(*[ellipse_curve(c, sy, op) for c, op in [(1.0, 0.35), (3.5, 0.45), (7.5, 0.55)]])

        c_anim = always_redraw(morphed_contours)
        cap3 = caption_pill("Đổi biến chuẩn hóa Hessian → elip hóa tròn, bước Newton thẳng tắp!", TEAL)
        self.play(
            FadeOut(cap2), FadeIn(cap3),
            FadeOut(gd_path), FadeOut(gd_tag),
            ReplacementTransform(contours, c_anim),
            run_time=0.8,
        )
        self.play(sy_t.animate.set_value(2.6), run_time=2.2, rate_func=smooth)
        self.wait(0.8)

        fcard = formula_card("Δx_nt = −[∇²f(x)]⁻¹ · ∇f(x)", "Đổi tọa độ theo H^(1/2) → Newton chính là GD trên đường tròn", AMBER, y=-2.95)
        self.play(FadeOut(cap3), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)


class Opt1503PerturbedKKT(Scene):
    """Hyperbola -u·h(x) = 1/t squeezing smoothly into the L-shaped KKT corner as t -> inf."""
    def construct(self):
        add_backdrop(self, seed=15)
        hdr = header_block("Điều kiện KKT Nhiễu", "Đường cong hypebol ép sát góc vuông L", AMBER)
        self.play(FadeIn(hdr, shift=DOWN * 0.25), run_time=0.8)

        # Plot s = -h(x) >= 0 on x-axis, u >= 0 on y-axis
        ax = Axes(
            x_range=[0, 2.2, 0.5],
            y_range=[0, 2.4, 0.5],
            x_length=6.4,
            y_length=5.6,
            axis_config={"color": "#475569", "stroke_width": 2.4, "include_tip": True},
        ).move_to([0, 1.35, 0])
        xl = Text("−h(x) ≥ 0", font=FONT, font_size=20, color=MUTED).next_to(ax.x_axis, DOWN, buff=0.18).align_to(ax.x_axis, RIGHT)
        yl = Text("u ≥ 0", font=FONT, font_size=20, color=MUTED).next_to(ax.y_axis, LEFT, buff=0.14).align_to(ax.y_axis, UP)

        # Original KKT L-corner highlighted in LIME
        l_vert = Line(ax.c2p(0, 0), ax.c2p(0, 2.3), color=LIME, stroke_width=5.5)
        l_horiz = Line(ax.c2p(0, 0), ax.c2p(2.1, 0), color=LIME, stroke_width=5.5)
        l_lbl = Text("KKT gốc: u·h(x) = 0", font=FONT, font_size=20, weight=BOLD, color=LIME).move_to(ax.c2p(1.15, 0.22))

        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.9)
        self.play(Create(l_vert), Create(l_horiz), FadeIn(l_lbl), run_time=0.9)

        # Worked example from lesson: min 0.5(x-2)^2 s.t. x - 1 <= 0
        # s = 1 - x > 0, u = 2 - x = 1 + s, so u*s = 1/t => s^2 + s - 1/t = 0
        t_val = ValueTracker(0.8)

        def hyp_curve():
            t = t_val.get_value()
            c = 1.0 / t
            x_min = max(0.05, c / 2.3)
            return ax.plot(lambda s: c / s, x_range=[x_min, 2.1], color=CYAN, stroke_width=4.0)

        def path_dot():
            t = t_val.get_value()
            s = (-1.0 + math.sqrt(1.0 + 4.0 / t)) / 2.0
            u = 1.0 + s
            return Dot(ax.c2p(s, u), radius=0.13, color=AMBER)

        def stat_text():
            t = t_val.get_value()
            s = (-1.0 + math.sqrt(1.0 + 4.0 / t)) / 2.0
            u = 1.0 + s
            return Text(
                f"t = {t:5.1f}   |   −u·h(x) = {1.0/t:.3f}   |   (s, u) = ({s:.2f}, {u:.2f})",
                font=FONT, font_size=19, weight=BOLD, color=WHITE_SOFT
            ).move_to([0, -2.15, 0])

        # Exact reference curve u = 1 + s (stationarity)
        stat_line = ax.plot(lambda s: 1.0 + s, x_range=[0, 1.35], color=VIOLET, stroke_width=2.6)
        stat_lbl = Text("u = 1 + s", font=FONT, font_size=18, color=VIOLET).move_to(ax.c2p(1.25, 2.05))
        kkt_sol = Dot(ax.c2p(0, 1.0), radius=0.11, color=LIME)
        kkt_lbl = Text("Nghiệm (0, 1)", font=FONT, font_size=18, color=LIME).next_to(kkt_sol, RIGHT, buff=0.18).shift(DOWN * 0.25)

        hc = always_redraw(hyp_curve)
        pd = always_redraw(path_dot)
        st = always_redraw(stat_text)

        cap1 = caption_pill("Hàm chắn log làm tròn góc vuông L thành đường hypebol mượt", CYAN)
        self.play(Create(stat_line), FadeIn(stat_lbl), FadeIn(kkt_sol), FadeIn(kkt_lbl), Create(hc), FadeIn(pd), FadeIn(st), FadeIn(cap1), run_time=1.2)
        self.wait(0.6)

        cap2 = caption_pill("Tăng t → đường hypebol ép sát trục, (s, u) trượt về (0, 1)!", AMBER)
        self.play(FadeOut(cap1), FadeIn(cap2), t_val.animate.set_value(20.0), run_time=4.0, rate_func=smooth)
        self.play(t_val.animate.set_value(100.0), run_time=1.8, rate_func=smooth)
        self.play(Flash(ax.c2p(0, 1.0), color=LIME, flash_radius=0.5), run_time=0.8)

        fcard = formula_card("−uᵢ·hᵢ(x) = 1/t   →   0   khi  t → +∞", "Khoảng cách dưới tối ưu:  f(x*(t)) − f* ≤ m / t", AMBER, y=-2.95)
        self.play(FadeOut(cap2), FadeOut(st), FadeIn(fcard, shift=UP * 0.2), run_time=0.9)
        self.wait(2.2)
