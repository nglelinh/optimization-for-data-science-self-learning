"""Manim 3D-neon reel (>= 3 min): Hyperplane aᵀx = b, Halfspaces, Distance & Orthogonal Projection.
Lesson: 02-01-05 Hyperplane (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-01-05 ────────────────────────────────
# Hyperplane H: 3x1 + 4x2 = 10, x0 = (0, 0)
A_H = np.array([3.0, 4.0])
B_H = 10.0
NORM_A = float(np.linalg.norm(A_H))
DIST_H = abs(0.0 - B_H) / NORM_A
X_PROJ = (B_H / (NORM_A ** 2)) * A_H  # (1.2, 1.6)
assert abs(NORM_A - 5.0) < 1e-9
assert abs(DIST_H - 2.0) < 1e-9
assert np.allclose(X_PROJ, [1.2, 1.6])
assert abs(float(A_H @ X_PROJ) - B_H) < 1e-9
assert abs(float(np.linalg.norm(X_PROJ)) - 2.0) < 1e-9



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


class OptHyperplane(Scene):
    def construct(self):
        stars = make_starfield(90, seed=215)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · SIÊU PHẲNG & NỬA KHÔNG GIAN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Siêu Phẳng  aᵀx = b", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Pháp tuyến · Khoảng cách · Hình chiếu", size=38, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Rotating Normal a & Offset b — Slicing ℝ² into 2 Halfspaces
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Lưỡi dao phẳng aᵀx = b cắt đôi không gian ℝ²", color=SKY, size=23, y=4.05)
        card1 = badge_box([
            ("Ý nghĩa hình học trực giao:  aᵀ(x − x₀) = 0  (với aᵀx₀ = b)", GOLD, 21),
            ("• Vector pháp tuyến a quyết định HƯỚNG; hằng số b quyết định VỊ TRÍ.", CYAN, 20),
            ("• Nửa không gian dương aᵀx ≥ b (vàng) nằm cùng phía vector a.", GOLD, 20),
            ("• Nửa không gian âm aᵀx ≤ b (xanh) nằm phía ngược lại −a.", SKY, 20),
        ], y=-4.85, h=2.65, accent=SKY)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        C0 = np.array([0.0, 0.35, 0.0])
        ang_tr = ValueTracker(0.6)
        b_tr = ValueTracker(0.5)

        def make_slicer():
            ang = ang_tr.get_value()
            bv = b_tr.get_value()
            n_u = np.array([math.cos(ang), math.sin(ang), 0.0])
            t_u = np.array([-math.sin(ang), math.cos(ang), 0.0])
            p0 = C0 + n_u * bv
            # Positive & negative halfspace translucent strips
            pos_poly = Polygon(p0 - t_u * 2.5, p0 + t_u * 2.5, p0 + t_u * 2.5 + n_u * 1.4, p0 - t_u * 2.5 + n_u * 1.4, fill_color=GOLD, fill_opacity=0.14, stroke_width=0)
            neg_poly = Polygon(p0 - t_u * 2.5, p0 + t_u * 2.5, p0 + t_u * 2.5 - n_u * 1.4, p0 - t_u * 2.5 - n_u * 1.4, fill_color=CYAN, fill_opacity=0.14, stroke_width=0)
            hp_line = Line(p0 - t_u * 2.5, p0 + t_u * 2.5, color=WHITE, stroke_width=4.5)
            n_arr = Arrow(p0, p0 + n_u * 1.15, buff=0, color=CORAL, stroke_width=5.0)
            d_p0 = Dot(p0, radius=0.08, color=GOLD)
            txt = Text(f"a = ({math.cos(ang):+.2f}, {math.sin(ang):+.2f}) · dịch chuyển b = {bv:+.2f}", font=SANS, font_size=19, color=GOLD)
            if txt.width > 5.2:
                txt.scale_to_fit_width(5.2)
            txt.move_to([0, 2.85, 0])
            return VGroup(pos_poly, neg_poly, hp_line, n_arr, d_p0, txt)

        sl_obj = always_redraw(make_slicer)
        self.add(sl_obj)
        self.play(ang_tr.animate.set_value(0.6 + math.pi), run_time=14.0, rate_func=smooth)
        self.play(b_tr.animate.set_value(-0.9), run_time=6.0, rate_func=smooth)
        self.play(b_tr.animate.set_value(0.9), run_time=6.0, rate_func=smooth)
        self.play(ang_tr.animate.set_value(math.atan2(4.0, 3.0)), b_tr.animate.set_value(0.6), run_time=8.0, rate_func=smooth)
        self.wait(4.5)

        self.remove(sl_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Example 3x₁ + 4x₂ = 10 — Distance = 2 & x*=(1.2, 1.6)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Ví dụ bài học: 3x₁ + 4x₂ = 10  (d = 2, x* = (1.2, 1.6))", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("Cho a = (3, 4)ᵀ, b = 10, điểm gốc x₀ = (0, 0)ᵀ:", GOLD, 22),
            ("• Chuẩn pháp tuyến:  ‖a‖₂ = √(3² + 4²) = 5.", CYAN, 21),
            ("• Khoảng cách:  d(0, H) = |0 − 10| / 5 = 2.", MINT, 21),
            ("• Hình chiếu:  x* = (2/5)·(3, 4) = (1.2, 1.6)  ⇒  3(1.2)+4(1.6) = 10 ✓", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        O2 = np.array([-1.55, -1.25, 0.0])
        sc2 = 0.85

        def pt2(x, y):
            return O2 + np.array([x * sc2, y * sc2, 0.0])

        ax_x = Arrow(pt2(-0.6, 0), pt2(4.5, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.6), pt2(0, 4.0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        # Line 3x1 + 4x2 = 10 passes through (0, 2.5) and (10/3, 0) = (3.333, 0)
        hp_ex = Line(pt2(-0.5, 2.875), pt2(3.8, -0.35), color=CYAN, stroke_width=4.5)
        hp_lbl = Text("3x₁ + 4x₂ = 10", font=SANS, font_size=18, color=CYAN).move_to(pt2(3.15, 0.72))
        d_orig = Dot(pt2(0, 0), radius=0.09, color=WHITE)
        l_orig = Text("x₀=(0,0)", font=SANS, font_size=18, color=WHITE).next_to(d_orig, DL, buff=0.10)
        self.play(Create(ax_x), Create(ax_y), Create(hp_ex), FadeIn(hp_lbl), FadeIn(d_orig), FadeIn(l_orig), run_time=2.2)

        # Expanding circle from origin until it kisses H tangentially at radius r = 2.0!
        r_tr = ValueTracker(0.15)

        def make_kiss_circle():
            rv = r_tr.get_value()
            hit = abs(rv - 2.0) < 0.05
            col = GOLD if hit else MINT
            circ = Circle(radius=rv * sc2, color=col, fill_color=col, fill_opacity=0.12, stroke_width=3.5).move_to(pt2(0, 0))
            tip = pt2(rv * 0.6, rv * 0.8)
            seg = Arrow(pt2(0, 0), tip, buff=0, color=CORAL if not hit else GOLD, stroke_width=4.5)
            d_tip = Dot(tip, radius=0.095, color=GOLD if hit else WHITE)
            txt = Text(f"Bán kính r = {rv:.2f}  {' = d(x₀, H) = 2.00 ✓ TIẾP TUYẾN!' if hit else '< 2.00'}", font=SANS, font_size=19, color=col)
            if txt.width > 5.2:
                txt.scale_to_fit_width(5.2)
            txt.move_to([0, 2.85, 0])
            return VGroup(circ, seg, d_tip, txt)

        kiss_obj = always_redraw(make_kiss_circle)
        self.add(kiss_obj)
        self.play(r_tr.animate.set_value(2.0), run_time=14.0, rate_func=smooth)
        p_star_lbl = Text("x* = (1.2, 1.6) ✓", font=SANS, font_size=18, color=GOLD).next_to(pt2(1.2, 1.6), RIGHT, buff=0.22)
        # Normal vector a = (3,4) scaled from x*
        a_arr = Arrow(pt2(1.2, 1.6), pt2(1.2 + 0.9, 1.6 + 1.2), buff=0, color=CORAL, stroke_width=4.8)
        a_lbl = Text("a = (3, 4)", font=SANS, font_size=19, color=CORAL).next_to(a_arr.get_end(), RIGHT, buff=0.10)
        self.play(FadeIn(p_star_lbl), GrowArrow(a_arr), FadeIn(a_lbl), run_time=2.2)
        self.wait(8.5)
        self.play(r_tr.animate.set_value(0.5), run_time=5.0, rate_func=smooth)
        self.play(r_tr.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        self.wait(7.0)

        self.remove(kiss_obj)
        self.play(FadeOut(Group(cap2, card2, ax_x, ax_y, hp_ex, hp_lbl, d_orig, l_orig, p_star_lbl, a_arr, a_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): 3D Hyperplane x₁ − 2x₂ + x₃ = 4 (Example 2 from lesson)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Siêu phẳng trong ℝ³: x₁ − 2x₂ + x₃ = 4", color=LAVENDER, size=24, y=4.05)
        card3 = badge_box([
            ("Ví dụ 2 trong bài học · Mặt phẳng trong ℝ³ (dim = 3 − 1 = 2):", GOLD, 21),
            ("• Phương trình:  x₁ − 2x₂ + x₃ = 4  với pháp tuyến a = (1, −2, 1)ᵀ.", LAVENDER, 20),
            ("• Đi qua 3 giao điểm trục: (4,0,0), (0,−2,0), (0,0,4).", CYAN, 21),
            ("• Trong ℝⁿ, siêu phẳng luôn là tập affine đóng có chiều n − 1!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        az_tr = ValueTracker(0.5)
        # Scaled by 0.45 for clean 3D view
        q1 = np.array([1.8, 0.0, 0.0])
        q2 = np.array([0.0, -0.9, 0.0])
        q3 = np.array([0.0, 0.0, 1.8])
        qc = (q1 + q2 + q3) / 3.0
        n3 = np.array([1.0, -2.0, 1.0]) / math.sqrt(6.0)

        def make_3d_hp():
            R = rot_matrix(0.42, az_tr.get_value())

            def pr(v):
                rv = R @ v
                return np.array([rv[0] * 0.92, 0.35 + rv[1] * 0.92, 0.0])

            ax1 = Arrow(pr(np.zeros(3)), pr(np.array([2.2, 0, 0])), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
            ax2 = Arrow(pr(np.zeros(3)), pr(np.array([0, -1.6, 0])), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
            ax3 = Arrow(pr(np.zeros(3)), pr(np.array([0, 0, 2.2])), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
            tri = Polygon(pr(q1), pr(q2), pr(q3), color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.28, stroke_width=3.5)
            na = Arrow(pr(qc), pr(qc + n3 * 1.35), buff=0, color=CORAL, stroke_width=5.0)
            d1, d2, d3 = Dot(pr(q1), radius=0.085, color=GOLD), Dot(pr(q2), radius=0.085, color=CYAN), Dot(pr(q3), radius=0.085, color=MINT)
            return VGroup(ax1, ax2, ax3, tri, na, d1, d2, d3)

        hp3_obj = always_redraw(make_3d_hp)
        self.add(hp3_obj)
        self.play(az_tr.animate.set_value(0.5 + 2.2 * math.pi), run_time=34.0, rate_func=linear)
        self.wait(5.0)

        self.remove(hp3_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Machine Learning — SVM Max-Margin Decision Hyperplane
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Ứng dụng ML: Ranh giới SVM & Nơ-ron tuyến tính", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Vì sao siêu phẳng xuất hiện khắp nơi trong Khoa học Dữ liệu?", GOLD, 21),
            ("• Phân loại hai lớp (+1 và −1) bằng ranh giới aᵀx = b.", MINT, 21),
            ("• Độ rộng lề SVM tỷ lệ nghịch chuẩn pháp tuyến:  2 / ‖a‖₂!", CYAN, 21),
            ("• Trong tối ưu ràng buộc: ∇f(x*) song song với pháp tuyến a (Lagrange).", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        # Two clusters of points separated by rotating hyperplane locking onto max-margin!
        pos_pts = [[-1.6, 1.5], [-1.2, 2.0], [-0.5, 1.8], [-1.8, 0.8], [-0.9, 1.2]]
        neg_pts = [[1.6, -0.8], [1.2, -1.3], [0.5, -1.1], [1.8, -0.1], [0.9, -0.5]]
        dots_p = VGroup(*[Dot([x, y, 0], radius=0.10, color=MINT) for x, y in pos_pts])
        dots_n = VGroup(*[Dot([x, y, 0], radius=0.10, color=CORAL) for x, y in neg_pts])
        self.play(FadeIn(dots_p), FadeIn(dots_n), run_time=1.6)

        svm_tr = ValueTracker(0.25)

        def make_svm():
            ang = svm_tr.get_value()  # target 0.785 rad (45 deg)
            t_u = np.array([math.cos(ang), math.sin(ang), 0.0])
            n_u = np.array([-math.sin(ang), math.cos(ang), 0.0])
            mid = np.array([0.0, 0.35, 0.0])
            best = abs(ang - 0.785) < 0.06
            col = GOLD if best else SKY
            h_line = Line(mid - t_u * 2.5, mid + t_u * 2.5, color=col, stroke_width=4.5)
            m1 = DashedLine(mid + n_u * 0.75 - t_u * 2.3, mid + n_u * 0.75 + t_u * 2.3, color=MINT, stroke_opacity=0.65, stroke_width=2.4)
            m2 = DashedLine(mid - n_u * 0.75 - t_u * 2.3, mid - n_u * 0.75 + t_u * 2.3, color=CORAL, stroke_opacity=0.65, stroke_width=2.4)
            msg = "Lề cực đại (SVM): aᵀx = b ± 1 ✓" if best else "Đang xoay siêu phẳng tìm lề rộng nhất..."
            txt = stage_txt(msg, col=col, sz=20, y=2.85)
            return VGroup(h_line, m1, m2, txt)

        svm_obj = always_redraw(make_svm)
        self.add(svm_obj)
        self.play(svm_tr.animate.set_value(1.25), run_time=7.0, rate_func=smooth)
        self.play(svm_tr.animate.set_value(0.785), run_time=9.0, rate_func=smooth)
        self.wait(11.5)

        self.remove(svm_obj)
        self.play(FadeOut(Group(cap4, card4, dots_p, dots_n)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Siêu Phẳng & Nửa Không Gian", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Siêu phẳng:  H = {x ∈ ℝⁿ : aᵀx = b}  (a ≠ 0, chiều n − 1).", CYAN, 21),
            ("2. Nửa không gian:  aᵀx ≤ b  và  aᵀx ≥ b  (đều là tập lồi đóng).", GOLD, 21),
            ("3. Khoảng cách:  d(x₀, H) = |aᵀx₀ − b| / ‖a‖₂.", MINT, 21),
            ("4. Hình chiếu:  x* = x₀ − [(aᵀx₀ − b) / ‖a‖₂²] · a.", LAVENDER, 21),
            ("• Bài học 02-01-05 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
