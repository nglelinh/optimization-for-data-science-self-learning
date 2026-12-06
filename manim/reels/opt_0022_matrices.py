"""Manim 3D-neon reel (>= 3 min): Matrices, Linear Transformations & Solving Ax=b.
Lesson: 00-02-02 Matrices and Linear Transformations (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-02-02 ────────────────────────────────
A = np.array([[2.0, 1.0], [1.0, 2.0]])
B_RHS = np.array([4.0, 5.0])
DET_A = float(np.linalg.det(A))
A_INV = np.linalg.inv(A)
X_SOL = A_INV @ B_RHS
assert abs(DET_A - 3.0) < 1e-9
assert np.allclose(A_INV, np.array([[2.0, -1.0], [-1.0, 2.0]]) / 3.0)
assert np.allclose(X_SOL, [1.0, 2.0])
assert np.allclose(A @ X_SOL, B_RHS)

# Singular contrast matrix
B_SING = np.array([[2.0, 1.0], [4.0, 2.0]])
assert abs(float(np.linalg.det(B_SING))) < 1e-9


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


class OptMatrices(Scene):
    def construct(self):
        stars = make_starfield(90, seed=202)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~34s): Matrix as Space-Warping Machine A = [[2,1],[1,2]]
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · ĐẠI SỐ TUYẾN TÍNH CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ma trận & Biến đổi", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tuyến tính T(x) = Ax", size=46, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Ma trận A = [[2, 1], [1, 2]] biến hình mặt phẳng ℝ²", color=SKY, size=25, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        orig = np.array([0.0, 0.35, 0.0])
        sc = 0.68
        t_tr = ValueTracker(0.0)

        def make_warped_plane():
            t = t_tr.get_value()
            M = (1 - t) * np.eye(2) + t * A
            g = VGroup()
            # Transformed grid lines
            for k in range(-2, 3):
                p1 = M @ np.array([k, -2.0])
                p2 = M @ np.array([k, 2.0])
                g.add(Line(orig + np.array([p1[0] * sc, p1[1] * sc, 0]), orig + np.array([p2[0] * sc, p2[1] * sc, 0]), color=TEAL, stroke_opacity=0.38, stroke_width=1.6))
                q1 = M @ np.array([-2.0, k])
                q2 = M @ np.array([2.0, k])
                g.add(Line(orig + np.array([q1[0] * sc, q1[1] * sc, 0]), orig + np.array([q2[0] * sc, q2[1] * sc, 0]), color=SKY, stroke_opacity=0.38, stroke_width=1.6))
            # Unit circle -> Ellipse
            ths = np.linspace(0, 2 * math.pi, 72)
            c_pts = [orig + np.array([(M @ np.array([math.cos(a), math.sin(a)]))[0] * sc, (M @ np.array([math.cos(a), math.sin(a)]))[1] * sc, 0]) for a in ths]
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(c_pts))
            # Unit square -> Parallelogram
            sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], dtype=float)
            sq_t = [orig + np.array([(M @ v)[0] * sc, (M @ v)[1] * sc, 0]) for v in sq]
            g.add(Polygon(*sq_t, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.6))
            # Basis arrows Ae1, Ae2
            ae1 = M @ np.array([1.0, 0.0])
            ae2 = M @ np.array([0.0, 1.0])
            g.add(Arrow(orig, orig + np.array([ae1[0] * sc, ae1[1] * sc, 0]), buff=0, color=CYAN, stroke_width=5.5))
            g.add(Arrow(orig, orig + np.array([ae2[0] * sc, ae2[1] * sc, 0]), buff=0, color=MINT, stroke_width=5.5))
            det_cur = float(np.linalg.det(M))
            lbl = Text(f"Hệ số diện tích |det(M)| = {abs(det_cur):.2f}", font=SANS, font_size=22, color=GOLD).move_to([0, 3.05, 0])
            g.add(lbl)
            return g

        warp_dyn = always_redraw(make_warped_plane)
        card1 = badge_box([
            ("Ma trận không chỉ là bảng số — nó là phép biến hình!", GOLD, 23),
            ("• Cột 1 là ảnh của e₁:  Ae₁ = (2, 1)ᵀ  (mũi tên xanh lam).", CYAN, 21),
            ("• Cột 2 là ảnh của e₂:  Ae₂ = (1, 2)ᵀ  (mũi tên xanh lá).", MINT, 21),
            ("• Hình tròn đơn vị biến thành Ellipsoid (hồng) đều đặn.", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.add(warp_dyn)
        self.play(FadeIn(card1, shift=UP * 0.15), run_time=1.4)
        self.wait(2.5)
        self.play(t_tr.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(6.0)
        self.play(t_tr.animate.set_value(0.0), run_time=5.5, rate_func=smooth)
        self.play(t_tr.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        self.wait(1.5)

        self.remove(warp_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Determinant = Volume Factor vs Singular Collapse
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Định thức det(A) = 3 vs Sụp chiều det(B) = 0", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Khi nào ma trận khả nghịch (không mất thông tin)?", GOLD, 23),
            ("• A = [[2,1],[1,2]]:  det(A) = 2·2 − 1·1 = 3 ≠ 0 ⇒ rank = 2.", MINT, 21),
            ("• B = [[2,1],[4,2]]:  det(B) = 2·2 − 1·4 = 0 ⇒ ép phẳng thành đường!", CORAL, 21),
            ("• Khi det = 0, không gian hạch N(B) ≠ {0} ⇒ không có nghịch đảo.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        sing_tr = ValueTracker(0.0)  # 0 = I -> 1 = B_SING (collapse!)

        def make_collapse():
            t = sing_tr.get_value()
            M = (1 - t) * np.eye(2) + t * np.array([[1.4, 0.7], [1.4, 0.7]])
            g = VGroup()
            for k in range(-2, 3):
                p1 = M @ np.array([k, -1.6])
                p2 = M @ np.array([k, 1.6])
                g.add(Line(orig + np.array([p1[0] * sc, p1[1] * sc, 0]), orig + np.array([p2[0] * sc, p2[1] * sc, 0]), color=CORAL, stroke_opacity=0.55, stroke_width=2.0))
                q1 = M @ np.array([-1.6, k])
                q2 = M @ np.array([1.6, k])
                g.add(Line(orig + np.array([q1[0] * sc, q1[1] * sc, 0]), orig + np.array([q2[0] * sc, q2[1] * sc, 0]), color=PINK, stroke_opacity=0.55, stroke_width=2.0))
            sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], dtype=float)
            sq_t = [orig + np.array([(M @ v)[0] * sc, (M @ v)[1] * sc, 0]) for v in sq]
            g.add(Polygon(*sq_t, color=GOLD, fill_color=GOLD, fill_opacity=0.25 * (1 - t) + 0.05, stroke_width=2.5))
            # Null-space vector (-1, 2) shrinking to 0
            nv = M @ np.array([-0.8, 1.6])
            if np.linalg.norm(nv) > 0.08:
                g.add(Arrow(orig, orig + np.array([nv[0] * sc, nv[1] * sc, 0]), buff=0, color=CYAN, stroke_width=4.8))
            det_v = float(np.linalg.det(M))
            col_d = MINT if abs(det_v) > 0.15 else CORAL
            txt = Text(f"det(M) = {det_v:.2f}  ·  {'Khả nghịch' if abs(det_v) > 0.15 else 'SUY BIẾN (diện tích = 0!)'}", font=SANS, font_size=22, color=col_d).move_to([0, 3.05, 0])
            g.add(txt)
            return g

        col_dyn = always_redraw(make_collapse)
        self.add(col_dyn)
        self.wait(2.5)
        self.play(sing_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(10.0)
        self.play(sing_tr.animate.set_value(0.0), run_time=7.0, rate_func=smooth)
        self.play(sing_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(col_dyn)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Solving Ax = b with A⁻¹ & Column Combination
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Giải hệ Ax = b qua A⁻¹ và Tổ hợp cột", color=CYAN, size=25, y=4.05)
        card3 = badge_box([
            ("Ví dụ bài học:  A = [[2,1],[1,2]],   b = (4, 5)ᵀ", GOLD, 23),
            ("• Nghịch đảo:  A⁻¹ = (1/3) [[2, −1], [−1, 2]]", CYAN, 21),
            ("• Nghiệm duy nhất:  x = A⁻¹b = (1/3)(3, 6)ᵀ = (1, 2)ᵀ", MINT, 21),
            ("• Kiểm tra tổ hợp cột:  1·(2, 1)ᵀ + 2·(1, 2)ᵀ = (4, 5)ᵀ = b ✓", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(x, y):
            return np.array([-2.2 + x * 0.82, -1.75 + y * 0.82, 0.0])

        ax_h = Line(pt3(-0.5, 0), pt3(5.2, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ax_v = Line(pt3(0, -0.5), pt3(0, 5.4), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        self.play(Create(ax_h), Create(ax_v), run_time=1.2)

        # Show b = (4, 5) first
        b_arr = Arrow(pt3(0, 0), pt3(4, 5), buff=0, color=GOLD, stroke_width=5.5)
        b_lbl = Text("b = (4, 5)ᵀ", font=SANS, font_size=22, color=GOLD).next_to(pt3(4, 5), RIGHT, buff=0.12)
        self.play(GrowArrow(b_arr), FadeIn(b_lbl), run_time=2.0)
        self.wait(3.0)

        # Show x = A^-1 b = (1, 2)
        x_arr = Arrow(pt3(0, 0), pt3(1, 2), buff=0, color=PINK, stroke_width=5.0)
        x_lbl = Text("x = A⁻¹b = (1, 2)ᵀ", font=SANS, font_size=21, color=PINK).next_to(pt3(1, 2), LEFT, buff=0.14)
        self.play(GrowArrow(x_arr), FadeIn(x_lbl), run_time=2.2)
        self.wait(4.0)

        # Build b via column combination: 1 * (2,1) + 2 * (1,2)
        c1_arr = Arrow(pt3(0, 0), pt3(2, 1), buff=0, color=CYAN, stroke_width=5.0)
        c1_lbl = Text("1 · a₁ = (2, 1)ᵀ", font=SANS, font_size=20, color=CYAN).next_to(pt3(2, 1), DOWN, buff=0.14)
        c2a_arr = Arrow(pt3(2, 1), pt3(3, 3), buff=0, color=MINT, stroke_width=5.0)
        c2b_arr = Arrow(pt3(3, 3), pt3(4, 5), buff=0, color=MINT, stroke_width=5.0)
        c2_lbl = Text("+ 2 · a₂ = (2, 4)ᵀ", font=SANS, font_size=20, color=MINT).next_to(pt3(3.3, 2.8), RIGHT, buff=0.16)

        self.play(GrowArrow(c1_arr), FadeIn(c1_lbl), run_time=2.8)
        self.wait(3.5)
        self.play(GrowArrow(c2a_arr), run_time=2.5)
        self.play(GrowArrow(c2b_arr), FadeIn(c2_lbl), run_time=2.5)

        hit_ring = Circle(radius=0.22, color=MINT, stroke_width=3.5).move_to(pt3(4, 5))
        ok_txt = Text("Khớp chính xác b = (4, 5)ᵀ!", font=SANS, font_size=22, color=MINT).move_to([0, 3.05, 0])
        self.play(Create(hit_ring), FadeIn(ok_txt), run_time=1.8)
        self.wait(17.5)

        self.play(FadeOut(Group(cap3, card3, ax_h, ax_v, b_arr, b_lbl, x_arr, x_lbl, c1_arr, c1_lbl, c2a_arr, c2b_arr, c2_lbl, hit_ring, ok_txt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Gallery of 2D Transformations (Scale, Rotate, Reflect, Shear)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · 4 phép biến đổi 2D cơ bản trong Tối ưu hóa", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Mọi ma trận đều phân rã thành các phép biến đổi sơ cấp:", GOLD, 23),
            ("• Co giãn S = diag(s_x, s_y): kéo dài/nén trục tọa độ.", CYAN, 21),
            ("• Quay R(θ) & Phản xạ F: bảo toàn độ dài (trực giao).", MINT, 21),
            ("• Trượt ngang H_k: giữ diện tích det = 1, bẻ nghiêng lưới.", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Live morphing house/arrow polygon through 4 transformations
        shape_base = np.array([[-0.8, -0.8], [0.8, -0.8], [0.8, 0.5], [0.0, 1.15], [-0.8, 0.5]], dtype=float)
        mat_tr = ValueTracker(0.0)  # 0..1 Scale, 1..2 Rotate 90, 2..3 Reflect y=x, 3..4 Shear k=0.9

        M_LIST = [
            np.eye(2),
            np.array([[1.45, 0.0], [0.0, 0.72]]),
            np.array([[0.0, -1.0], [1.0, 0.0]]),
            np.array([[0.0, 1.0], [1.0, 0.0]]),
            np.array([[1.0, 0.85], [0.0, 1.0]]),
        ]
        LABELS_M = [
            ("Ma trận đơn vị I", WHITE),
            ("Co giãn  S = diag(1.45, 0.72)", CYAN),
            ("Quay 90°  R(90°) = [[0,−1],[1,0]]", MINT),
            ("Phản xạ y = x  F = [[0,1],[1,0]]", GOLD),
            ("Trượt ngang  H = [[1, 0.85],[0, 1]]", PINK),
        ]

        def make_gallery():
            u = mat_tr.get_value()
            idx = min(int(u), 3)
            frac = u - idx
            M = (1 - frac) * M_LIST[idx] + frac * M_LIST[idx + 1]
            lbl_i = min(int(round(u)), 4)
            txt_s, col = LABELS_M[lbl_i]
            pts = [orig + np.array([(M @ p)[0] * 1.05, (M @ p)[1] * 1.05, 0.0]) for p in shape_base]
            poly = Polygon(*pts, color=col, fill_color=col, fill_opacity=0.20, stroke_width=3.8)
            e1 = M @ np.array([1.2, 0.0])
            e2 = M @ np.array([0.0, 1.2])
            a1 = Arrow(orig, orig + np.array([e1[0] * 1.05, e1[1] * 1.05, 0]), buff=0, color=CYAN, stroke_width=4.5)
            a2 = Arrow(orig, orig + np.array([e2[0] * 1.05, e2[1] * 1.05, 0]), buff=0, color=MINT, stroke_width=4.5)
            lbl = Text(txt_s, font=SANS, font_size=23, color=col).move_to([0, 3.05, 0])
            return VGroup(poly, a1, a2, lbl)

        gal_dyn = always_redraw(make_gallery)
        self.add(gal_dyn)
        for target in (1.0, 2.0, 3.0, 4.0):
            self.play(mat_tr.animate.set_value(target), run_time=5.5, rate_func=smooth)
            self.wait(3.5)

        self.remove(gal_dyn)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~23s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ma trận & Phép biến đổi Tuyến tính", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Cột j của A là ảnh Ae_j của vector cơ sở chuẩn.", CYAN, 22),
            ("2. |det(A)| đo hệ số phóng đại thể tích; det(A) ≠ 0 ⇔ khả nghịch.", GOLD, 22),
            ("3. Giải Ax = b ⇔ tìm trọng số tổ hợp các cột của A tạo ra b.", MINT, 22),
            ("4. Dạng toàn phương xᵀQx & rủi ro danh mục wᵀΣw dùng ma trận đối xứng.", PINK, 21),
            ("• Bài học 00-02-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
