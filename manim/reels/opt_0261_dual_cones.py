"""Manim 3D-neon reel (>= 3 min): Dual Cones, Inclusion Reversal & Norm-Cone Duality.
Lesson: 02-06-01 Dual cones (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-06-01 ───────────────────────────────
# Dual of L_inf cone in R^3 is L_1 cone:
# v = (2, -3, 5) has ||y||_1 = 5 <= 5 -> worst case x = (-1, 1, 1) gives 0 >= 0
# w = (2, -3, 4) has ||y||_1 = 5 > 4  -> worst case x = (-1, 1, 1) gives -1 < 0
V_PASS = np.array([2.0, -3.0, 5.0])
W_FAIL = np.array([2.0, -3.0, 4.0])
X_WORST = np.array([-1.0, 1.0, 1.0])
assert float(V_PASS @ X_WORST) == 0.0
assert float(W_FAIL @ X_WORST) == -1.0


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


class OptDualCones(Scene):
    def construct(self):
        stars = make_starfield(90, seed=261)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · HÌNH NÓN ĐỐI NGẪU", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Nhịp thở của Hình nón đối ngẫu", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Đảo chiều bao hàm & Nón chuẩn ℓ₁ / ℓ∞", size=33, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Breathing Duality — K1 ⊆ K2 ⇒ K2* ⊆ K1*
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Đảo chiều bao hàm: K co hẹp ⇔ K* mở rộng!", color=CYAN, size=23, y=4.05)
        card1 = badge_box([
            ("Nhịp thở đối ngẫu (với góc mở bán phần α của K):", GOLD, 21),
            ("• Góc mở của K là 2α ⇒ Góc mở của K* đúng bằng 180° − 2α!", CYAN, 20),
            ("• K₁ ⊆ K₂  ⇒  K₂* ⊆ K₁* (bóp hẹp K thì K* phình to ra!).", MINT, 20),
            ("• Song đối ngẫu: Nếu K lồi đóng thì (K*)* = K (gương hai chiều).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Continuous breathing of half-angle alpha around vertical +Y axis (90 deg)
        alpha_tr = ValueTracker(math.radians(45.0))

        def make_breathing():
            a = alpha_tr.get_value()  # half-angle of K
            b = math.pi / 2.0 - a     # half-angle of K*
            axis = math.pi / 2.0
            r = 2.15
            # K sector
            pts_k = [orig] + [orig + np.array([r * math.cos(t), r * math.sin(t), 0]) for t in np.linspace(axis - a, axis + a, 32)]
            sec_k = Polygon(*pts_k, color=CYAN, fill_color=CYAN, fill_opacity=0.32, stroke_width=3.6)
            # K* sector
            pts_ks = [orig] + [orig + np.array([r * 0.96 * math.cos(t), r * 0.96 * math.sin(t), 0]) for t in np.linspace(axis - b, axis + b, 32)]
            sec_ks = Polygon(*pts_ks, color=GOLD, fill_color=GOLD, fill_opacity=0.16, stroke_width=3.2)
            # Orthogonal boundary markers
            rk = orig + np.array([r * math.cos(axis - a), r * math.sin(axis - a), 0])
            rks = orig + np.array([r * 0.96 * math.cos(axis + b), r * 0.96 * math.sin(axis + b), 0])
            l1 = Line(orig, rk, color=CYAN, stroke_width=4.2)
            l2 = Line(orig, rks, color=GOLD, stroke_width=4.2)
            deg_k = math.degrees(2 * a)
            deg_ks = math.degrees(2 * b)
            eq_tag = "  (TỰ ĐỐI NGẪU K* = K!)" if abs(deg_k - 90.0) < 3.0 else ""
            txt = Text(f"Góc(K) = {deg_k:.0f}°   |   Góc(K*) = {deg_ks:.0f}°{eq_tag}",
                       font=SANS, font_size=20, color=MINT if eq_tag else GOLD).move_to([0, 2.85, 0])
            return VGroup(sec_ks, sec_k, l1, l2, Dot(orig, color=WHITE, radius=0.07), txt)

        br_dyn = always_redraw(make_breathing)
        self.add(br_dyn)
        self.wait(2.5)
        self.play(alpha_tr.animate.set_value(math.radians(18.0)), run_time=8.5, rate_func=smooth)
        self.wait(3.0)
        self.play(alpha_tr.animate.set_value(math.radians(72.0)), run_time=10.5, rate_func=smooth)
        self.wait(3.0)
        self.play(alpha_tr.animate.set_value(math.radians(45.0)), run_time=8.5, rate_func=smooth)
        self.wait(3.0)

        self.remove(br_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Supporting Hyperplane Normal at Origin (y ∈ K* vs z ∉ K*)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Hình học siêu phẳng hỗ trợ tại gốc: y ∈ K* vs z ∉ K*", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("Liên hệ giữa K* và siêu phẳng hỗ trợ cho K tại gốc 0:", GOLD, 21),
            ("• y ∈ K* ⇔ nửa không gian {x : yᵀx ≥ 0} chứa TRỌN hình nón K.", MINT, 20),
            ("• Khi đó −y là pháp tuyến ngoài của siêu phẳng hỗ trợ K tại 0.", CYAN, 20),
            ("• z ∉ K* ⇒ nửa không gian {x : zᵀx ≥ 0} CẮT XUYÊN qua K!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        k_a1, k_a2 = math.radians(55.0), math.radians(125.0)
        pts_k2 = [orig] + [orig + np.array([2.1 * math.cos(t), 2.1 * math.sin(t), 0]) for t in np.linspace(k_a1, k_a2, 28)]
        cone_k2 = Polygon(*pts_k2, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=3.5)
        lbl_k2 = Text("K", font=SANS, font_size=26, color=CYAN).move_to(orig + UP * 1.45)
        self.play(FadeIn(cone_k2), FadeIn(lbl_k2), run_time=1.6)

        # Sweep inward normal n from valid (inside K*: 35..145 deg) to invalid (outside K*)
        n_tr = ValueTracker(math.radians(90.0))

        def make_halfspace_test():
            a = n_tr.get_value()
            nv = np.array([math.cos(a), math.sin(a), 0.0])
            tv = np.array([-math.sin(a), math.cos(a), 0.0])
            valid = (math.radians(35.0) <= a <= math.radians(145.0))
            col = MINT if valid else CORAL
            # Shaded halfspace n^T x >= 0
            hs_pts = [
                orig - tv * 2.5,
                orig + tv * 2.5,
                orig + tv * 2.5 + nv * 2.3,
                orig - tv * 2.5 + nv * 2.3,
            ]
            hs = Polygon(*hs_pts, color=col, fill_color=col, fill_opacity=0.14, stroke_width=0)
            bline = Line(orig - tv * 2.5, orig + tv * 2.5, color=col, stroke_width=3.8)
            arr_in = Arrow(orig, orig + nv * 1.55, buff=0, color=col, stroke_width=4.8)
            arr_out = Arrow(orig, orig - nv * 1.15, buff=0, color=GOLD, stroke_width=3.2)
            msg = "y ∈ K* : {yᵀx ≥ 0} CHỨA TRỌN K ✓" if valid else "z ∉ K* : {zᵀx ≥ 0} CẮT XUYÊN K ✗"
            txt = Text(msg, font=SANS, font_size=20, color=col).move_to([0, 2.85, 0])
            return VGroup(hs, bline, arr_in, arr_out, txt)

        hs_dyn = always_redraw(make_halfspace_test)
        self.add(hs_dyn)
        self.play(n_tr.animate.set_value(math.radians(140.0)), run_time=7.0, rate_func=smooth)
        self.play(n_tr.animate.set_value(math.radians(175.0)), run_time=7.5, rate_func=smooth)
        self.wait(2.5)
        self.play(n_tr.animate.set_value(math.radians(10.0)), run_time=12.0, rate_func=smooth)
        self.wait(2.5)
        self.play(n_tr.animate.set_value(math.radians(75.0)), run_time=4.5, rate_func=smooth)

        self.remove(hs_dyn)
        self.play(FadeOut(Group(cap2, card2, cone_k2, lbl_k2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): 3D Norm Cones — K_{ℓ∞} (Square Pyramid) vs K_{ℓ1} (Diamond Pyramid)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Nón chuẩn 3D: (K_ℓ∞)* = K_ℓ1 (Hình chóp vuông ↔ Thoi)", color=PINK, size=22, y=4.05)
        card3 = badge_box([
            ("Đối ngẫu của hình nón chuẩn K = {(x, t) : ‖x‖ ≤ t}:", GOLD, 21),
            ("• K* = {(y, s) : ‖y‖_* ≤ s} (hình nón gắn với chuẩn đối ngẫu!).", CYAN, 20),
            ("• Chuẩn ℓ₂ tự đối ngẫu ⇒ Nón tròn ℓ₂ tự đối ngẫu (K₂* = K₂).", WHITE, 20),
            ("• Chuẩn ℓ∞ và ℓ₁ đối ngẫu nhau ⇒ Chóp vuông K_∞ ↔ Chóp thoi K₁!", PINK, 20),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        az_tr = ValueTracker(0.4)

        def proj3(pt3, R):
            q = R @ pt3
            return orig + np.array([q[0] * 1.15, q[1] * 1.15 - 0.85, 0.0])

        def make_norm_cones_3d():
            az = az_tr.get_value()
            R = rot_matrix(elev=0.38, azim=az)
            g = VGroup()
            o3 = proj3(np.zeros(3), R)
            h_top = 1.9
            # L_inf cone cross-section at t = h_top: square [±h_top, ±h_top]
            sq_v = [
                np.array([h_top, h_top, h_top]),
                np.array([-h_top, h_top, h_top]),
                np.array([-h_top, -h_top, h_top]),
                np.array([h_top, -h_top, h_top]),
            ]
            sq_p = [proj3(v, R) for v in sq_v]
            g.add(Polygon(*sq_p, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.0))
            for p in sq_p:
                g.add(Line(o3, p, color=CYAN, stroke_width=2.4, stroke_opacity=0.75))

            # L_1 cone cross-section at t = h_top: diamond (±h_top, 0), (0, ±h_top)
            dm_v = [
                np.array([h_top, 0.0, h_top]),
                np.array([0.0, h_top, h_top]),
                np.array([-h_top, 0.0, h_top]),
                np.array([0.0, -h_top, h_top]),
            ]
            dm_p = [proj3(v, R) for v in dm_v]
            g.add(Polygon(*dm_p, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3.6))
            for p in dm_p:
                g.add(Line(o3, p, color=PINK, stroke_width=2.8, stroke_opacity=0.90))

            g.add(Text("Xanh: Chóp vuông K_ℓ∞  |  Hồng: Chóp thoi K_ℓ1 = (K_ℓ∞)*",
                       font=SANS, font_size=19, color=GOLD).move_to([0, 2.85, 0]))
            return g

        nc_dyn = always_redraw(make_norm_cones_3d)
        self.add(nc_dyn)
        self.play(az_tr.animate.set_value(0.4 + 2.0 * math.pi), run_time=24.0, rate_func=linear)
        self.play(az_tr.animate.set_value(0.4 + 3.2 * math.pi), run_time=14.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(nc_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Exact Lesson 3D Numerical Check — v=(2,-3,5) vs w=(2,-3,4)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Kiểm chứng tay K_ℓ∞* = K_ℓ1 (Ví dụ bài học)", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("Kiểm tra y = (2, −3) trên lát cắt t = 1 của K_ℓ∞ (hình vuông [−1, 1]²):", GOLD, 20),
            ("• Điểm bất lợi nhất: chọn dấu ngược y ⇒ x* = (−1, 1) (yᵀx* = −5).", CYAN, 20),
            ("• Thử s = 5 (v = (2, −3, 5)): −5 + 5(1) = 0 ≥ 0  ⇒  v ∈ K_ℓ∞* ✓!", MINT, 20),
            ("• Hạ s = 4 (w = (2, −3, 4)): −5 + 4(1) = −1 < 0  ⇒  w ∉ K_ℓ∞* ✗!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Draw unit L_inf square [-1, 1]^2 at t = 1
        sc_sq = 1.45
        sq_inf = Square(side_length=2 * sc_sq, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=3.5).move_to(orig)
        lbl_sq = Text("Lát cắt t = 1: max(|x₁|, |x₂|) ≤ 1", font=SANS, font_size=19, color=CYAN).move_to(orig + DOWN * 2.05)
        # Direction vector y = (2, -3) scaled
        y_unit = np.array([2.0, -3.0]) / math.hypot(2.0, -3.0)
        arr_y = Arrow(orig, orig + np.array([y_unit[0] * 1.3, y_unit[1] * 1.3, 0]), buff=0, color=GOLD, stroke_width=4.8)
        lbl_y = Text("y = (2, −3)", font=SANS, font_size=19, color=GOLD).next_to(arr_y.get_end(), DR, buff=0.08)
        self.play(Create(sq_inf), FadeIn(lbl_sq), Create(arr_y), FadeIn(lbl_y), run_time=2.0)

        # Sweep x around the 4 corners of [-1, 1]^2, stopping at worst corner (-1, 1)!
        sq_corners = [
            np.array([1.0, -1.0]),
            np.array([1.0, 1.0]),
            np.array([-1.0, 1.0]),  # worst corner!
            np.array([-1.0, -1.0]),
            np.array([-1.0, 1.0]),  # return to worst corner
        ]
        c_tr = ValueTracker(0.0)
        s_tr = ValueTracker(5.0)

        def make_corner_check():
            u = c_tr.get_value()
            sv = s_tr.get_value()
            idx = min(len(sq_corners) - 2, int(u))
            f = u - idx
            xv = (1.0 - f) * sq_corners[idx] + f * sq_corners[idx + 1]
            dot_val = 2.0 * xv[0] - 3.0 * xv[1] + sv
            col = MINT if dot_val >= -1e-4 else CORAL
            px = orig + np.array([xv[0] * sc_sq, xv[1] * sc_sq, 0])
            dot_x = Dot(px, radius=0.12, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=3.0).move_to(px)
            txt = Text(
                f"s = {sv:.0f} | x = ({xv[0]:+.1f}, {xv[1]:+.1f}) ⇒ yᵀx + s = {dot_val:+.2f}",
                font=SANS, font_size=20, color=col,
            ).move_to([0, 2.75, 0])
            return VGroup(ring, dot_x, txt)

        ck_dyn = always_redraw(make_corner_check)
        self.add(ck_dyn)
        self.play(c_tr.animate.set_value(2.0), run_time=9.0, rate_func=smooth)
        self.wait(3.0)
        self.play(c_tr.animate.set_value(4.0), run_time=8.5, rate_func=smooth)
        # Now drop s from 5 to 4 at the worst corner (-1, 1)!
        self.play(s_tr.animate.set_value(4.0), run_time=5.0, rate_func=smooth)
        fail_lbl = Text("Tại x* = (−1, 1): 2(−1) − 3(1) + 4 = −1 < 0 ⇒ w ∉ K_ℓ∞*!",
                        font=SANS, font_size=19, color=CORAL).move_to([0, 2.25, 0])
        self.play(FadeIn(fail_lbl), run_time=1.0)
        self.wait(7.0)

        self.remove(ck_dyn)
        self.play(FadeOut(Group(cap4, card4, sq_inf, lbl_sq, arr_y, lbl_y, fail_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Bốn tính chất cốt lõi của K*", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. K* = ⋂_{x∈K} {y : xᵀy ≥ 0} luôn là hình nón lồi đóng.", CYAN, 21),
            ("2. Đảo chiều bao hàm: K₁ ⊆ K₂ ⇒ K₂* ⊆ K₁*; lồi đóng ⇒ (K*)* = K.", GOLD, 21),
            ("3. Đối ngẫu nón chuẩn: (K_‖·‖)* = K_‖·‖_* (gắn với chuẩn đối ngẫu).", PINK, 21),
            ("4. Tự đối ngẫu: ℝ₊ⁿ, K_ℓ2, S₊ⁿ;  còn (K_ℓ∞)* = K_ℓ1 và ngược lại!", MINT, 21),
            ("• Bài học 02-06-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
