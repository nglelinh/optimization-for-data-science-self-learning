"""Manim 3D-neon reel (>= 3 min): Eigenvalues, Eigenvectors, Condition Number & Gershgorin.
Lesson: 00-02-03 Eigenvalues and Eigenvectors (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-02-03 ────────────────────────────────
# Hessian H = [[5, 2], [2, 2]] => lambda_1 = 6 (v1 = (2,1)), lambda_2 = 1 (v2 = (-1,2))
H = np.array([[5.0, 2.0], [2.0, 2.0]])
TR_H = float(np.trace(H))
DET_H = float(np.linalg.det(H))
V1 = np.array([2.0, 1.0])
V2 = np.array([-1.0, 2.0])
assert abs(TR_H - 7.0) < 1e-9
assert abs(DET_H - 6.0) < 1e-9
assert np.allclose(H @ V1, 6.0 * V1)
assert np.allclose(H @ V2, 1.0 * V2)
assert abs(float(V1 @ V2)) < 1e-9
KAPPA = 6.0 / 1.0
assert abs(KAPPA - 6.0) < 1e-9

# Gershgorin 3x3 matrix from lesson
A_G = np.array([[4.0, 0.3, 0.2], [0.3, 5.0, 0.1], [0.2, 0.1, 3.0]])
EIGS_AG = np.sort(np.linalg.eigvalsh(A_G))
assert np.all(EIGS_AG > 2.7) and np.all(EIGS_AG < 5.4)

# Exact GD iterates on f(x) = 1/2 x^T H x with step eta = 0.285 (< 2/6 = 0.333)
X0 = np.array([0.55, -1.65])
GD_PATH = [X0.copy()]
xk = X0.copy()
for _ in range(16):
    xk = xk - 0.285 * (H @ xk)
    GD_PATH.append(xk.copy())
assert np.linalg.norm(GD_PATH[-1]) < 0.15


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


class OptEigen(Scene):
    def construct(self):
        stars = make_starfield(90, seed=203)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): 360° Vector Sweep — Discovering the 2 Eigen-axes
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · ĐẠI SỐ TUYẾN TÍNH CHO TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Giá trị riêng & Vector riêng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Phổ Hessian & Chỉ số κ", size=44, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Tìm hướng KHÔNG BỊ XOAY dưới H = [[5, 2], [2, 2]]", color=SKY, size=25, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        orig = np.array([0.0, 0.35, 0.0])
        sc = 0.42  # lambda_1 = 6 -> 2.52 fits nicely inside stage
        u_circ = Circle(radius=1.0 * sc, color=WHITE, stroke_opacity=0.28, stroke_width=1.8).move_to(orig)

        # Image ellipse of unit circle under H
        ths = np.linspace(0, 2 * math.pi, 90)
        img_pts = [orig + np.array([(H @ np.array([math.cos(t), math.sin(t)]))[0] * sc, (H @ np.array([math.cos(t), math.sin(t)]))[1] * sc, 0]) for t in ths]
        img_ell = VMobject(color=LAVENDER, stroke_width=2.2, stroke_opacity=0.55).set_points_smoothly(img_pts)

        # Faint dashed eigenlines
        e1_u = V1 / np.linalg.norm(V1)
        e2_u = V2 / np.linalg.norm(V2)
        el1 = DashedLine(orig - np.array([e1_u[0] * 2.6, e1_u[1] * 2.6, 0]), orig + np.array([e1_u[0] * 2.6, e1_u[1] * 2.6, 0]), color=GOLD, stroke_opacity=0.45, stroke_width=2.0)
        el2 = DashedLine(orig - np.array([e2_u[0] * 1.8, e2_u[1] * 1.8, 0]), orig + np.array([e2_u[0] * 1.8, e2_u[1] * 1.8, 0]), color=CYAN, stroke_opacity=0.45, stroke_width=2.0)

        card1 = badge_box([
            ("Phương trình đặc trưng:  H v = λ v", GOLD, 23),
            ("• Hầu hết vector u (trắng) bị H xoay lệch thành Hu (hồng).", WHITE, 21),
            ("• Trục riêng v₁ = (2, 1)ᵀ: kéo dài ĐÚNG λ₁ = 6 lần!", GOLD, 21),
            ("• Trục riêng v₂ = (−1, 2)ᵀ: giữ nguyên λ₂ = 1 lần, vuông góc v₁!", CYAN, 21),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(Create(u_circ), Create(img_ell), Create(el1), Create(el2), FadeIn(card1), run_time=2.0)

        ang1 = math.atan2(V1[1], V1[0])
        ang2 = math.atan2(V2[1], V2[0])
        th_tr = ValueTracker(0.0)

        def make_eigen_sweep():
            a = th_tr.get_value()
            u = np.array([math.cos(a), math.sin(a)])
            hu = H @ u
            hu_norm = float(np.linalg.norm(hu))
            cross = abs(u[0] * hu[1] - u[1] * hu[0]) / (hu_norm + 1e-9)
            aligned = cross < 0.08
            col_hu = (GOLD if hu_norm > 3.5 else CYAN) if aligned else PINK
            g = VGroup()
            g.add(Arrow(orig, orig + np.array([hu[0] * sc, hu[1] * sc, 0]), buff=0, color=col_hu, stroke_width=6.0 if aligned else 4.5))
            g.add(Arrow(orig, orig + np.array([u[0] * sc, u[1] * sc, 0]), buff=0, color=WHITE, stroke_width=4.5))
            status = f"TRÙNG PHƯƠNG! λ = {hu_norm:.1f}" if aligned else f"Bị xoay lệch · ‖Hu‖ = {hu_norm:.2f}"
            txt = Text(status, font=SANS, font_size=22, color=col_hu).move_to([0, 3.05, 0])
            g.add(txt)
            return g

        sw_dyn = always_redraw(make_eigen_sweep)
        self.add(sw_dyn)
        self.play(th_tr.animate.set_value(ang1), run_time=4.0)
        self.wait(3.5)
        self.play(th_tr.animate.set_value(ang2), run_time=6.0)
        self.wait(3.5)
        self.play(th_tr.animate.set_value(2.0 * math.pi + ang1), run_time=12.0, rate_func=linear)
        self.wait(2.5)

        self.remove(sw_dyn)
        self.play(FadeOut(Group(cap1, card1, u_circ, img_ell, el1, el2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Spectral Theorem H = Q Λ Qᵀ & Trace/Det Check
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Định lý Phổ H = Q Λ Qᵀ cho ma trận đối xứng", color=CYAN, size=25, y=4.05)
        card2 = badge_box([
            ("Kiểm tra nhanh bằng Vết (tr) & Định thức (det):", GOLD, 23),
            ("• tr(H) = 5 + 2 = 7 = λ₁ + λ₂   |   det(H) = 10 − 4 = 6 = λ₁·λ₂", CYAN, 21),
            ("• Đa thức đặc trưng:  (λ − 6)(λ − 1) = 0  ⇒  λ₁ = 6, λ₂ = 1", WHITE, 21),
            ("• Vì H = Hᵀ: hai trục riêng trực giao v₁ᵀv₂ = 0 (góc 90° chuẩn)!", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Animate Q^T (rotate to axes) -> Lambda (stretch 6x, 1x) -> Q (rotate back)
        Q = np.column_stack([e1_u, e2_u])
        step_tr = ValueTracker(0.0)  # 0->1: Q^T, 1->2: Lambda*Q^T, 2->3: Q*Lambda*Q^T

        def rot2(theta):
            return np.array([[math.cos(theta), -math.sin(theta)], [math.sin(theta), math.cos(theta)]])

        def make_spectral():
            s = step_tr.get_value()
            if s <= 1.0:
                M = rot2(-ang1 * s)
                lbl = "Bước 1 · Qᵀ : xoay về hệ trục riêng"
                col = SKY
            elif s <= 2.0:
                f = s - 1.0
                D = np.diag([1.0 + f * 2.2, 1.0 + f * 0.0])  # visual scale 3.2x vs 1x
                M = D @ rot2(-ang1)
                lbl = "Bước 2 · Λ : chỉ kéo giãn dọc trục (λ₁=6, λ₂=1)"
                col = GOLD
            else:
                f = s - 2.0
                D = np.diag([3.2, 1.0])
                M = rot2(ang1 * f) @ D @ rot2(-ang1)
                lbl = "Bước 3 · Q : xoay trả về không gian gốc = H!"
                col = MINT
            g = VGroup()
            pts = [orig + np.array([(M @ np.array([math.cos(t), math.sin(t)]))[0] * 0.72, (M @ np.array([math.cos(t), math.sin(t)]))[1] * 0.72, 0]) for t in ths]
            g.add(VMobject(color=col, stroke_width=4.0, fill_color=col, fill_opacity=0.14).set_points_smoothly(pts))
            # Track v1 and v2 images
            p1 = M @ e1_u * 0.72
            p2 = M @ e2_u * 0.72
            g.add(Arrow(orig, orig + np.array([p1[0], p1[1], 0]), buff=0, color=GOLD, stroke_width=5.2))
            g.add(Arrow(orig, orig + np.array([p2[0], p2[1], 0]), buff=0, color=CYAN, stroke_width=5.2))
            g.add(Text(lbl, font=SANS, font_size=22, color=col).move_to([0, 3.05, 0]))
            return g

        spec_dyn = always_redraw(make_spectral)
        self.add(spec_dyn)
        self.wait(2.5)
        self.play(step_tr.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        self.wait(4.5)
        self.play(step_tr.animate.set_value(2.0), run_time=9.0, rate_func=smooth)
        self.wait(4.5)
        self.play(step_tr.animate.set_value(3.0), run_time=8.0, rate_func=smooth)
        self.wait(5.0)

        self.remove(spec_dyn)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Condition Number κ = λmax/λmin & GD Zig-Zag Race
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Chỉ số điều kiện κ = λ_max / λ_min & Gradient Descent", color=CORAL, size=24, y=4.05)
        card3 = badge_box([
            ("Vì sao phổ Hessian quyết định tốc độ hội tụ?", GOLD, 23),
            ("• Trái (κ = 1): đường mức hình tròn → GD đi THẲNG vào tâm!", MINT, 21),
            ("• Phải (κ = 6, H = [[5,2],[2,2]]): thung lũng dẹt → GD zíc-zắc!", CORAL, 21),
            ("• κ càng lớn (thung lũng càng hẹp), GD càng dao động mạnh!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        lc = np.array([-1.65, 0.25, 0.0])
        rc = np.array([1.65, 0.25, 0.0])
        # Left: isotropic circles (kappa = 1)
        l_group = VGroup(Text("κ = 1 (Tròn đều)", font=SANS, font_size=22, color=MINT).move_to(lc + UP * 2.25))
        for r in (0.35, 0.72, 1.12, 1.48):
            l_group.add(Circle(radius=r, color=MINT, stroke_opacity=0.45, stroke_width=1.8).move_to(lc))
        l_group.add(Dot(lc, radius=0.07, color=GOLD))

        # Right: exact ellipses 1/2 x^T H x = c (kappa = 6)
        r_group = VGroup(Text("κ = 6 (Thung lũng dẹt)", font=SANS, font_size=22, color=CORAL).move_to(rc + UP * 2.25))
        evals, evecs = np.linalg.eigh(H)
        for cv in (0.25, 0.9, 2.2, 4.0):
            y0 = np.sqrt(2.0 * cv / evals[0]) * np.cos(ths)
            y1 = np.sqrt(2.0 * cv / evals[1]) * np.sin(ths)
            xy = (evecs @ np.stack([y0, y1], axis=0)).T
            pts = [rc + np.array([q[0] * 0.72, q[1] * 0.72, 0]) for q in xy]
            r_group.add(VMobject(color=CORAL, stroke_opacity=0.50, stroke_width=1.8).set_points_smoothly(pts))
        r_group.add(Dot(rc, radius=0.07, color=GOLD))

        self.play(FadeIn(l_group), FadeIn(r_group), run_time=2.0)

        # Left GD: 1-2 direct steps
        l_pts = [lc + np.array([0.85, -1.05, 0]), lc + np.array([0.25, -0.31, 0]), lc]
        l_path = VMobject(color=MINT, stroke_width=4.0).set_points_as_corners(l_pts)
        l_dot = Dot(l_pts[0], radius=0.09, color=WHITE)

        # Right GD: exact numpy zig-zag iterates from GD_PATH
        r_pts = [rc + np.array([q[0] * 0.72, q[1] * 0.72, 0]) for q in GD_PATH]
        r_path = VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(r_pts)
        r_dot = Dot(r_pts[0], radius=0.09, color=WHITE)

        self.play(FadeIn(l_dot), FadeIn(r_dot), run_time=0.8)
        self.play(
            Create(l_path), MoveAlongPath(l_dot, l_path),
            run_time=3.5,
        )
        ok_l = Text("2 bước xong!", font=SANS, font_size=20, color=MINT).move_to(lc + DOWN * 1.95)
        self.play(FadeIn(ok_l), run_time=0.8)

        self.play(
            Create(r_path), MoveAlongPath(r_dot, r_path),
            run_time=16.0, rate_func=linear,
        )
        ok_r = Text("16 bước zíc-zắc!", font=SANS, font_size=20, color=CORAL).move_to(rc + DOWN * 1.95)
        self.play(FadeIn(ok_r), run_time=0.8)
        self.wait(19.0)

        self.play(FadeOut(Group(cap3, card3, l_group, r_group, l_path, l_dot, ok_l, r_path, r_dot, ok_r)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Gershgorin Disks — Instant Positive-Definite Check
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Đĩa Gershgorin: Kiểm tra A ≻ 0 không cần giải bậc 3", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Ví dụ bài học:  A = [[4, 0.3, 0.2], [0.3, 5, 0.1], [0.2, 0.1, 3]]", GOLD, 22),
            ("• D₁: tâm 4, r = 0.5 ⇒ [3.5, 4.5]  |  D₂: tâm 5, r = 0.4 ⇒ [4.6, 5.4]", CYAN, 20),
            ("• D₃: tâm 3, r = 0.3 ⇒ [2.7, 3.3]  (mọi đĩa đều > 0!)", MINT, 21),
            ("⇒ Mọi λᵢ ∈ [2.7, 5.4] > 0  ⇒  A ≻ 0 ngay lập tức!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Complex plane (Re vs Im) around Re in [0, 6.2]
        def ptg(re, im):
            return np.array([-2.55 + re * 0.85, 0.25 + im * 0.85, 0.0])

        re_ax = Arrow(ptg(-0.3, 0), ptg(6.3, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        im_ax = Arrow(ptg(0, -1.8), ptg(0, 1.8), buff=0, color=CORAL, stroke_opacity=0.65, stroke_width=2.4)
        lbl_re = Text("Trục thực (λ)", font=SANS, font_size=19, color=WHITE).next_to(re_ax.get_end(), DOWN, buff=0.14)
        lbl_im = Text("Re = 0", font=SANS, font_size=19, color=CORAL).next_to(im_ax.get_end(), RIGHT, buff=0.12)

        ticks = VGroup()
        for xv in range(0, 7):
            p = ptg(xv, 0)
            ticks.add(Line(p + DOWN * 0.08, p + UP * 0.08, color=WHITE, stroke_opacity=0.5))
            ticks.add(Text(str(xv), font=SANS, font_size=17, color=WHITE).next_to(p, DOWN, buff=0.16))

        self.play(Create(re_ax), Create(im_ax), FadeIn(lbl_re), FadeIn(lbl_im), FadeIn(ticks), run_time=2.0)

        disks = [
            (3.0, 0.3, MINT, "D₃ (3 ± 0.3)"),
            (4.0, 0.5, CYAN, "D₁ (4 ± 0.5)"),
            (5.0, 0.4, GOLD, "D₂ (5 ± 0.4)"),
        ]
        disk_objs = VGroup()
        for idx, (c, r, col, name) in enumerate(disks):
            circ = Circle(radius=r * 0.85, color=col, fill_color=col, fill_opacity=0.22, stroke_width=3.2).move_to(ptg(c, 0))
            lbl = Text(name, font=SANS, font_size=19, color=col).next_to(circ, UP if idx != 1 else DOWN, buff=0.35)
            disk_objs.add(circ, lbl)
            self.play(GrowFromCenter(circ), FadeIn(lbl), run_time=2.2)
            self.wait(1.5)

        # Reveal exact eigenvalues inside each disk!
        eig_dots = VGroup()
        for ev in EIGS_AG:
            d = Dot(ptg(ev, 0), radius=0.09, color=WHITE)
            ring = Circle(radius=0.16, color=PINK, stroke_width=2.6).move_to(ptg(ev, 0))
            eig_dots.add(d, ring)
        eig_note = Text(
            f"Trị riêng thực: {EIGS_AG[0]:.2f}, {EIGS_AG[1]:.2f}, {EIGS_AG[2]:.2f} ∈ [2.7, 5.4]",
            font=SANS, font_size=21, color=PINK,
        ).move_to([0, 2.95, 0])
        self.play(FadeIn(eig_dots), FadeIn(eig_note), run_time=2.2)
        self.wait(19.5)

        self.play(FadeOut(Group(cap4, card4, re_ax, im_ax, lbl_re, lbl_im, ticks, disk_objs, eig_dots, eig_note)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~23s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Phổ giá trị riêng trong Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Hv = λv: vector riêng giữ nguyên phương, trị riêng là hệ số co giãn.", CYAN, 22),
            ("2. Ma trận đối xứng H = QΛQᵀ: trị riêng thực, trục riêng trực giao.", GOLD, 22),
            ("3. Mọi λᵢ > 0 ⇔ H ≻ 0 (hàm lồi mạnh, cực tiểu duy nhất).", MINT, 22),
            ("4. Chỉ số κ = λ_max/λ_min quyết định độ zíc-zắc của Gradient Descent.", CORAL, 21),
            ("• Bài học 00-02-03 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
