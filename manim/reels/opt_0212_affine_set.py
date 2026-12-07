"""Manim 3D-neon reel (>= 3 min): Affine Set, Subspace Translation C = x₀ + V & Dimension Reduction.
Lesson: 02-01-02 Affine set (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-01-02 ────────────────────────────────
# Line C = {(x1, x2) : x1 + 2*x2 = 4}
P_AFF = np.array([4.0, 0.0])
Q_AFF = np.array([0.0, 2.0])
Z_TEST = 3.0 * P_AFF - 2.0 * Q_AFF   # (12, -4)
assert abs(Z_TEST[0] + 2.0 * Z_TEST[1] - 4.0) < 1e-9
V_DIR = np.array([-2.0, 1.0])
assert abs(V_DIR[0] + 2.0 * V_DIR[1]) < 1e-9
# Min of f(x) = ||x||^2 on x(t) = (4 - 2t, t) is at d/dt [(4-2t)^2 + t^2] = -4(4-2t) + 2t = 0 => 10t = 16 => t* = 1.6
T_STAR = 1.6
X_STAR = P_AFF + T_STAR * V_DIR  # (0.8, 1.6)
assert np.allclose(X_STAR, [0.8, 1.6]) and abs(X_STAR[0] + 2 * X_STAR[1] - 4.0) < 1e-9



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


class OptAffineSet(Scene):
    def construct(self):
        stars = make_starfield(90, seed=212)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · TẬP AFFINE & KHÔNG GIAN CON", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tập Affine  C = x₀ + V", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Dịch chuyển không gian con & Giảm chiều", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coords for Act 1-3: origin at [-1.1, 0.35], scale = 0.28 so (12, -4) fits!
        O1 = np.array([-1.25, 0.55, 0.0])
        sc1 = 0.28

        def pt1(x, y):
            return O1 + np.array([x * sc1, y * sc1, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Testing C = {x₁ + 2x₂ = 4} with θ = 3 -> z = (12, -4)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Đóng dưới đường thẳng: C = {x₁ + 2x₂ = 4}", color=CYAN, size=24, y=4.05)
        card1 = badge_box([
            ("Ví dụ bài học:  p = (4, 0) ∈ C,  q = (0, 2) ∈ C", GOLD, 22),
            ("• Chọn θ = 3 (nên 1 − θ = −2):  z = 3(4,0) − 2(0,2) = (12, −4).", CYAN, 20),
            ("• Kiểm tra:  12 + 2(−4) = 12 − 8 = 4  ⇒  z ∈ C (luôn ở trên C)!", MINT, 21),
            ("• Tập có biên chặn (như hình tròn) KHÔNG thể là tập affine!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        ax_x1 = Arrow(pt1(-4.5, 0), pt1(14.0, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y1 = Arrow(pt1(0, -6.5), pt1(0, 6.5), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        line_c = Line(pt1(-4.0, 4.0), pt1(13.5, -4.75), color=CYAN, stroke_width=4.2)
        dp = Dot(pt1(4, 0), radius=0.09, color=GOLD)
        lp = Text("p=(4,0)", font=SANS, font_size=18, color=GOLD).next_to(dp, UP, buff=0.14)
        dq = Dot(pt1(0, 2), radius=0.09, color=MINT)
        lq = Text("q=(0,2)", font=SANS, font_size=18, color=MINT).next_to(dq, UP, buff=0.14)
        self.play(Create(ax_x1), Create(ax_y1), Create(line_c), FadeIn(dp), FadeIn(lp), FadeIn(dq), FadeIn(lq), run_time=2.2)

        th_tr = ValueTracker(0.0)

        def make_aff_test():
            th = th_tr.get_value()
            z = th * P_AFF + (1.0 - th) * Q_AFF
            zp = pt1(z[0], z[1])
            hit = abs(th - 3.0) < 0.08
            col = GOLD if hit else PINK
            dot = Dot(zp, radius=0.105, color=col)
            ring = Circle(radius=0.20, color=col, stroke_width=2.8).move_to(zp)
            val = z[0] + 2.0 * z[1]
            txt = Text(f"θ={th:+.2f} ⇒ z=({z[0]:+.1f}, {z[1]:+.1f}) | x₁+2x₂ = {val:.1f} ✓", font=SANS, font_size=19, color=col).move_to([0, -2.15, 0])
            return VGroup(dot, ring, txt)

        test_obj = always_redraw(make_aff_test)
        self.add(test_obj)
        self.play(th_tr.animate.set_value(3.0), run_time=12.0, rate_func=smooth)
        z_lbl = Text("z = (12, −4) ∈ C ✓", font=SANS, font_size=19, color=GOLD).next_to(pt1(12, -4), UP, buff=0.18)
        self.play(FadeIn(z_lbl), run_time=1.0)
        self.wait(5.5)
        self.play(th_tr.animate.set_value(-0.7), run_time=9.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(3.0), run_time=7.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(test_obj)
        self.play(FadeOut(Group(cap1, card1, ax_x1, ax_y1, line_c, dp, lp, dq, lq, z_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Translation Decomposition C = x₀ + V
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Tách C = x₀ + V (Tịnh tiến không gian con V)", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Chọn bất kỳ x₀ = (4, 0) ∈ C và dịch cả đường thẳng về gốc 0:", GOLD, 21),
            ("• V = C − x₀ = {(v₁, v₂) : v₁ + 2v₂ = 0} = {t(−2, 1)ᵀ : t ∈ ℝ}.", CYAN, 20),
            ("• V là không gian con tuyến tính DUY NHẤT, không phụ thuộc x₀!", MINT, 21),
            ("• Chiều affine:  dim(C) = dim(V) = 1  (đường thẳng trong ℝ²).", WHITE, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        O2 = np.array([-0.4, -0.1, 0.0])
        sc2 = 0.50

        def pt2(x, y):
            return O2 + np.array([x * sc2, y * sc2, 0.0])

        ax_x2 = Arrow(pt2(-4.5, 0), pt2(6.0, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y2 = Arrow(pt2(0, -3.2), pt2(0, 4.2), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        dot_o = Dot(pt2(0, 0), radius=0.08, color=WHITE)
        lbl_o = Text("0", font=SANS, font_size=18, color=WHITE).next_to(dot_o, DL, buff=0.10)
        line_v = Line(pt2(-4.4, 2.2), pt2(5.4, -2.7), color=LAVENDER, stroke_width=4.0, stroke_opacity=0.75)
        lbl_v = Text("V = span{(−2, 1)}", font=SANS, font_size=19, color=LAVENDER).move_to(pt2(-2.2, 1.85))
        self.play(Create(ax_x2), Create(ax_y2), FadeIn(dot_o), FadeIn(lbl_o), Create(line_v), FadeIn(lbl_v), run_time=2.2)

        sh_tr = ValueTracker(0.0)  # 0 = V, 1 = C = x0 + V

        def make_shift():
            s = sh_tr.get_value()
            shift_vec = s * P_AFF
            p_start = pt2(-4.4 + shift_vec[0], 2.2 + shift_vec[1])
            p_end = pt2(5.4 + shift_vec[0], -2.7 + shift_vec[1])
            ln = Line(p_start, p_end, color=CYAN, stroke_width=4.8)
            arr = Arrow(pt2(0, 0), pt2(max(0.05, shift_vec[0]), shift_vec[1]), buff=0, color=GOLD, stroke_width=4.5)
            d_x0 = Dot(pt2(shift_vec[0], shift_vec[1]), radius=0.095, color=GOLD)
            msg = "C = x₀ + V (x₁ + 2x₂ = 4)" if s > 0.92 else ("V đi qua gốc 0 (v₁ + 2v₂ = 0)" if s < 0.08 else f"Đang tịnh tiến theo {s:.2f}·x₀ ...")
            txt = stage_txt(msg, col=GOLD if s > 0.92 else CYAN, sz=20, y=2.85)
            return VGroup(ln, arr, d_x0, txt)

        sh_obj = always_redraw(make_shift)
        self.add(sh_obj)
        self.wait(2.5)
        self.play(sh_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(5.0)
        # Also show q = (0, 2) shifts V to the EXACT same line!
        arr_q = Arrow(pt2(0, 0), pt2(0, 2), buff=0, color=MINT, stroke_width=4.5)
        lbl_q = Text("Hoặc dịch theo q=(0,2): cùng tập C!", font=SANS, font_size=19, color=MINT).move_to([0, -2.15, 0])
        self.play(GrowArrow(arr_q), FadeIn(lbl_q), run_time=2.0)
        self.wait(6.5)
        self.play(sh_tr.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.play(sh_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(sh_obj)
        self.play(FadeOut(Group(cap2, card2, line_v, lbl_v, arr_q, lbl_q)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Optimization Dimension Reduction — 2D Constrained -> 1D Free!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Ý nghĩa tối ưu: Giảm 2D có ràng buộc về 1D tự do!", color=MINT, size=23, y=4.05)
        card3 = badge_box([
            ("Tham số hóa không ràng buộc  x(t) = (4, 0) + t(−2, 1) = (4−2t, t):", GOLD, 20),
            ("• Mọi t ∈ ℝ tự động thỏa mãn ràng buộc x₁ + 2x₂ = 4!", MINT, 21),
            ("• Tìm điểm gần gốc nhất trên C: min ‖x(t)‖² → t* = 1.6!", CYAN, 21),
            ("• Nghiệm tối ưu:  x* = (0.8, 1.6),  vuông góc với đường thẳng C!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        # Draw concentric circles around origin (contours of ||x||^2) + affine line C
        contours = VGroup()
        for r in (0.9, 1.789, 2.7, 3.6):
            contours.add(Circle(radius=r * sc2, color=PINK, stroke_opacity=0.45 if abs(r - 1.789) > 0.1 else 0.9, stroke_width=2.0 if abs(r - 1.789) > 0.1 else 3.2).move_to(pt2(0, 0)))
        line_c2 = Line(pt2(-2.0, 3.0), pt2(5.6, -0.8), color=CYAN, stroke_width=4.2)
        self.play(Create(contours), Create(line_c2), run_time=2.0)

        t_opt = ValueTracker(0.0)

        def make_opt_slide():
            tv = t_opt.get_value()
            xv = P_AFF + tv * V_DIR
            xp = pt2(xv[0], xv[1])
            dist2 = float(xv @ xv)
            hit = abs(tv - T_STAR) < 0.06
            col = GOLD if hit else MINT
            rad = Line(pt2(0, 0), xp, color=col, stroke_width=3.8)
            dot = Dot(xp, radius=0.11, color=col)
            ring = Circle(radius=0.20, color=col, stroke_width=2.8).move_to(xp)
            txt = Text(f"t = {tv:.2f} ⇒ x(t)=({xv[0]:.2f}, {xv[1]:.2f}) | ‖x‖² = {dist2:.2f}", font=SANS, font_size=20, color=col).move_to([0, -2.15, 0])
            return VGroup(rad, dot, ring, txt)

        opt_obj = always_redraw(make_opt_slide)
        self.add(opt_obj)
        self.play(t_opt.animate.set_value(2.6), run_time=10.0, rate_func=smooth)
        self.play(t_opt.animate.set_value(T_STAR), run_time=8.0, rate_func=smooth)
        star_lbl = Text("Cực tiểu t*=1.6 ⇒ x*=(0.8, 1.6) ✓", font=SANS, font_size=19, color=GOLD).move_to([0, 2.85, 0])
        self.play(FadeIn(star_lbl), run_time=1.0)
        self.wait(7.5)
        self.play(t_opt.animate.set_value(0.2), run_time=5.0, rate_func=smooth)
        self.play(t_opt.animate.set_value(T_STAR), run_time=5.0, rate_func=smooth)
        self.wait(1.5)

        self.remove(opt_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x2, ax_y2, dot_o, lbl_o, contours, line_c2, star_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~32s): 3D Affine Hull aff(S) — 3 Points Spanning a 3D Plane
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Bao Affine aff(S): Tập affine nhỏ nhất chứa S", color=LAVENDER, size=23, y=4.05)
        card4 = badge_box([
            ("aff(S) = {Σ θᵢ xᵢ : xᵢ ∈ S,  Σ θᵢ = 1}:", GOLD, 22),
            ("• 2 điểm phân biệt → bao affine là toàn bộ đường thẳng (dim = 1).", CYAN, 21),
            ("• 3 điểm không thẳng hàng trong ℝ³ → mặt phẳng nghiêng (dim = 2)!", LAVENDER, 20),
            ("• Khái niệm nền tảng để định nghĩa phần trong tương đối (Slater).", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        az_tr = ValueTracker(0.4)
        # 3 points on plane x + y + z = 1.5
        p3_1 = np.array([1.6, 0.0, 0.0])
        p3_2 = np.array([0.0, 1.6, 0.0])
        p3_3 = np.array([0.0, 0.0, 1.6])
        # Corners of affine plane patch around centroid
        c3 = (p3_1 + p3_2 + p3_3) / 3.0
        u3 = (p3_1 - p3_2) / np.linalg.norm(p3_1 - p3_2)
        v3 = np.cross(np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0), u3)
        patch3 = [c3 + 2.2 * (a * u3 + b * v3) for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]

        def make_3d_aff():
            R = rot_matrix(0.42, az_tr.get_value())

            def proj(v):
                rv = R @ v
                return np.array([rv[0] * 0.92, 0.35 + rv[1] * 0.92, 0.0])

            # 3 axes
            ax1 = Arrow(proj(np.zeros(3)), proj(np.array([2.2, 0, 0])), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
            ax2 = Arrow(proj(np.zeros(3)), proj(np.array([0, 2.2, 0])), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
            ax3 = Arrow(proj(np.zeros(3)), proj(np.array([0, 0, 2.2])), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
            plane = Polygon(*[proj(q) for q in patch3], color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.22, stroke_width=2.6)
            tri = Polygon(proj(p3_1), proj(p3_2), proj(p3_3), color=GOLD, fill_color=GOLD, fill_opacity=0.25, stroke_width=3.4)
            d1, d2, d3 = Dot(proj(p3_1), radius=0.09, color=GOLD), Dot(proj(p3_2), radius=0.09, color=CYAN), Dot(proj(p3_3), radius=0.09, color=MINT)
            return VGroup(ax1, ax2, ax3, plane, tri, d1, d2, d3)

        aff3_obj = always_redraw(make_3d_aff)
        self.add(aff3_obj)
        self.play(az_tr.animate.set_value(0.4 + 2.2 * math.pi), run_time=26.0, rate_func=linear)
        self.wait(4.5)
        self.remove(aff3_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Tập Affine", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. C affine ⇔ ∀x₁, x₂ ∈ C, θ ∈ ℝ:  θx₁ + (1−θ)x₂ ∈ C.", CYAN, 21),
            ("2. Mọi tập affine đều có dạng  C = x₀ + V  (V là không gian con).", GOLD, 21),
            ("3. Tập nghiệm hệ tuyến tính  {x : Ax = b}  chính là tập affine!", MINT, 21),
            ("4. Tham số hóa x(t) = x₀ + F t giúp khử ràng buộc đẳng thức.", LAVENDER, 21),
            ("• Bài học 02-01-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
