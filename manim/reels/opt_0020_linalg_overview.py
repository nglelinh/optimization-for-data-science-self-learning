"""Manim 3D-neon reel (>= 3 min): Linear Algebra Overview — Norms, Least Squares Projection & Conditioning.
Lesson: 00-02 Basic Linear Algebra (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-02 Basic Linear Algebra ──────────────
A_COL = np.array([1.0, 2.0])
B_VEC = np.array([2.0, 5.0])
ATA = float(A_COL @ A_COL)
ATB = float(A_COL @ B_VEC)
X_STAR = ATB / ATA  # 12/5 = 2.4
AX_STAR = X_STAR * A_COL  # (2.4, 4.8)
RESID = B_VEC - AX_STAR   # (-0.4, 0.2)
assert abs(ATA - 5.0) < 1e-12
assert abs(ATB - 12.0) < 1e-12
assert abs(X_STAR - 2.4) < 1e-12
assert np.allclose(AX_STAR, [2.4, 4.8])
assert np.allclose(RESID, [-0.4, 0.2])
assert abs(float(A_COL @ RESID)) < 1e-12
assert abs(float(RESID @ RESID) - 0.2) < 1e-12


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


class OptLinalgOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=102)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): Norm Balls ℓ₁ -> ℓ₂ -> ℓ∞ Morphing
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · 00-02 ĐẠI SỐ TUYẾN TÍNH CƠ BẢN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Đại Số Tuyến Tính", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Chuẩn, Phép Chiếu & Phổ Trị Riêng", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Khung xương của Tối ưu hóa: hình cầu đơn vị chuẩn ℓ_p", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Ba trụ cột Đại số tuyến tính trong Tối ưu hóa:", GOLD, 23),
            ("• Chuẩn ℓ₁, ℓ₂, ℓ∞: đổi ℓ₂ sang ℓ₁ tạo nghiệm thưa (Lasso).", CYAN, 21),
            ("• Ma trận Ax = b: ràng buộc tuyến tính & phép chiếu trực giao.", MINT, 21),
            ("• Giá trị riêng Q = UΛUᵀ: chỉ số điều kiện κ = λ_max/λ_min.", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=1.8)

        orig = np.array([0.0, 0.25, 0.0])
        rad = 1.85
        ax_h = Line(orig + LEFT * 2.4, orig + RIGHT * 2.4, color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ax_v = Line(orig + DOWN * 2.2, orig + UP * 2.2, color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        self.play(Create(ax_h), Create(ax_v), run_time=1.2)

        p_tr = ValueTracker(1.0)

        def make_pball():
            p = p_tr.get_value()
            ths = np.linspace(0, 2 * math.pi, 160)
            pts = []
            for th in ths:
                cx, sy = abs(math.cos(th)), abs(math.sin(th))
                denom = (cx ** p + sy ** p) ** (1.0 / p)
                r = rad / max(denom, 1e-6)
                pts.append(orig + np.array([r * math.cos(th), r * math.sin(th), 0.0]))
            col = GOLD if p < 1.35 else (CYAN if p < 3.0 else PINK)
            name = "ℓ₁ (Kim cương — Lasso thưa)" if p < 1.35 else ("ℓ₂ (Hình tròn — Ridge trơn)" if p < 3.0 else "ℓ∞ (Hình vuông — Cực đại)")
            poly = VMobject(color=col, fill_color=col, fill_opacity=0.18, stroke_width=4.0).set_points_smoothly(pts)
            lbl = Text(f"p = {p:.2f}  ·  Chuẩn {name}", font=SANS, font_size=21, color=col).move_to([0, 3.00, 0])
            if lbl.width > 5.5:
                lbl.scale_to_fit_width(5.5)
            return VGroup(poly, lbl)

        pball_dyn = always_redraw(make_pball)
        self.add(pball_dyn)
        self.wait(3.5)
        self.play(p_tr.animate.set_value(2.0), run_time=7.5, rate_func=smooth)
        self.wait(4.5)
        self.play(p_tr.animate.set_value(10.0), run_time=8.5, rate_func=smooth)
        self.wait(4.5)
        self.play(p_tr.animate.set_value(1.0), run_time=4.0, rate_func=smooth)

        self.remove(pball_dyn)
        self.play(FadeOut(Group(cap1, card1, ax_h, ax_v)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Example — Least Squares min ||Ax − b||₂²
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Bình phương tối thiểu: A = (1, 2)ᵀ, b = (2, 5)ᵀ", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Tìm x khớp nhất hai phương trình mâu thuẫn x ≈ 2 và 2x ≈ 5:", GOLD, 22),
            ("• Phương trình chuẩn: AᵀAx = Aᵀb  ⇔  5x = 12  ⇒  x* = 2.4.", CYAN, 21),
            ("• Hình chiếu gần nhất: Ax* = 2.4·(1, 2)ᵀ = (2.4, 4.8)ᵀ.", MINT, 21),
            ("• Sai số bình phương nhỏ nhất: ‖b − Ax*‖₂² = 0.20.", PINK, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt_ls(x, y):
            return np.array([-2.05 + x * 0.92, -2.05 + y * 0.78, 0.0])

        ax2_h = Line(pt_ls(-0.3, 0), pt_ls(4.5, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ax2_v = Line(pt_ls(0, -0.3), pt_ls(0, 5.8), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        col_line = Line(pt_ls(-0.2, -0.4), pt_ls(2.9, 5.8), color=TEAL, stroke_width=3.2)
        col_lbl = Text("span(A)", font=SANS, font_size=18, color=TEAL).move_to(pt_ls(2.15, 2.2))
        b_arr = Arrow(pt_ls(0, 0), pt_ls(2.0, 5.0), buff=0, color=GOLD, stroke_width=5.0)
        b_dot = Dot(pt_ls(2.0, 5.0), radius=0.11, color=GOLD)
        b_lbl = Text("b = (2, 5)ᵀ", font=SANS, font_size=20, color=GOLD).next_to(b_dot, LEFT, buff=0.12)

        self.play(Create(ax2_h), Create(ax2_v), Create(col_line), FadeIn(col_lbl), GrowArrow(b_arr), FadeIn(b_dot), FadeIn(b_lbl), run_time=2.5)

        x_tr = ValueTracker(0.7)

        def make_ls_sweep():
            xv = x_tr.get_value()
            axp = xv * A_COL
            err = B_VEC - axp
            err2 = float(err @ err)
            p_ax = pt_ls(axp[0], axp[1])
            p_b = pt_ls(B_VEC[0], B_VEC[1])
            ax_arr = Arrow(pt_ls(0, 0), p_ax, buff=0, color=CYAN, stroke_width=4.8)
            r_line = DashedLine(p_ax, p_b, color=PINK, stroke_width=3.2)
            dot_ax = Dot(p_ax, radius=0.11, color=MINT if abs(xv - 2.4) < 0.05 else CYAN)
            opt_flag = "  ★ CỰC TIỂU!" if abs(xv - 2.4) < 0.05 else ""
            col_st = MINT if abs(xv - 2.4) < 0.05 else SKY
            st = Text(f"x = {xv:.2f}  ·  ‖b − Ax‖₂² = {err2:.3f}{opt_flag}", font=SANS, font_size=21, color=col_st).move_to([0, 3.00, 0])
            if st.width > 5.4:
                st.scale_to_fit_width(5.4)
            return VGroup(ax_arr, r_line, dot_ax, st)

        ls_dyn = always_redraw(make_ls_sweep)
        self.add(ls_dyn)
        self.play(x_tr.animate.set_value(2.85), run_time=12.0, rate_func=smooth)
        self.wait(3.0)
        self.play(x_tr.animate.set_value(1.2), run_time=8.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(2.4), run_time=9.0, rate_func=smooth)
        self.wait(8.5)

        self.remove(ls_dyn)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Geometric Orthogonality Verification Aᵀr = 0
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Kiểm chứng trực giao: Aᵀr = 0", color=MINT, size=25, y=4.05)
        card3 = badge_box([
            ("Tại sao x* = 2.4 là điểm gần b nhất trên đường span(A)?", GOLD, 22),
            ("• Phần dư: r = b − Ax* = (2, 5)ᵀ − (2.4, 4.8)ᵀ = (−0.4, 0.2)ᵀ.", PINK, 21),
            ("• Tích vô hướng: Aᵀr = 1·(−0.4) + 2·(0.2) = −0.4 + 0.4 = 0!", MINT, 21),
            ("• Đường nối ngắn nhất từ điểm tới đường thẳng luôn VUÔNG GÓC.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        p0 = pt_ls(0, 0)
        p_star = pt_ls(2.4, 4.8)
        p_b = pt_ls(2.0, 5.0)
        ax_star_arr = Arrow(p0, p_star, buff=0, color=CYAN, stroke_width=5.2)
        r_arr = Arrow(p_star, p_b, buff=0, color=PINK, stroke_width=5.2)
        ax_lbl = Text("Ax* = (2.4, 4.8)ᵀ", font=SANS, font_size=18, color=CYAN).next_to(p_star, RIGHT, buff=0.16).shift(DOWN * 0.25)
        r_lbl = Text("r = (−0.4, 0.2)ᵀ", font=SANS, font_size=18, color=PINK).next_to(p_b, UP, buff=0.16).shift(LEFT * 0.15)

        # Right-angle marker at p_star
        u_a = (p0 - p_star) / np.linalg.norm(p0 - p_star) * 0.26
        u_r = (p_b - p_star) / np.linalg.norm(p_b - p_star) * 0.26
        sq_corner = VMobject(color=MINT, stroke_width=3.2).set_points_as_corners([p_star + u_a, p_star + u_a + u_r, p_star + u_r])
        ok_ortho = Text("r ⊥ span(A)  ⇔  Aᵀr = 0  (Góc vuông 90°!)", font=SANS, font_size=21, color=MINT).move_to([0, 3.00, 0])
        if ok_ortho.width > 5.4:
            ok_ortho.scale_to_fit_width(5.4)

        self.play(GrowArrow(ax_star_arr), FadeIn(ax_lbl), run_time=2.5)
        self.wait(2.5)
        self.play(GrowArrow(r_arr), FadeIn(r_lbl), run_time=2.5)
        self.play(Create(sq_corner), FadeIn(ok_ortho), run_time=2.0)

        # Pulsing highlight ring around right angle
        for _ in range(3):
            ring = Circle(radius=0.18, color=MINT, stroke_width=3.0).move_to(p_star)
            self.play(ring.animate.scale(2.2).set_opacity(0.0), run_time=3.0)
            self.remove(ring)
        self.wait(20.5)

        self.play(FadeOut(Group(cap3, card3, ax2_h, ax2_v, col_line, col_lbl, b_arr, b_dot, b_lbl, ax_star_arr, r_arr, ax_lbl, r_lbl, sq_corner, ok_ortho)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~39s): Eigenvalues, Rayleigh Quotient & Condition Number κ
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Trị riêng Q = UΛUᵀ & Chỉ số điều kiện κ", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Phổ ma trận Hessian quyết định tốc độ hội tụ Gradient Descent:", GOLD, 22),
            ("• Thương Rayleigh: λ_min ≤ xᵀQx ≤ λ_max (với ‖x‖₂ = 1).", CYAN, 21),
            ("• κ = λ_max / λ_min = 1: đường mức tròn đều → hội tụ 1 bước.", MINT, 21),
            ("• κ lớn (elip kéo dẹt): Gradient Descent zic-zac rất chậm!", CORAL, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        k_tr = ValueTracker(1.0)  # kappa from 1 to 16
        c4 = np.array([0.0, 0.25, 0.0])

        def make_cond_contours():
            kap = k_tr.get_value()
            g = VGroup()
            # Contours of x^2 + kap * y^2 = c
            for r_c in (0.65, 1.25, 1.85, 2.35):
                rx = r_c
                ry = r_c / math.sqrt(kap)
                col_e = MINT if kap < 2.5 else (GOLD if kap < 7.0 else CORAL)
                g.add(Ellipse(width=2 * rx, height=2 * ry, color=col_e, stroke_width=2.4, stroke_opacity=0.70).move_to(c4))
            # Simulated GD zigzag path from (2.0, 1.3/sqrt(kap))
            lr = 0.92 / (kap + 1.0)
            px, py = 2.0, min(1.2, 1.6 / math.sqrt(kap))
            pts = [c4 + np.array([px, py, 0.0])]
            for _ in range(10):
                gx, gy = 2.0 * px, 2.0 * kap * py
                px, py = px - lr * gx, py - lr * gy
                pts.append(c4 + np.array([px, py, 0.0]))
            path = VMobject(color=PINK, stroke_width=3.6).set_points_as_corners(pts)
            g.add(path)
            g.add(Dot(c4, radius=0.09, color=GOLD))
            col_t = MINT if kap < 2.5 else (GOLD if kap < 7.0 else CORAL)
            lbl = Text(f"λ_min = 1.0  ·  λ_max = {kap:.1f}  ·  κ = {kap:.1f}", font=SANS, font_size=22, color=col_t).move_to([0, 3.00, 0])
            g.add(lbl)
            return g

        cond_dyn = always_redraw(make_cond_contours)
        self.add(cond_dyn)
        self.wait(3.0)
        self.play(k_tr.animate.set_value(16.0), run_time=15.0, rate_func=smooth)
        self.wait(6.0)
        self.play(k_tr.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.wait(4.5)

        self.remove(cond_dyn)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 00-02 Đại số tuyến tính cơ bản", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Chuẩn ℓ₁, ℓ₂, ℓ∞ định hình hình học miền ràng buộc & điều chuẩn.", CYAN, 22),
            ("2. Bình phương tối thiểu AᵀAx = Aᵀb ⇔ phần dư r vuông góc span(A).", GOLD, 22),
            ("3. Ma trận đối xứng Q = UΛUᵀ có Q ⪰ 0 ⇔ mọi λ_i ≥ 0 (hàm lồi).", MINT, 22),
            ("4. Chỉ số điều kiện κ = λ_max/λ_min đo độ khó hội tụ của GD.", PINK, 22),
            ("• Bài học 00-02 Đại số tuyến tính · Tối ưu hóa cho KHDL.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
