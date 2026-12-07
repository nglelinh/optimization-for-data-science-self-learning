"""Manim 3D-neon reel (>= 3 min): Classic Convex Sets — Halfspace, Ellipsoid, Norm Balls & Simplices.
Lesson: 02-02-01 Convex sets examples (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-02-01 ────────────────────────────────
# Ellipsoid E: center x_c = (1, 0), P = diag(9, 4) -> (x1 - 1)^2/9 + x2^2/4 <= 1
XC = np.array([1.0, 0.0])
P_MAT = np.diag([9.0, 4.0])
P_INV = np.diag([1.0 / 9.0, 1.0 / 4.0])
P_IN = np.array([3.0, 1.0])
Q_OUT = np.array([4.0, 1.0])
VAL_P = float((P_IN - XC) @ P_INV @ (P_IN - XC))   # 4/9 + 1/4 = 25/36 ~ 0.6944 < 1
VAL_Q = float((Q_OUT - XC) @ P_INV @ (Q_OUT - XC)) # 9/9 + 1/4 = 1.25 > 1
assert abs(VAL_P - 25.0 / 36.0) < 1e-9 and VAL_P < 1.0
assert abs(VAL_Q - 1.25) < 1e-9 and VAL_Q > 1.0



def stage_txt(s, col=GOLD, sz=19, y=2.85, max_w=5.25):
    t = Text(s, font=SANS, font_size=sz, color=col)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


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


class OptConvexExamples(Scene):
    def construct(self):
        stars = make_starfield(90, seed=221)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · VÍ DỤ VỀ TẬP LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ellipsoid, Hình Cầu Chuẩn & Đơn Hình", size=39, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Hình học chi tiết của 4 họ chủ lực", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~46s): Worked Example Ellipsoid x_c=(1,0), P=diag(9,4)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · Ellipsoid tâm x_c=(1,0), P = diag(9, 4)", color=GOLD, size=23, y=4.05)
        card1 = badge_box([
            ("Phương trình:  (x₁ − 1)² / 9  +  x₂² / 4  ≤  1   (bán trục 3 và 2):", GOLD, 21),
            ("• Ảnh biến dạng của hình cầu đơn vị:  x = x_c + P¹/² u  (‖u‖₂ ≤ 1).", CYAN, 20),
            ("• Điểm p = (3, 1):  4/9 + 1/4 = 25/36 ≈ 0.694 < 1  ⇒ BÊN TRONG ✓", MINT, 20),
            ("• Điểm q = (4, 1):  9/9 + 1/4 = 1.25 > 1  ⇒ NGOÀI ELLIPSOID ✗", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        O1 = np.array([-0.55, 0.35, 0.0])
        sc1 = 0.62

        def pt1(x, y):
            return O1 + np.array([x * sc1, y * sc1, 0.0])

        ax_x = Arrow(pt1(-3.0, 0), pt1(5.2, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -3.2), pt1(0, 3.2), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        self.play(Create(ax_x), Create(ax_y), run_time=1.4)

        # Morph unit circle at (0,0) -> stretch P^{1/2} = diag(3,2) -> shift to x_c = (1,0)!
        m_tr = ValueTracker(0.0)
        ths = np.linspace(0, TAU, 96)

        def make_ell_morph():
            s = m_tr.get_value()  # 0..1 stretch+shift
            rx = 1.0 + 2.0 * s
            ry = 1.0 + 1.0 * s
            cx = 1.0 * s
            pts_e = [pt1(cx + rx * math.cos(t), ry * math.sin(t)) for t in ths]
            ell = Polygon(*pts_e, color=GOLD, fill_color=GOLD, fill_opacity=0.18, stroke_width=3.8)
            dc = Dot(pt1(cx, 0), radius=0.085, color=WHITE)
            ax_a = Line(pt1(cx, 0), pt1(cx + rx, 0), color=CYAN, stroke_width=3.5)
            ax_b = Line(pt1(cx, 0), pt1(cx, ry), color=PINK, stroke_width=3.5)
            txt = Text(f"Bán trục: a = √λ₁ = {rx:.1f},  b = √λ₂ = {ry:.1f}  |  tâm ({cx:.1f}, 0)", font=SANS, font_size=19, color=GOLD).move_to([0, 2.85, 0])
            return VGroup(ell, ax_a, ax_b, dc, txt)

        ell_obj = always_redraw(make_ell_morph)
        self.add(ell_obj)
        self.play(m_tr.animate.set_value(1.0), run_time=11.0, rate_func=smooth)
        self.wait(3.0)

        # Probe points p=(3,1) and q=(4,1)
        dp = Dot(pt1(3, 1), radius=0.11, color=MINT)
        rp = Circle(radius=0.22, color=MINT, stroke_width=3.0).move_to(pt1(3, 1))
        lp = Text("p=(3,1): 0.694 < 1 ✓", font=SANS, font_size=18, color=MINT).next_to(dp, UP, buff=0.16)
        dq = Dot(pt1(4, 1), radius=0.11, color=CORAL)
        rq = Circle(radius=0.22, color=CORAL, stroke_width=3.0).move_to(pt1(4, 1))
        lq = Text("q=(4,1): 1.25 > 1 ✗", font=SANS, font_size=18, color=CORAL).next_to(dq, DOWN, buff=0.18)

        self.play(FadeIn(dp), Create(rp), FadeIn(lp), run_time=2.5)
        self.wait(6.5)
        self.play(FadeIn(dq), Create(rq), FadeIn(lq), run_time=2.5)
        self.play(rq.animate.scale(1.4), run_time=2.5, rate_func=there_and_back)
        self.wait(11.5)

        self.remove(ell_obj)
        self.play(FadeOut(Group(cap1, card1, ax_x, ax_y, dp, rp, lp, dq, rq, lq)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Norm Balls ℓ_p — Non-Convex p=0.5 vs Convex p ≥ 1!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Hình cầu chuẩn ℓ_p: Lồi ⇔ p ≥ 1 (Bất đẳng thức tam giác)", color=CYAN, size=22, y=4.05)
        card2 = badge_box([
            ("Tại sao phải có điều kiện p ≥ 1 cho chuẩn ‖x‖ₚ = (Σ |xᵢ|ᵖ)^(1/p)?", GOLD, 20),
            ("• Khi p = 0.5 < 1: hình sao 4 cánh lõm → dây cung cắt RA NGOÀI (Không lồi!)", CORAL, 20),
            ("• Ngay khi p = 1: biên duỗi thẳng thành hình thoi → BẮT ĐẦU LỒI!", MINT, 20),
            ("• p = 2 (hình tròn) → p = ∞ (hình vuông): mọi đoạn nối đều nằm trong!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        C0 = np.array([0.0, 0.35, 0.0])
        p_tr = ValueTracker(0.5)

        def make_lp_star():
            pv = p_tr.get_value()
            r_vals = (np.abs(np.cos(ths)) ** pv + np.abs(np.sin(ths)) ** pv) ** (-1.0 / pv)
            pts_b = [C0 + np.array([r * math.cos(t) * 1.85, r * math.sin(t) * 1.85, 0.0]) for r, t in zip(r_vals, ths)]
            is_cvx = pv >= 0.99
            col = MINT if is_cvx else CORAL
            poly = Polygon(*pts_b, color=col, fill_color=col, fill_opacity=0.22, stroke_width=4.0)
            # Test chord between (1,0) and (0,1)
            ch = Line(C0 + RIGHT * 1.85, C0 + UP * 1.85, color=GOLD if is_cvx else PINK, stroke_width=4.5)
            p_str = "∞" if pv > 12.0 else f"{pv:.2f}"
            st = "LỒI ✓ (dây cung nằm trong)" if is_cvx else "KHÔNG LỒI ✗ (dây cung cắt ngoài!)"
            lbl = stage_txt(f"p = {p_str}  ·  {st}", col=col, sz=20, y=2.85)
            return VGroup(poly, ch, lbl)

        star_obj = always_redraw(make_lp_star)
        self.add(star_obj)
        self.wait(5.0)
        self.play(p_tr.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        self.wait(4.5)
        self.play(p_tr.animate.set_value(2.0), run_time=7.0, rate_func=smooth)
        self.wait(4.5)
        self.play(p_tr.animate.set_value(14.0), run_time=8.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(star_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~36s): Halfspace Convexity Proof & Polyhedron Intersection
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Chứng minh Nửa không gian aᵀx ≤ b là tập lồi", color=MINT, size=23, y=4.05)
        card3 = badge_box([
            ("Cho x₁, x₂ thỏa aᵀx₁ ≤ b và aᵀx₂ ≤ b, xét x_θ = θx₁ + (1−θ)x₂:", GOLD, 20),
            ("• aᵀx_θ = θ(aᵀx₁) + (1−θ)(aᵀx₂) ≤ θb + (1−θ)b = b  (vì θ, 1−θ ≥ 0).", MINT, 20),
            ("• Suy ra nửa không gian LUÔN lồi (nhưng không affine vì có biên!).", CYAN, 20),
            ("• Giao hữu hạn nửa không gian & siêu phẳng tạo ra ĐA DIỆN P = {Ax ⪯ b}.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        hs_bg = Polygon([-2.5, -1.8, 0], [2.5, -1.8, 0], [2.5, 0.35, 0], [-2.5, 1.9, 0], fill_color=MINT, fill_opacity=0.18, stroke_width=0)
        bd_ln = Line([-2.5, 1.9, 0], [2.5, 0.35, 0], color=CYAN, stroke_width=4.2)
        n_vec = Arrow([0.0, 1.125, 0], [0.42, 2.35, 0], buff=0, color=CORAL, stroke_width=4.5)
        n_lbl = Text("a (hướng ngoài)", font=SANS, font_size=19, color=CORAL).next_to(n_vec.get_end(), RIGHT, buff=0.10)
        x1_p = np.array([-1.5, 0.65, 0.0])
        x2_p = np.array([1.6, -0.75, 0.0])
        d_x1 = Dot(x1_p, radius=0.095, color=GOLD)
        d_x2 = Dot(x2_p, radius=0.095, color=GOLD)
        seg_hs = Line(x1_p, x2_p, color=GOLD, stroke_width=5.0)
        self.play(FadeIn(hs_bg), Create(bd_ln), GrowArrow(n_vec), FadeIn(n_lbl), FadeIn(d_x1), FadeIn(d_x2), Create(seg_hs), run_time=2.5)

        th_hs = ValueTracker(0.0)

        def make_hs_slide():
            th = th_hs.get_value()
            p = th * x1_p + (1.0 - th) * x2_p
            dot = Dot(p, radius=0.115, color=WHITE)
            ring = Circle(radius=0.22, color=MINT, stroke_width=3.0).move_to(p)
            txt = Text(f"θ = {th:.2f} ⇒ aᵀx_θ ≤ b ✓ (luôn thuộc nửa không gian)", font=SANS, font_size=19, color=MINT).move_to([0, -2.15, 0])
            return VGroup(dot, ring, txt)

        hs_obj = always_redraw(make_hs_slide)
        self.add(hs_obj)
        self.play(th_hs.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.play(th_hs.animate.set_value(0.0), run_time=10.0, rate_func=smooth)
        self.play(th_hs.animate.set_value(0.5), run_time=6.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(hs_obj)
        self.play(FadeOut(Group(cap3, card3, hs_bg, bd_ln, n_vec, n_lbl, d_x1, d_x2, seg_hs)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Simplices 0D -> 1D -> 2D -> Rotating 3D Tetrahedron!
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Đơn hình (Simplex): Bao lồi của k + 1 điểm độc lập affine", color=LAVENDER, size=22, y=4.05)
        card4 = badge_box([
            ("Đa diện đơn giản nhất có phần trong khác rỗng trong ℝⁿ:", GOLD, 21),
            ("• 0D: Điểm  →  1D: Đoạn thẳng  →  2D: Tam giác  →  3D: Tứ diện.", LAVENDER, 20),
            ("• Đơn hình xác suất Δₙ = conv{e₁,...,eₙ} = {θ ⪰ 0 : 1ᵀθ = 1}.", CYAN, 20),
            ("• Mọi điểm bên trong biểu diễn duy nhất 1 phân phối xác suất!", MINT, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        az_tr = ValueTracker(0.2)
        # Regular tetrahedron vertices in 3D
        tv = [
            np.array([1.2, 1.2, 1.2]),
            np.array([1.2, -1.2, -1.2]),
            np.array([-1.2, 1.2, -1.2]),
            np.array([-1.2, -1.2, 1.2]),
        ]
        edges_t = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

        def make_tetra():
            R = rot_matrix(0.38, az_tr.get_value())

            def pr(v):
                rv = R @ v
                return np.array([rv[0] * 0.92, 0.35 + rv[1] * 0.92, 0.0])

            ps = [pr(v) for v in tv]
            f0 = Polygon(ps[0], ps[1], ps[2], fill_color=LAVENDER, fill_opacity=0.16, stroke_width=0)
            f1 = Polygon(ps[0], ps[1], ps[3], fill_color=CYAN, fill_opacity=0.14, stroke_width=0)
            lns = [Line(ps[i], ps[j], color=GOLD if i == 0 else LAVENDER, stroke_width=3.6) for i, j in edges_t]
            ds = [Dot(p, radius=0.095, color=WHITE) for p in ps]
            lbl = Text("Đơn hình 3D (Tứ diện · 4 đỉnh độc lập affine)", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.85, 0])
            return VGroup(f0, f1, *lns, *ds, lbl)

        tet_obj = always_redraw(make_tetra)
        self.add(tet_obj)
        self.play(az_tr.animate.set_value(0.2 + 2.5 * TAU), run_time=32.0, rate_func=linear)
        self.wait(3.5)

        self.remove(tet_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Các Ví Dụ Tập Lồi Chủ Lực", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Siêu phẳng aᵀx = b & Nửa không gian aᵀx ≤ b: đều là tập lồi đóng.", CYAN, 20),
            ("2. Đa diện P = {Ax ⪯ b, Cx = d} & Đơn hình Δₙ = conv{e₁,...,eₙ}.", MINT, 20),
            ("3. Hình cầu chuẩn ‖x − x_c‖ₚ ≤ r: lồi với mọi p ≥ 1.", GOLD, 21),
            ("4. Ellipsoid (x−x_c)ᵀP⁻¹(x−x_c) ≤ 1 (P ≻ 0): bán trục = √λᵢ(P).", LAVENDER, 20),
            ("• Bài học 02-02-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
