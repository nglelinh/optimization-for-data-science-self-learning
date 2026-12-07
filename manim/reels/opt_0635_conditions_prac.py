"""Manim 3D-neon reel (>= 3 min): Chapter 06-03-05 Conditions & Practicalities.
Lesson: 06-03-05 Look at the conditions and practicalities.
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03-05 ──────────────────────────────
# X = diag(2, 0.5) -> X^T X = diag(4, 0.25)
L_0 = 4.0
m_0 = 0.25
kappa_0 = L_0 / m_0
assert kappa_0 == 16.0

# Ridge regularization lambda = 0.75
lam = 0.75
L_reg = L_0 + lam
m_reg = m_0 + lam
kappa_reg = L_reg / m_reg
assert abs(L_reg - 4.75) < 1e-12
assert abs(m_reg - 1.0) < 1e-12
assert abs(kappa_reg - 4.75) < 1e-12

# Stopping criterion: ||grad f|| <= 0.02 -> f(beta) - f* <= (0.02^2)/(2*1.0) = 0.0002
g_tol = 0.02
err_cert = (g_tol ** 2) / (2.0 * m_reg)
assert abs(err_cert - 0.0002) < 1e-12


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


class OptConditionsPrac(Scene):
    def construct(self):
        stars = make_starfield(90, seed=635)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-03-05", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Điều Kiện & Tính Thực Tiễn", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("L, m từ SVD · Ridge cứu p > n · Tiêu chí dừng", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Điều kiện kẹp bậc hai  mI ⪯ ∇²f(x) ⪯ LI
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Độ cong kẹp giữa hai parabol: m = 0.25 ≤ f'' ≤ L = 4.0", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Bình phương tối thiểu  f(β) = ½‖y − Xβ‖₂²,  X = diag(2, 0.5):", GOLD, 20),
            ("• Hessian hằng số:  ∇²f(β) = XᵀX = diag(4, 0.25).", WHITE, 20),
            ("• L = σ²_max(X) = 4.0  (chặn trên),   m = σ²_min(X) = 0.25  (chặn dưới).", CYAN, 20),
            ("• Đường cong f luôn nằm kẹp giữa hai parabol m và L.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([x * 1.45, -0.75 + y * 0.42, 0.0])

        ax1_x = Arrow(pt1(-1.85, 0), pt1(1.85, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -0.3), pt1(0, 6.2), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        xs = np.linspace(-1.6, 1.6, 65)
        upper_curve = VMobject(color=CORAL, stroke_width=2.8, stroke_opacity=0.85).set_points_smoothly(
            [pt1(x, 0.5 * 4.0 * x * x) for x in xs]
        )
        mid_curve = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(
            [pt1(x, 0.5 * 1.6 * x * x) for x in xs]
        )
        lower_curve = VMobject(color=MINT, stroke_width=2.8, stroke_opacity=0.85).set_points_smoothly(
            [pt1(x, 0.5 * 0.25 * x * x) for x in xs]
        )
        lbl_u = Text("L=4.0", font=SANS, font_size=17, color=CORAL).move_to(pt1(1.25, 5.2))
        lbl_m = Text("m=0.25", font=SANS, font_size=17, color=MINT).move_to(pt1(1.42, 0.65))
        base1 = VGroup(ax1_x, ax1_y, upper_curve, mid_curve, lower_curve, lbl_u, lbl_m)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        x_tr = ValueTracker(-1.4)

        def make_sandwich():
            xv = x_tr.get_value()
            yu = 0.5 * 4.0 * xv * xv
            ym = 0.5 * 1.6 * xv * xv
            yl = 0.5 * 0.25 * xv * xv
            vbar = Line(pt1(xv, yl), pt1(xv, yu), color=GOLD, stroke_width=3.0)
            du = Dot(pt1(xv, yu), radius=0.085, color=CORAL)
            dm = Dot(pt1(xv, ym), radius=0.095, color=CYAN)
            dl = Dot(pt1(xv, yl), radius=0.085, color=MINT)
            read = fit_readout(f"x={xv:+.2f}  ·  Cận dưới={yl:.2f} ≤ f={ym:.2f} ≤ Cận trên={yu:.2f}", GOLD)
            return VGroup(vbar, du, dm, dl, read)

        sw_obj = always_redraw(make_sandwich)
        self.add(sw_obj)
        self.play(x_tr.animate.set_value(1.4), run_time=15.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(-1.0), run_time=11.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(0.0), run_time=7.0, rate_func=smooth)
        self.wait(1.8)
        self.remove(sw_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Ridge λ = 0.75 làm tròn đồng mức & giảm κ từ 16 → 4.75
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Thêm Ridge λ = 0.75 · Giảm κ từ 16 xuống 4.75 (>3.3×)", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Khi p > n, m = 0 (mất lồi mạnh) — cộng Ridge ½λ‖β‖₂² để cứu:", GOLD, 20),
            ("• λ = 0:   XᵀX = diag(4, 0.25)  ⇒  κ = 4 / 0.25 = 16.", CORAL, 20),
            ("• λ = 0.75:  XᵀX + 0.75I = diag(4.75, 1.0)  ⇒  κ_new = 4.75!", MINT, 20),
            ("• Đường đồng mức hết dẹt, Gradient Descent hội tụ nhanh hơn.", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        lam_tr = ValueTracker(0.0)
        th_e = np.linspace(0, 2 * math.pi, 72)

        def make_ridge_morph():
            lv = lam_tr.get_value()
            L_cur = 4.0 + lv
            m_cur = 0.25 + lv
            kap = L_cur / m_cur
            col = ManimColor(interpolate_color(ManimColor(CORAL), ManimColor(MINT), lv / 0.75))
            g = VGroup()
            for c_r in (0.7, 1.35, 2.0):
                rx = c_r / math.sqrt(L_cur) * 1.65
                ry = c_r / math.sqrt(m_cur) * 1.15
                pts = [np.array([rx * math.cos(t), 0.40 + ry * math.sin(t), 0.0]) for t in th_e]
                g.add(VMobject(color=col, stroke_width=3.0, stroke_opacity=0.82).set_points_smoothly(pts))
            # GD path from (1.8, 1.6) scaled
            bx, by = 1.55, 1.55
            step = 1.0 / L_cur
            path_pts = [np.array([bx, 0.40 + by, 0.0])]
            for _ in range(7):
                bx = bx * (1.0 - step * L_cur)
                by = by * (1.0 - step * m_cur)
                path_pts.append(np.array([bx, 0.40 + by, 0.0]))
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(path_pts))
            g.add(Dot([0, 0.40, 0], radius=0.095, color=GOLD))
            g.add(fit_readout(f"λ = {lv:.2f}  ·  L={L_cur:.2f}, m={m_cur:.2f}  ·  κ = {kap:.2f}", col))
            return g

        rm_obj = always_redraw(make_ridge_morph)
        self.add(rm_obj)
        self.play(lam_tr.animate.set_value(0.75), run_time=16.0, rate_func=smooth)
        self.wait(4.0)
        self.play(lam_tr.animate.set_value(0.0), run_time=8.0, rate_func=smooth)
        self.play(lam_tr.animate.set_value(0.75), run_time=9.6, rate_func=smooth)
        self.wait(2.0)
        self.remove(rm_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Tiêu chí dừng thực tế — Chứng chỉ PL từ ||∇f||₂
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Tiêu chí dừng · ‖∇f‖₂ ≤ 0.02 ⇒ Sai số f − f* ≤ 0.0002", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Không biết f*, làm sao dám dừng vòng lặp? Dùng bất đẳng thức PL:", GOLD, 20),
            ("• f(β) − f* ≤ (1 / 2m_new) · ‖∇f(β)‖₂²  với m_new = 1.0.", CYAN, 20),
            ("• Khi ‖∇f‖₂ giảm chạm 0.02  ⇒  f(β) − f* ≤ 0.5 × (0.02)² = 0.0002.", MINT, 20),
            ("• Kết hợp kiểm tra |Δf| ≤ ε₂, ‖Δβ‖ ≤ ε₃ và MaxIterations.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Bar chart / gauge of ||grad f|| and error bound over iterations k=0..18
        k_tr = ValueTracker(0.0)
        rho = 1.0 - 1.0 / 4.75  # ~ 0.7895
        g0 = 2.5

        bar_bg1 = RoundedRectangle(width=4.6, height=0.45, corner_radius=0.1, fill_color="#0b242c", fill_opacity=0.9, stroke_color=CYAN, stroke_width=1.8).move_to([0, 1.45, 0])
        bar_bg2 = RoundedRectangle(width=4.6, height=0.45, corner_radius=0.1, fill_color="#0b242c", fill_opacity=0.9, stroke_color=MINT, stroke_width=1.8).move_to([0, 0.05, 0])
        lbl_b1 = Text("Chuẩn gradient ‖∇f(β⁽ᵏ⁾)‖₂", font=SANS, font_size=19, color=CYAN).move_to([0, 2.02, 0])
        lbl_b2 = Text("Chứng chỉ sai số  (1 / 2m)‖∇f‖₂²", font=SANS, font_size=19, color=MINT).move_to([0, 0.62, 0])
        thresh_line = DashedLine([-2.2, 1.15, 0], [-2.2, 1.75, 0], color=GOLD, stroke_width=2.4)
        thresh_lbl = Text("Ngưỡng 0.02", font=SANS, font_size=15, color=GOLD).next_to(thresh_line, DOWN, buff=0.06)
        self.play(FadeIn(Group(bar_bg1, bar_bg2, lbl_b1, lbl_b2, thresh_line, thresh_lbl)), run_time=1.2)

        def make_stop_bars():
            kv = k_tr.get_value()
            gnorm = g0 * (rho ** kv)
            err_b = (gnorm ** 2) / (2.0 * m_reg)
            frac1 = max(0.02, min(1.0, gnorm / g0))
            frac2 = max(0.02, min(1.0, err_b / ((g0 ** 2) / 2.0)))
            hit = gnorm <= 0.021
            col1 = GOLD if hit else CYAN
            col2 = GOLD if hit else MINT
            f1 = RoundedRectangle(width=4.4 * frac1, height=0.33, corner_radius=0.08, fill_color=col1, fill_opacity=0.88, stroke_width=0)
            f1.move_to(bar_bg1.get_center()).align_to(bar_bg1, LEFT).shift(RIGHT * 0.1)
            f2 = RoundedRectangle(width=4.4 * frac2, height=0.33, corner_radius=0.08, fill_color=col2, fill_opacity=0.88, stroke_width=0)
            f2.move_to(bar_bg2.get_center()).align_to(bar_bg2, LEFT).shift(RIGHT * 0.1)
            status = "ĐẠT CHUẨN DỪNG ✓" if hit else "ĐANG LẶP GD..."
            read = fit_readout(f"k = {kv:.1f}  ·  ‖∇f‖={gnorm:.4f}  ·  Sai số ≤ {err_b:.5f}  [{status}]", col1)
            return VGroup(f1, f2, read)

        sb_obj = always_redraw(make_stop_bars)
        self.add(sb_obj)
        self.play(k_tr.animate.set_value(20.5), run_time=18.0, rate_func=smooth)
        self.wait(4.0)
        self.play(k_tr.animate.set_value(6.0), run_time=7.0, rate_func=smooth)
        self.play(k_tr.animate.set_value(20.5), run_time=7.4, rate_func=smooth)
        self.wait(2.0)
        self.remove(sb_obj)
        self.play(FadeOut(Group(cap3, card3, bar_bg1, bar_bg2, lbl_b1, lbl_b2, thresh_line, thresh_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Thung lũng p > n (m = 0) vs Chảo Ridge (m > 0)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Độ cong Ridge (m > 0) tạo đáy parabol duy nhất", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Ưu & Nhược điểm thực tế của Gradient Descent:", GOLD, 20),
            ("• Chi phí mỗi bước chỉ O(np) — rẻ hơn nhiều so với Newton O(p³).", CYAN, 20),
            ("• Khi p > n, XᵀX có trị riêng 0 (đáy phẳng); Ridge kéo cong lên.", CORAL, 20),
            ("• Tốc độ phụ thuộc chặt vào chỉ số điều kiện κ = σ²_max / σ²_min.", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.3)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        radii = (0.55, 1.05, 1.55)
        rings_3d = [
            np.column_stack([
                r * np.cos(th_c),
                r * np.sin(th_c) * 1.4,
                np.full_like(th_c, 0.45 * (r ** 2) - 0.85),
            ])
            for r in radii
        ]
        rib_angles = [0, math.pi / 2, math.pi, 3 * math.pi / 2]

        def make_3d_bowl():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.02, azim=az)
            g = VGroup()
            apex = np.array([0.0, 0.0, -0.85]) @ R.T
            ap2 = np.array([apex[0] * 0.95, 0.35 + apex[1] * 0.95, 0.0])
            for pts3, col in zip(rings_3d, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.5, stroke_opacity=0.86).set_points_smoothly(pts2))
            for ra in rib_angles:
                top3 = np.array([1.55 * math.cos(ra), 1.55 * math.sin(ra) * 1.4, 0.45 * (1.55 ** 2) - 0.85]) @ R.T
                tp2 = np.array([top3[0] * 0.95, 0.35 + top3[1] * 0.95, 0.0])
                g.add(Line(ap2, tp2, color=TEAL, stroke_width=2.0, stroke_opacity=0.55))
            g.add(Dot(ap2, radius=0.10, color=GOLD))
            return g

        bowl_obj = always_redraw(make_3d_bowl)
        self.add(bowl_obj)
        self.play(az_tr.animate.set_value(0.3 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(bowl_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Tóm tắt & Công thức chốt bài
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Điều kiện & Tiêu chí dừng", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Độ trơn & Lồi mạnh:  L = σ²_max(X),   m = σ²_min(X),   κ = L / m.", GOLD, 20),
            ("• Kẹp Hessian:  mI ⪯ ∇²f(x) ⪯ LI  trên tập mức dưới.", CYAN, 20),
            ("• Ridge cứu p > n:  XᵀX + λI  giảm κ từ 16 → 4.75 (λ = 0.75).", MINT, 20),
            ("• Chứng chỉ dừng:  ‖∇f(x)‖₂ ≤ √(2mε)  ⇒  f(x) − f* ≤ ε.", LAVENDER, 20),
            ("• Bài học 06-03-05 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
