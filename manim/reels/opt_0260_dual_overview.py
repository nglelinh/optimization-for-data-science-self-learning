"""Manim 3D-neon reel (>= 3 min): Dual Cones & Generalized Inequalities Overview.
Lesson: 02-06 Dual cones and generalized inequalities (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-06 ──────────────────────────────────
# Dual witness test on K = R_+^2 (self-dual: K* = R_+^2)
X_VALID = np.array([2.0, 3.0])
X_INVALID = np.array([2.0, -1.0])
LAM_WITNESS = np.array([0.0, 1.0])
assert float(LAM_WITNESS @ X_VALID) == 3.0 >= 0.0
assert float(LAM_WITNESS @ X_INVALID) == -1.0 < 0.0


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


class OptDualOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=260)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · THẾ GIỚI GƯƠNG ĐỐI NGẪU", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hình nón đối ngẫu K*", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nhân chứng đối ngẫu & Tự đối ngẫu", size=34, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Acute-Angle Definition K* = {y : y^T x >= 0, ∀x ∈ K}
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Thế giới gương K* = {y : yᵀx ≥ 0 với mọi x ∈ K}", color=CYAN, size=23, y=4.05)
        card1 = badge_box([
            ("Định nghĩa hình học qua góc nhọn (≤ 90°):", GOLD, 22),
            ("• y ∈ K* ⇔ y tạo góc ≤ 90° với MỌI tia x trong K (yᵀx ≥ 0).", WHITE, 20),
            ("• Dù K có lồi hay không, K* LUÔN là hình nón lồi đóng!", MINT, 20),
            ("• Vì K* = ⋂_{x∈K} {y : xᵀy ≥ 0} (giao vô số nửa không gian).", CYAN, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Cone K: angles from 25 deg to 75 deg -> Dual cone K*: from -15 deg to 115 deg!
        k_a1 = math.radians(25.0)
        k_a2 = math.radians(75.0)
        d_a1 = k_a2 - math.pi / 2.0  # -15 deg
        d_a2 = k_a1 + math.pi / 2.0  # 115 deg
        r_c = 2.15

        def sector_poly(a1, a2, r, col, op):
            pts = [orig] + [orig + np.array([r * math.cos(t), r * math.sin(t), 0]) for t in np.linspace(a1, a2, 32)]
            return Polygon(*pts, color=col, fill_color=col, fill_opacity=op, stroke_width=2.8)

        cone_k = sector_poly(k_a1, k_a2, r_c, CYAN, 0.30)
        cone_ks = sector_poly(d_a1, d_a2, r_c * 0.96, GOLD, 0.14)
        lbl_k = Text("K", font=SANS, font_size=26, color=CYAN).move_to(orig + np.array([1.35 * math.cos(0.87), 1.35 * math.sin(0.87), 0]))
        lbl_ks = Text("K*", font=SANS, font_size=26, color=GOLD).move_to(orig + np.array([1.75 * math.cos(math.radians(102)), 1.75 * math.sin(math.radians(102)), 0]))

        self.play(FadeIn(cone_k), FadeIn(lbl_k), run_time=1.8)
        self.play(FadeIn(cone_ks), FadeIn(lbl_ks), run_time=1.8)

        # Sweep test vector y 360 deg around origin
        y_tr = ValueTracker(math.radians(-60.0))

        def make_y_sweep():
            a = y_tr.get_value()
            u = np.array([math.cos(a), math.sin(a)])
            # Check dot product with both boundary rays of K
            r1 = np.array([math.cos(k_a1), math.sin(k_a1)])
            r2 = np.array([math.cos(k_a2), math.sin(k_a2)])
            min_dot = min(float(u @ r1), float(u @ r2))
            inside = min_dot >= -1e-4
            col = MINT if inside else CORAL
            py = orig + np.array([u[0] * 1.95, u[1] * 1.95, 0])
            arr = Arrow(orig, py, buff=0, color=col, stroke_width=5.0)
            # Perpendicular line y^T x = 0
            perp = np.array([-u[1], u[0], 0.0]) * 2.3
            hp = DashedLine(orig - perp, orig + perp, color=col, stroke_width=2.2, stroke_opacity=0.65)
            msg = f"min(yᵀx) = {min_dot:+.2f} ≥ 0  ⇒  y ∈ K* ✓" if inside else f"min(yᵀx) = {min_dot:+.2f} < 0  ⇒  y ∉ K* ✗"
            txt = Text(msg, font=SANS, font_size=20, color=col).move_to([0, 2.85, 0])
            return VGroup(hp, arr, Dot(py, color=col, radius=0.08), txt)

        y_dyn = always_redraw(make_y_sweep)
        self.add(y_dyn)
        self.play(y_tr.animate.set_value(math.radians(300.0)), run_time=24.0, rate_func=linear)
        self.play(y_tr.animate.set_value(math.radians(410.0)), run_time=7.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(y_dyn)
        self.play(FadeOut(Group(cap1, card1, cone_k, cone_ks, lbl_k, lbl_ks)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Dual Witness Certificate (Exact Lesson Example!)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Nhân chứng đối ngẫu kiểm tra x ∈ K (Ví dụ bài học)", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("Trên K = K* = ℝ₊²:   x ∈ K  ⇔  λᵀx ≥ 0 với mọi λ ∈ K*:", GOLD, 21),
            ("• x = (2, 3)ᵀ: λᵀx = 2λ₁ + 3λ₂ ≥ 0 với mọi λ ≥ 0 ⇒ x ∈ K ✓!", MINT, 20),
            ("• x = (2, −1)ᵀ: chỉ cần 1 nhân chứng λ = (0, 1)ᵀ ∈ K* ⇒ λᵀx = −1 < 0!", CORAL, 20),
            ("⇒ Cơ chế 'chứng chỉ vô nghiệm' (certificate of infeasibility)!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Coordinate axes for R_+^2
        def pt_r2(x1, x2):
            return orig + np.array([-0.65 + x1 * 0.72, -0.55 + x2 * 0.72, 0.0])

        o2 = pt_r2(0, 0)
        q1_box = Polygon(o2, pt_r2(3.8, 0), pt_r2(3.8, 3.8), pt_r2(0, 3.8),
                         color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=2.5)
        ax_x = Arrow(pt_r2(-1.4, 0), pt_r2(3.9, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax_y = Arrow(pt_r2(0, -1.6), pt_r2(0, 3.9), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lbl_q = Text("K = K* = ℝ₊²", font=SANS, font_size=19, color=CYAN).move_to(pt_r2(0.95, 3.4))
        self.play(FadeIn(q1_box), Create(ax_x), Create(ax_y), FadeIn(lbl_q), run_time=1.8)

        # Case A: x = (2, 3) -> sweep lambda in Q1, dot product always > 0
        px1 = pt_r2(2.0, 3.0)
        arr_x1 = Arrow(o2, px1, buff=0, color=MINT, stroke_width=4.8)
        lbl_x1 = Text("x = (2, 3)ᵀ", font=SANS, font_size=19, color=MINT).next_to(px1, DR, buff=0.08)
        self.play(Create(arr_x1), FadeIn(lbl_x1), run_time=1.4)

        lam_tr = ValueTracker(0.0)

        def make_lam_valid():
            phi = lam_tr.get_value()
            lvec = np.array([math.cos(phi), math.sin(phi)])
            val = float(lvec @ X_VALID)
            pl = pt_r2(lvec[0] * 1.8, lvec[1] * 1.8)
            arr = Arrow(o2, pl, buff=0, color=GOLD, stroke_width=4.5)
            txt = Text(f"λ = ({lvec[0]:.2f}, {lvec[1]:.2f}) ∈ K*  ⇒  λᵀx = {val:+.2f} > 0 ✓",
                       font=SANS, font_size=20, color=MINT).move_to([0, 2.85, 0])
            return VGroup(arr, txt)

        lv_dyn = always_redraw(make_lam_valid)
        self.add(lv_dyn)
        self.play(lam_tr.animate.set_value(math.pi / 2.0), run_time=9.5, rate_func=smooth)
        self.play(lam_tr.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        self.remove(lv_dyn)

        # Case B: x = (2, -1) -> sweep lambda until hitting witness (0, 1) where dot = -1 < 0!
        self.play(FadeOut(arr_x1), FadeOut(lbl_x1), run_time=0.8)
        px2 = pt_r2(2.0, -1.0)
        arr_x2 = Arrow(o2, px2, buff=0, color=CORAL, stroke_width=4.8)
        lbl_x2 = Text("x = (2, −1)ᵀ", font=SANS, font_size=20, color=CORAL).next_to(px2, DR, buff=0.08)
        self.play(Create(arr_x2), FadeIn(lbl_x2), run_time=1.4)

        lam_tr2 = ValueTracker(0.0)

        def make_lam_invalid():
            phi = lam_tr2.get_value()
            lvec = np.array([math.cos(phi), math.sin(phi)])
            val = float(lvec @ X_INVALID)
            col = CORAL if val < 0 else GOLD
            pl = pt_r2(lvec[0] * 1.8, lvec[1] * 1.8)
            arr = Arrow(o2, pl, buff=0, color=col, stroke_width=5.0 if val < 0 else 4.2)
            tag_s = "NHÂN CHỨNG BÁC BỎ! ✗" if val < 0 else "Chưa bác bỏ..."
            txt = Text(f"λ = ({lvec[0]:.2f}, {lvec[1]:.2f}) ⇒ λᵀx = {val:+.2f}  ({tag_s})",
                       font=SANS, font_size=19, color=col).move_to([0, 2.85, 0])
            return VGroup(arr, txt)

        li_dyn = always_redraw(make_lam_invalid)
        self.add(li_dyn)
        self.play(lam_tr2.animate.set_value(math.pi / 2.0), run_time=12.0, rate_func=smooth)
        wit_lbl = Text("λ = (0, 1)ᵀ ∈ K* ⇒ λᵀx = −1 < 0 ⇒ x ∉ K!", font=SANS, font_size=20, color=CORAL).move_to([0, 2.35, 0])
        self.play(FadeIn(wit_lbl), run_time=1.0)
        self.wait(6.5)

        self.remove(li_dyn)
        self.play(FadeOut(Group(cap2, card2, q1_box, ax_x, ax_y, lbl_q, arr_x2, lbl_x2, wit_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): The Three Self-Dual Cones (K* = K)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Ba hình nón Tự đối ngẫu (K* = K) kinh điển", color=LAVENDER, size=23, y=4.05)
        card3 = badge_box([
            ("Ba trụ cột của Tối ưu hóa Hình nón (LP · SOCP · SDP):", GOLD, 21),
            ("• 1. ℝ₊ⁿ (Góc phần tư không âm): tự đối ngẫu → Quy hoạch tuyến tính.", CYAN, 20),
            ("• 2. Nón bậc hai ℓ₂ ({‖x‖₂ ≤ t}): góc mở 90° → Quy hoạch nón bậc hai.", PINK, 20),
            ("• 3. S₊ⁿ (Ma trận nửa xác định dương): tr(XY) ≥ 0 → Quy hoạch SDP!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Animate 3D rotating self-dual L2 cone (45 deg half-angle) with orthogonal normal rays
        az_tr = ValueTracker(0.3)

        def proj3(pt3, R):
            q = R @ pt3
            return orig + np.array([q[0] * 1.15, q[1] * 1.15 - 0.85, 0.0])

        def make_selfdual_cone():
            az = az_tr.get_value()
            R = rot_matrix(elev=0.35, azim=az)
            g = VGroup()
            ths = np.linspace(0, 2 * math.pi, 48)
            for h_v in (0.7, 1.35, 2.0):
                pts = [proj3(np.array([h_v * math.cos(t), h_v * math.sin(t), h_v]), R) for t in ths]
                g.add(VMobject(color=PINK, stroke_width=2.2, stroke_opacity=0.70).set_points_smoothly(pts))
            for k in range(8):
                t = k * math.pi / 4.0
                g.add(Line(proj3(np.zeros(3), R), proj3(np.array([2.0 * math.cos(t), 2.0 * math.sin(t), 2.0]), R),
                           color=CYAN, stroke_width=1.8, stroke_opacity=0.50))
            # Highlight opposite boundary rays x = (cos a, sin a, 1) and y = (-cos a, -sin a, 1) -> x^T y = 0!
            a0 = az * 0.5
            px = proj3(np.array([1.5 * math.cos(a0), 1.5 * math.sin(a0), 1.5]), R)
            py = proj3(np.array([-1.5 * math.cos(a0), -1.5 * math.sin(a0), 1.5]), R)
            o3 = proj3(np.zeros(3), R)
            g.add(Arrow(o3, px, buff=0, color=GOLD, stroke_width=5.0))
            g.add(Arrow(o3, py, buff=0, color=MINT, stroke_width=5.0))
            g.add(Text("x ∈ ∂K  ⊥  y ∈ ∂K*  (góc 90° ⇒ K* = K!)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.85, 0]))
            return g

        sd_dyn = always_redraw(make_selfdual_cone)
        self.add(sd_dyn)
        self.play(az_tr.animate.set_value(0.3 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.play(az_tr.animate.set_value(0.3 + 3.0 * math.pi), run_time=12.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(sd_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Scalarization Preview — Sweeping λ ∈ K* Over S
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Vô hướng hóa min λᵀx (λ ∈ K*) tìm biên Pareto", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Sức mạnh lớn nhất của K* trong tối ưu đa mục tiêu:", GOLD, 21),
            ("• Thay vì dò mù trong không gian nhiều chiều theo thứ tự nón ⪯_K...", WHITE, 20),
            ("• Chỉ cần chọn trọng số λ ∈ K* rồi giải bài toán vô hướng min λᵀx!", MINT, 20),
            ("• Quét λ trong K* sẽ quét trọn toàn bộ biên tối ưu Pareto của tập lồi S.", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        ctr_s = orig + np.array([0.45, 0.35, 0.0])
        rad_s = 1.45
        s_disk = Circle(radius=rad_s, color=CYAN, fill_color=CYAN, fill_opacity=0.20, stroke_width=3.0).move_to(ctr_s)
        par_arc = Arc(radius=rad_s, start_angle=math.pi, angle=math.pi / 2.0, color=PINK, stroke_width=6.0).move_arc_center_to(ctr_s)
        lbl_s = Text("Tập khả thi S", font=SANS, font_size=21, color=CYAN).move_to(ctr_s + np.array([0.2, 0.2, 0]))
        self.play(FadeIn(s_disk), Create(par_arc), FadeIn(lbl_s), run_time=2.0)

        phi_tr = ValueTracker(0.12)

        def make_scalar_sweep():
            phi = phi_tr.get_value()  # 0..pi/2
            lam = np.array([math.cos(phi), math.sin(phi), 0.0])
            tang = np.array([-math.sin(phi), math.cos(phi), 0.0])
            # Minimizer of lam^T x on disk is ctr_s - rad_s * lam
            x_opt = ctr_s - rad_s * lam
            hp = Line(x_opt - tang * 1.9, x_opt + tang * 1.9, color=GOLD, stroke_width=4.0)
            arr_l = Arrow(x_opt, x_opt + lam * 1.05, buff=0, color=MINT, stroke_width=4.5)
            d_opt = Dot(x_opt, radius=0.11, color=PINK)
            txt = Text(f"λ = ({lam[0]:.2f}, {lam[1]:.2f}) ∈ K*  ⇒  chạm biên Pareto!",
                       font=SANS, font_size=20, color=GOLD).move_to([0, 2.85, 0])
            return VGroup(hp, arr_l, d_opt, txt)

        sc_dyn = always_redraw(make_scalar_sweep)
        self.add(sc_dyn)
        self.play(phi_tr.animate.set_value(math.pi / 2.0 - 0.12), run_time=12.0, rate_func=smooth)
        self.play(phi_tr.animate.set_value(0.12), run_time=10.0, rate_func=smooth)
        self.play(phi_tr.animate.set_value(math.pi / 4.0), run_time=7.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(sc_dyn)
        self.play(FadeOut(Group(cap4, card4, s_disk, par_arc, lbl_s)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Tổng quan Hình nón đối ngẫu K*", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. K* = {y : yᵀx ≥ 0, ∀x ∈ K} luôn là hình nón lồi đóng.", CYAN, 21),
            ("2. Nhân chứng đối ngẫu: x ∈ K ⇔ λᵀx ≥ 0 (∀λ ∈ K*).", GOLD, 21),
            ("3. Tự đối ngẫu (K* = K): ℝ₊ⁿ, nón ℓ₂ bậc hai, và nón ma trận S₊ⁿ.", LAVENDER, 21),
            ("4. Vô hướng hóa min λᵀx (λ ∈ K*) giúp tìm trực tiếp biên Pareto.", PINK, 21),
            ("• Bài học 02-06 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
