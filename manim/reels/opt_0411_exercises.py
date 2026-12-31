"""Manim 3D-neon reel (>= 3 min): Practical Exercises — Epigraph |x|, Robust Cauchy-Schwarz SOCP & 3D Cone.
Lesson: 04-11 Practical Exercises Convex Optimization Problems (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-11 ───────────────────────────────────
# Worked example: min |x1 - 2| + 2|x2 + 1| s.t. (a0 + u)^T x <= 3 for all ||u||_2 <= 0.5, a0=(1,1)
# Robust counterpart: x1 + x2 + 0.5 * sqrt(x1^2 + x2^2) <= 3
x_star = np.array([2.0, -1.0])
lhs_star = x_star[0] + x_star[1] + 0.5 * math.sqrt(x_star[0] ** 2 + x_star[1] ** 2)
assert abs(lhs_star - (1.0 + 0.5 * math.sqrt(5.0))) < 1e-9
assert lhs_star <= 3.0 and abs(lhs_star - 2.11803398875) < 1e-6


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


class OptCh04Exercises(Scene):
    def construct(self):
        stars = make_starfield(90, seed=411)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-11 · BÀI TẬP THỰC HÀNH", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Chuẩn Hóa & Tối Ưu Bền Vững", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Biến Phụ Epigraph · Cauchy-Schwarz · Nón SOCP", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt_ex(x1, x2):
            return np.array([-0.45 + x1 * 0.72, 0.35 + x2 * 0.72, 0.0])

        ax1 = Arrow(pt_ex(-2.5, 0), pt_ex(3.7, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax2 = Arrow(pt_ex(0, -3.2), pt_ex(0, 3.2), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=18, color=WHITE).next_to(ax1.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=18, color=WHITE).next_to(ax2.get_end(), RIGHT, buff=0.08)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Epigraph Linearization of |x1 - 2| + 2|x2 + 1|
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Khử trị tuyệt đối |x₁ − 2| + 2|x₂ + 1| bằng biến phụ t₁, t₂", color=MINT, size=21, y=4.08)
        card1 = badge_box([
            ("Chuẩn hóa hàm không trơn (Epigraph Reformulation):", GOLD, 21),
            ("• Đặt |x₁ − 2| ≤ t₁ và |x₂ + 1| ≤ t₂  →  4 bất đẳng thức tuyến tính.", WHITE, 20),
            ("• Hàm mục tiêu thành tuyến tính mượt:  min  t₁ + 2t₂.", CYAN, 20),
            ("• Các đường đồng mức hình thoi co dần về tâm tối ưu x* = (2, −1)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        d_xstar = Dot(pt_ex(2.0, -1.0), radius=0.11, color=GOLD)
        t_xstar = Text("x*=(2, −1)", font=SANS, font_size=17, color=GOLD).next_to(d_xstar, DOWN + RIGHT, buff=0.08)
        ex1_base = VGroup(ax1, ax2, lx1, lx2, d_xstar, t_xstar)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(ex1_base), FadeIn(card1), run_time=2.2,
        )

        rad_tr = ValueTracker(2.6)

        def make_diamond():
            c = rad_tr.get_value()
            # |x1 - 2| + 2|x2 + 1| = c -> vertices (2+c, -1), (2, -1+c/2), (2-c, -1), (2, -1-c/2)
            v1 = pt_ex(2.0 + c, -1.0)
            v2 = pt_ex(2.0, -1.0 + 0.5 * c)
            v3 = pt_ex(2.0 - c, -1.0)
            v4 = pt_ex(2.0, -1.0 - 0.5 * c)
            diam = Polygon(v1, v2, v3, v4, fill_color=MINT, fill_opacity=0.18, stroke_color=MINT, stroke_width=4.0)
            outer = Polygon(
                pt_ex(2.0 + c * 1.15, -1.0), pt_ex(2.0, -1.0 + 0.575 * c),
                pt_ex(2.0 - c * 1.15, -1.0), pt_ex(2.0, -1.0 - 0.575 * c),
                stroke_color=CYAN, stroke_width=1.8, stroke_opacity=0.45,
            )
            read = Text(
                f"t₁ + 2t₂ = {c:.2f}   ·   Co về x* = (2, −1) với f* = 0 ✓",
                font=SANS, font_size=19, color=GOLD if c < 0.15 else MINT,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(outer, diam, read)

        diam_obj = always_redraw(make_diamond)
        self.add(diam_obj)
        self.play(rad_tr.animate.set_value(0.08), run_time=14.0, rate_func=smooth)
        self.wait(3.0)
        self.play(rad_tr.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        self.play(rad_tr.animate.set_value(0.08), run_time=10.0, rate_func=smooth)
        self.wait(1.6)

        self.remove(diam_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Robust Constraint via Cauchy-Schwarz (Rotating u)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Khử vô hạn nhiễu ‖u‖₂ ≤ 0.5 bằng Cauchy-Schwarz!", color=CYAN, size=22, y=4.08)
        card2 = badge_box([
            ("Ràng buộc bền vững:  (a₀ + u)ᵀx ≤ 3   ∀‖u‖₂ ≤ 0.5,  a₀ = (1, 1)ᵀ:", GOLD, 20),
            ("• Trường hợp xấu nhất: x₁ + x₂ + 0.5‖x‖₂ ≤ 3  (ràng buộc SOCP!).", CYAN, 20),
            ("• Khi u xoay đủ 360°, các nửa mặt phẳng cắt ra miền lồi cong mượt.", WHITE, 20),
            ("• Tại x* = (2, −1): 2 − 1 + 0.5√5 ≈ 2.118 ≤ 3 → KHẢ THI ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Draw nominal line x1 + x2 = 3 and exact SOCP boundary x1 + x2 + 0.5*sqrt(x1^2+x2^2) = 3
        nom_line = DashedLine(pt_ex(-0.2, 3.2), pt_ex(3.5, -0.5), color=GOLD, stroke_width=2.6, stroke_opacity=0.65)
        t_nom = Text("Danh định: x₁+x₂=3", font=SANS, font_size=16, color=GOLD).move_to(pt_ex(2.3, 2.35))
        # Polar trace of r(phi)*(cos phi + sin phi + 0.5) = 3 -> r = 3 / (cos phi + sin phi + 0.5)
        phis = np.linspace(-0.42 * math.pi, 0.92 * math.pi, 100)
        socp_pts = []
        for ph in phis:
            denom = math.cos(ph) + math.sin(ph) + 0.5
            if denom > 0.62:
                r = 3.0 / denom
                if r <= 4.3:
                    socp_pts.append(pt_ex(r * math.cos(ph), r * math.sin(ph)))
        socp_curve = VMobject(color=CYAN, stroke_width=4.4).set_points_smoothly(socp_pts)
        glow_socp = VMobject(color=CYAN, stroke_width=10.0, stroke_opacity=0.18).set_points_smoothly(socp_pts)
        t_socp = Text("Biên SOCP bền vững", font=SANS, font_size=16, color=CYAN).move_to(pt_ex(-1.60, 1.35))
        rob_base = VGroup(nom_line, t_nom, glow_socp, socp_curve, t_socp)
        self.play(FadeIn(rob_base), run_time=1.6)

        phi_tr = ValueTracker(0.0)

        def make_u_sweep():
            ph = phi_tr.get_value()
            ux, uy = 0.5 * math.cos(ph), 0.5 * math.sin(ph)
            ax_c, ay_c = 1.0 + ux, 1.0 + uy
            # Draw line ax_c * x1 + ay_c * x2 = 3
            norm2 = ax_c * ax_c + ay_c * ay_c
            # Foot of perpendicular from origin
            fx, fy = 3.0 * ax_c / norm2, 3.0 * ay_c / norm2
            # Tangent direction (-ay_c, ax_c) / sqrt(norm2)
            inv_n = 1.0 / math.sqrt(norm2)
            tx, ty = -ay_c * inv_n, ax_c * inv_n
            p1 = pt_ex(fx - 3.2 * tx, fy - 3.2 * ty)
            p2 = pt_ex(fx + 3.2 * tx, fy + 3.2 * ty)
            cut_ln = Line(p1, p2, color=CORAL, stroke_width=3.6)
            val_at_star = ax_c * 2.0 + ay_c * (-1.0)
            read = Text(
                f"Nhiễu u=({ux:+.2f},{uy:+.2f}) · (a₀+u)ᵀx* = {val_at_star:.2f} ≤ 2.12 ≤ 3 ✓",
                font=SANS, font_size=18, color=MINT,
            ).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(cut_ln, read)

        u_sweep = always_redraw(make_u_sweep)
        self.add(u_sweep)
        self.play(phi_tr.animate.set_value(4.0 * math.pi), run_time=34.0, rate_func=linear)
        ok_lbl = Text("2.118 ≤ 3 ✓", font=SANS, font_size=17, color=MINT).next_to(pt_ex(2.0, -1.0), UP, buff=0.14)
        self.play(FadeIn(ok_lbl), run_time=0.8)
        self.wait(3.8)

        self.remove(u_sweep)
        self.play(FadeOut(Group(cap2, card2, rob_base, ex1_base, ok_lbl)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~39s): Sensitivity (Shadow Price) & Markowitz Pareto Frontier
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Độ nhạy −λ* (Bài 3) & Biên Hiệu Quả Pareto (Bài 6)", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Kết nối Bài tập 3 (Đối ngẫu) & Bài tập 6 (Đa mục tiêu):", GOLD, 21),
            ("• Độ nhạy vế phải b:  ∇_b f*(b) = −λ*  (giá bóng tài nguyên!).", CYAN, 20),
            ("• Danh mục Markowitz:  min xᵀΣx  s.t.  μᵀx ≥ r  (quét r → biên Pareto).", MINT, 20),
            ("• Không có điểm nào tốt hơn đồng thời cả Rủi ro lẫn Lợi suất!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt_par(risk, ret):
            return np.array([-2.15 + risk * 1.45, -1.55 + ret * 1.35, 0.0])

        ax_px = Arrow(pt_par(0, 0), pt_par(3.0, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax_py = Arrow(pt_par(0, 0), pt_par(0, 2.9), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        lpx = Text("Rủi ro σ", font=SANS, font_size=17, color=WHITE).next_to(ax_px.get_end(), DOWN + LEFT, buff=0.06)
        lpy = Text("Lợi suất r", font=SANS, font_size=17, color=WHITE).next_to(ax_py.get_end(), RIGHT, buff=0.08)

        # Efficient frontier: risk = 0.55 + 0.42 * (ret - 0.6)^2 for ret in [0.6, 2.65]
        rs_f = np.linspace(0.6, 2.65, 90)
        pts_ef = [pt_par(0.55 + 0.42 * (r - 0.6) ** 2, r) for r in rs_f]
        ef_curve = VMobject(color=MINT, stroke_width=4.6).set_points_smoothly(pts_ef)
        glow_ef = VMobject(color=MINT, stroke_width=11.0, stroke_opacity=0.18).set_points_smoothly(pts_ef)
        t_ef = Text("Biên Hiệu Quả Pareto", font=SANS, font_size=18, color=MINT).move_to(pt_par(1.75, 2.55))
        par_base = VGroup(ax_px, ax_py, lpx, lpy, glow_ef, ef_curve, t_ef)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(par_base), run_time=1.6)

        r_tr = ValueTracker(0.75)

        def make_pareto_probe():
            r = r_tr.get_value()
            sig = 0.55 + 0.42 * (r - 0.6) ** 2
            p = pt_par(sig, r)
            # Tangent slope dr/dsig = 1 / (0.84*(r - 0.6)) -> visualize shadow price vector
            d_r = Dot(p, radius=0.12, color=GOLD)
            ring = Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to(p)
            hline = DashedLine(pt_par(0, r), p, color=CYAN, stroke_width=2.4)
            lam = 0.84 * (r - 0.6)
            read = Text(
                f"Mục tiêu r = {r:.2f}  ·  Rủi ro min σ = {sig:.2f}  ·  Giá bóng λ* = {lam:.2f}",
                font=SANS, font_size=18, color=GOLD,
            ).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(hline, d_r, ring, read)

        par_probe = always_redraw(make_pareto_probe)
        self.add(par_probe)
        self.play(r_tr.animate.set_value(2.55), run_time=14.0, rate_func=smooth)
        self.wait(2.5)
        self.play(r_tr.animate.set_value(1.10), run_time=9.5, rate_func=smooth)
        self.play(r_tr.animate.set_value(2.25), run_time=9.0, rate_func=smooth)
        self.wait(1.2)

        self.remove(par_probe)
        self.play(FadeOut(Group(cap3, card3, par_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon Second-Order Cone (SOCP Ice-Cream Cone)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Hình học 3D: Nón bậc hai (SOCP) ‖u‖₂ ≤ t", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Bài tập 8 · Tối ưu hóa Nón bậc hai (Second-Order Cone):", GOLD, 21),
            ("• Nón chuẩn K = {(u, t) : ‖u‖₂ ≤ t} — hình phễu lồi tự đối ngẫu!", CYAN, 20),
            ("• Ràng buộc bền vững 0.5‖x‖₂ ≤ 3 − x₁ − x₂ là một lát cắt SOCP.", MINT, 20),
            ("• Giải siêu nhanh bằng phương pháp điểm trong trong thời gian đa thức!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        th_c = np.linspace(0, 2 * math.pi, 48, endpoint=False)
        cone_rings = [
            np.column_stack([r * np.cos(th_c), r * np.sin(th_c), np.full_like(th_c, r * 1.15 - 1.35)])
            for r in (0.55, 1.15, 1.75)
        ]
        # 4 meridian rays from apex (0, 0, -1.35) to top ring
        rays_3d = [
            np.array([[0.0, 0.0, -1.35], [1.75 * math.cos(a), 1.75 * math.sin(a), 1.75 * 1.15 - 1.35]])
            for a in (0.0, math.pi / 2.0, math.pi, 1.5 * math.pi)
        ]
        # Feasible interior point representing x*=(2,-1) inside cone
        pt_in_3d = np.array([0.75, -0.35, 0.35])

        az_tr = ValueTracker(0.3)

        def make_3d_cone():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for arr, col in zip(cone_rings, (MINT, CYAN, LAVENDER)):
                rot = arr @ R.T
                pts = [np.array([p[0] * 1.12, 0.35 + p[1] * 1.12, 0.0]) for p in rot]
                pts.append(pts[0])
                g.add(VMobject(color=col, stroke_width=4.0).set_points_smoothly(pts))
            for arr in rays_3d:
                rot = arr @ R.T
                p0 = np.array([rot[0, 0] * 1.12, 0.35 + rot[0, 1] * 1.12, 0.0])
                p1 = np.array([rot[1, 0] * 1.12, 0.35 + rot[1, 1] * 1.12, 0.0])
                g.add(Line(p0, p1, color=TEAL, stroke_width=2.8, stroke_opacity=0.80))
            pi = pt_in_3d @ R.T
            pi2 = np.array([pi[0] * 1.12, 0.35 + pi[1] * 1.12, 0.0])
            g.add(Dot(pi2, radius=0.13, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.6).move_to(pi2))
            return g

        c3d_obj = always_redraw(make_3d_cone)
        self.add(c3d_obj)
        self.play(az_tr.animate.set_value(0.3 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.2)
        self.remove(c3d_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Quy trình 4 bước Giải Bài Tập Chương 04", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("• 1. Chuẩn hóa:     max → min,  |x|, max_k → biến phụ epigraph t.", CYAN, 20),
            ("• 2. Điều kiện KKT: Kiểm định tính lồi & tập ràng buộc tích cực.", GOLD, 20),
            ("• 3. Độ nhạy:       ∇_b f*(b) = −λ*  (định giá tài nguyên biên).", MINT, 20),
            ("• 4. Bền vững:      Cauchy-Schwarz biến bất định ‖u‖₂ ≤ ρ → SOCP.", LAVENDER, 20),
            ("• Bài học 04-11 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
