"""Manim 3D-neon reel (>= 3 min): Two-Switch Panel — Subspace, Affine, Convex & Conic Combinations.
Lesson: 02-01 Affine and Convex Sets (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-01 ───────────────────────────────────
X1 = np.array([1.0, 0.0])
X2 = np.array([0.0, 2.0])
Z_AFF = 2.0 * X1 - 1.0 * X2       # (2, -2), satisfies 2*x1 + x2 = 2
Z_CONV = 0.5 * X1 + 0.5 * X2      # (0.5, 1.0)
Z_CONE = 2.0 * X1 + 1.0 * X2      # (2, 2), 2*2 + 2 = 6 != 2
assert np.allclose(Z_AFF, [2.0, -2.0]) and abs(2 * Z_AFF[0] + Z_AFF[1] - 2.0) < 1e-9
assert np.allclose(Z_CONV, [0.5, 1.0]) and abs(2 * Z_CONV[0] + Z_CONV[1] - 2.0) < 1e-9
assert np.allclose(Z_CONE, [2.0, 2.0]) and abs(2 * Z_CONE[0] + Z_CONE[1] - 6.0) < 1e-9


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


def switch_pill(label, is_on, pos, col_on=MINT):
    col = col_on if is_on else "#475569"
    pill = RoundedRectangle(
        width=3.55, height=0.62, corner_radius=0.31,
        fill_color=col, fill_opacity=0.24 if is_on else 0.10,
        stroke_color=col, stroke_width=2.5,
    ).move_to(pos)
    knob = Dot(pos + (RIGHT * 1.42 if is_on else LEFT * 1.42), radius=0.16, color=col)
    txt = Text(f"{label}: {'BẬT' if is_on else 'TẮT'}", font=SANS, font_size=19, color=WHITE if is_on else "#94a3b8")
    if txt.width > 2.65:
        txt.scale_to_fit_width(2.65)
    txt.move_to(pos + (LEFT * 0.16 if is_on else RIGHT * 0.16))
    return VGroup(pill, knob, txt)


class OptAffineConvex(Scene):
    def construct(self):
        stars = make_starfield(90, seed=210)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · TẬP AFFINE & TẬP LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bảng Hai Công Tắc Hình Học", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Affine · Lồi · Hình Nón", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Coordinate mapping inside stage: origin at [-0.6, 0.25], scale = 0.85
        O = np.array([-0.6, 0.25, 0.0])
        sc = 0.82

        def pt(x, y):
            return O + np.array([x * sc, y * sc, 0.0])

        ax_x = Arrow(pt(-1.8, 0), pt(3.3, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt(0, -2.5), pt(0, 2.8), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lbl_x = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.10)
        lbl_y = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.10)
        d1 = Dot(pt(1, 0), radius=0.09, color=GOLD)
        l1 = Text("x₁=(1,0)", font=SANS, font_size=18, color=GOLD).next_to(d1, DOWN, buff=0.14)
        d2 = Dot(pt(0, 2), radius=0.09, color=CYAN)
        l2 = Text("x₂=(0,2)", font=SANS, font_size=18, color=CYAN).next_to(d2, LEFT, buff=0.14)
        base_axes = VGroup(ax_x, ax_y, lbl_x, lbl_y, d1, l1, d2, l2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Two-Switch Control Panel & Free Subspace (OFF / OFF)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Công thức chung:  z = θ₁ x₁ + θ₂ x₂  với hai công tắc", color=SKY, size=24, y=4.18)
        sw_l = switch_pill("θ₁ + θ₂ = 1", False, [-1.95, 3.52, 0], CYAN)
        sw_r = switch_pill("θ₁, θ₂ ≥ 0", False, [1.95, 3.52, 0], MINT)
        card1 = badge_box([
            ("Trạng thái 0 · Không gian con (Cả 2 công tắc TẮT):", GOLD, 22),
            ("• θ₁, θ₂ ∈ ℝ hoàn toàn tự do — luôn chứa gốc tọa độ (0, 0).", WHITE, 21),
            ("• Với x₁ = (1, 0) và x₂ = (0, 2), z = (θ₁, 2θ₂) quét khắp ℝ²!", SKY, 21),
            ("• Bật từng công tắc sẽ khắc ra Tập Affine, Tập Lồi và Hình Nón!", MINT, 21),
        ], y=-4.85, h=2.65, accent=SKY)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(base_axes), FadeIn(sw_l), FadeIn(sw_r), FadeIn(card1), run_time=2.2)

        t_free = ValueTracker(0.0)

        def make_free_sweep():
            a = t_free.get_value()
            th1 = 1.4 * math.cos(a)
            th2 = 1.1 * math.sin(a * 1.4)
            z = th1 * X1 + th2 * X2
            zp = pt(z[0], z[1])
            vec = Arrow(O, zp, buff=0, color=SKY, stroke_width=4.0)
            dot = Dot(zp, radius=0.095, color=WHITE)
            ring = Circle(radius=0.18, color=SKY, stroke_width=2.5).move_to(zp)
            read = Text(f"θ₁={th1:+.1f}, θ₂={th2:+.1f}  →  z=({z[0]:+.1f}, {z[1]:+.1f})", font=SANS, font_size=20, color=SKY).scale_to_fit_width(5.15).move_to([0, -2.18, 0])
            return VGroup(vec, dot, ring, read)

        free_obj = always_redraw(make_free_sweep)
        self.add(free_obj)
        self.play(t_free.animate.set_value(3.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(6.5)
        self.remove(free_obj)
        self.play(FadeOut(Group(cap1, card1, sw_l, sw_r)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Switch 1 ON (Affine Combination: θ₁+θ₂ = 1)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Công tắc 1 BẬT · Tổ hợp Affine (θ₁ + θ₂ = 1, cho phép âm)", color=CYAN, size=23, y=4.18)
        sw2_l = switch_pill("θ₁ + θ₂ = 1", True, [-1.95, 3.52, 0], CYAN)
        sw2_r = switch_pill("θ₁, θ₂ ≥ 0", False, [1.95, 3.52, 0], MINT)
        card2 = badge_box([
            ("Ví dụ bài học · Tổ hợp Affine của x₁=(1,0), x₂=(0,2):", GOLD, 22),
            ("• Toàn bộ đường thẳng 2x₁ + x₂ = 2 (kéo dài vô hạn hai phía).", CYAN, 21),
            ("• Chọn θ₁ = 2, θ₂ = −1:  z_aff = 2(1,0) − 1(0,2) = (2, −2).", WHITE, 21),
            ("• Kiểm tra: 2(2) + (−2) = 2 ✓ — nằm trên đường thẳng, ngoài đoạn!", PINK, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(sw2_l), FadeIn(sw2_r), FadeIn(card2), run_time=1.5)

        aff_line = Line(pt(-0.35, 2.7), pt(2.25, -2.5), color=CYAN, stroke_width=3.6, stroke_opacity=0.65)
        self.play(Create(aff_line), run_time=1.4)

        th_aff = ValueTracker(-0.2)

        def make_aff_sweep():
            t1 = th_aff.get_value()
            t2 = 1.0 - t1
            z = t1 * X1 + t2 * X2
            zp = pt(z[0], z[1])
            hit = abs(t1 - 2.0) < 0.08
            col = GOLD if hit else CYAN
            dot = Dot(zp, radius=0.10, color=col)
            ring = Circle(radius=0.19, color=col, stroke_width=2.8).move_to(zp)
            vec = Arrow(O, zp, buff=0, color=col, stroke_width=3.5, stroke_opacity=0.7)
            read = Text(f"θ₁={t1:+.2f}, θ₂={t2:+.2f}  ⇒  z=({z[0]:+.2f}, {z[1]:+.2f})", font=SANS, font_size=20, color=col).scale_to_fit_width(5.15).move_to([0, -2.18, 0])
            return VGroup(vec, dot, ring, read)

        aff_obj = always_redraw(make_aff_sweep)
        self.add(aff_obj)
        self.play(th_aff.animate.set_value(2.0), run_time=12.0, rate_func=smooth)
        z_aff_lbl = Text("z_aff = (2, −2) ✓", font=SANS, font_size=20, color=GOLD).next_to(pt(2, -2), RIGHT, buff=0.16)
        self.play(FadeIn(z_aff_lbl), run_time=1.0)
        self.wait(6.0)
        self.play(th_aff.animate.set_value(-0.25), run_time=8.0, rate_func=smooth)
        self.play(th_aff.animate.set_value(2.0), run_time=7.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(aff_obj)
        self.play(FadeOut(Group(cap2, card2, sw2_l, sw2_r, aff_line, z_aff_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Both Switches ON (Convex Combination: segment [x₁,x₂])
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Cả 2 công tắc BẬT · Tổ hợp Lồi (θ₁ + θ₂ = 1, θᵢ ≥ 0)", color=MINT, size=23, y=4.18)
        sw3_l = switch_pill("θ₁ + θ₂ = 1", True, [-1.95, 3.52, 0], CYAN)
        sw3_r = switch_pill("θ₁, θ₂ ≥ 0", True, [1.95, 3.52, 0], MINT)
        card3 = badge_box([
            ("Ví dụ bài học · Tổ hợp Lồi (chỉ giữ đoạn nối x₁, x₂):", GOLD, 22),
            ("• Khóa θᵢ ≥ 0 cắt bỏ hai tia vô hạn, chỉ giữ đoạn [x₁, x₂].", MINT, 21),
            ("• Chọn θ₁ = 0.5, θ₂ = 0.5:  z_conv = 0.5(1,0) + 0.5(0,2) = (0.5, 1).", WHITE, 20),
            ("• Đây là trung điểm — cân bằng 50%–50% giữa hai phương án!", CYAN, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(sw3_l), FadeIn(sw3_r), FadeIn(card3), run_time=1.5)

        seg_line = Line(pt(1, 0), pt(0, 2), color=MINT, stroke_width=6.0)
        faint_aff = DashedLine(pt(-0.35, 2.7), pt(2.25, -2.5), color=WHITE, stroke_opacity=0.22, stroke_width=2.0)
        self.play(Create(faint_aff), Create(seg_line), run_time=1.5)

        th_cvx = ValueTracker(0.0)

        def make_cvx_sweep():
            t1 = th_cvx.get_value()
            t2 = 1.0 - t1
            z = t1 * X1 + t2 * X2
            zp = pt(z[0], z[1])
            hit = abs(t1 - 0.5) < 0.04
            col = GOLD if hit else MINT
            dot = Dot(zp, radius=0.105, color=col)
            ring = Circle(radius=0.20, color=col, stroke_width=3.0).move_to(zp)
            read = Text(f"θ₁={t1:.2f}, θ₂={t2:.2f}  ⇒  z=({z[0]:.2f}, {z[1]:.2f}) ∈ [x₁, x₂]", font=SANS, font_size=20, color=col).scale_to_fit_width(5.15).move_to([0, -2.18, 0])
            return VGroup(dot, ring, read)

        cvx_obj = always_redraw(make_cvx_sweep)
        self.add(cvx_obj)
        self.play(th_cvx.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.play(th_cvx.animate.set_value(0.5), run_time=5.5, rate_func=smooth)
        z_cvx_lbl = Text("z_conv = (0.5, 1) ✓", font=SANS, font_size=20, color=GOLD).next_to(pt(0.5, 1.0), RIGHT, buff=0.18)
        self.play(FadeIn(z_cvx_lbl), run_time=1.0)
        self.wait(6.0)
        self.play(th_cvx.animate.set_value(0.0), run_time=5.0, rate_func=smooth)
        self.play(th_cvx.animate.set_value(0.5), run_time=5.0, rate_func=smooth)
        self.wait(4.5)

        self.remove(cvx_obj)
        self.play(FadeOut(Group(cap3, card3, sw3_l, sw3_r, seg_line, faint_aff, z_cvx_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~42s): Switch 2 ON Only (Conic Combination: θ₁, θ₂ ≥ 0)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Chỉ Công tắc 2 BẬT · Tổ hợp Nón (θ₁, θ₂ ≥ 0)", color=LAVENDER, size=24, y=4.18)
        sw4_l = switch_pill("θ₁ + θ₂ = 1", False, [-1.95, 3.52, 0], CYAN)
        sw4_r = switch_pill("θ₁, θ₂ ≥ 0", True, [1.95, 3.52, 0], MINT)
        card4 = badge_box([
            ("Ví dụ bài học · Tổ hợp Nón của x₁=(1,0), x₂=(0,2):", GOLD, 22),
            ("• Tắt ràng buộc tổng = 1 → co giãn tự do khắp góc phần tư ℝ₊²!", LAVENDER, 21),
            ("• Chọn θ₁ = 2, θ₂ = 1:  z_cone = 2(1,0) + 1(0,2) = (2, 2).", WHITE, 21),
            ("• Kiểm tra đường thẳng cũ: 2(2) + 2 = 6 ≠ 2 (không còn trên 2x₁+x₂=2)!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(sw4_l), FadeIn(sw4_r), FadeIn(card4), run_time=1.5)

        q1_poly = Polygon(pt(0, 0), pt(3.2, 0), pt(3.2, 2.7), pt(0, 2.7), fill_color=LAVENDER, fill_opacity=0.20, stroke_color=LAVENDER, stroke_width=2.5)
        old_line = DashedLine(pt(0, 2), pt(1, 0), color=GOLD, stroke_opacity=0.55, stroke_width=2.4)
        self.play(FadeIn(q1_poly), Create(old_line), run_time=1.5)

        cn_tr = ValueTracker(0.0)

        def make_cone_sweep():
            u = cn_tr.get_value()  # 0..1 -> (2, 1), then orbit in R+^2
            if u <= 1.0:
                t1 = 0.5 + 1.5 * u
                t2 = 0.5 + 0.5 * u
            else:
                a = (u - 1.0) * 2.0 * math.pi
                t1 = 1.6 + 1.1 * math.cos(a)
                t2 = 0.75 + 0.55 * math.sin(a)
            z = t1 * X1 + t2 * X2
            zp = pt(z[0], z[1])
            hit = abs(t1 - 2.0) < 0.08 and abs(t2 - 1.0) < 0.08
            col = GOLD if hit else LAVENDER
            vec = Arrow(O, zp, buff=0, color=col, stroke_width=4.0)
            dot = Dot(zp, radius=0.10, color=col)
            ring = Circle(radius=0.19, color=col, stroke_width=2.6).move_to(zp)
            read = Text(f"θ₁={t1:.2f}, θ₂={t2:.2f}  ⇒  z=({z[0]:.2f}, {z[1]:.2f}) ∈ ℝ₊²", font=SANS, font_size=20, color=col).scale_to_fit_width(5.15).move_to([0, -2.18, 0])
            return VGroup(vec, dot, ring, read)

        cn_obj = always_redraw(make_cone_sweep)
        self.add(cn_obj)
        self.play(cn_tr.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        z_cn_lbl = Text("z_cone = (2, 2) ✓", font=SANS, font_size=18, color=GOLD).move_to(pt(2.05, 2.35))
        self.play(FadeIn(z_cn_lbl), run_time=1.0)
        self.wait(5.0)
        self.play(cn_tr.animate.set_value(2.5), run_time=19.0, rate_func=linear)
        self.wait(6.5)

        self.remove(cn_obj)
        self.play(FadeOut(Group(cap4, card4, sw4_l, sw4_r, q1_poly, old_line, z_cn_lbl, base_axes)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing 4-Row Switch Table Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bảng 2 Công Tắc của Hình Học Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Không gian con:   TẮT / TẮT   (θᵢ ∈ ℝ tự do, luôn chứa 0)", SKY, 21),
            ("• Tập Affine:       BẬT / TẮT   (Σθᵢ = 1 → Đường thẳng)", CYAN, 21),
            ("• Tập Lồi:          BẬT / BẬT   (Σθᵢ = 1, θᵢ ≥ 0 → Đoạn thẳng)", MINT, 21),
            ("• Hình Nón Lồi:     TẮT / BẬT   (θᵢ ≥ 0 → Chùm tia từ gốc)", LAVENDER, 21),
            ("• Bài học 02-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
