"""Manim 3D-neon reel (>= 3 min): Line, Line Segment, and Ray via Parameter θ.
Lesson: 02-01-01 Line, line segment, ray (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-01-01 ────────────────────────────────
X1 = np.array([1.0, 2.0])
X2 = np.array([5.0, 4.0])
P_SEG = 0.25 * X1 + 0.75 * X2     # (4.0, 3.5)
P_OUT = 1.5 * X1 - 0.5 * X2       # (-1.0, 1.0)
V_DIR = X2 - X1                   # (4.0, 2.0)
P_RAY = X1 + 2.0 * V_DIR          # (9.0, 6.0)
assert np.allclose(P_SEG, [4.0, 3.5])
assert np.allclose(P_OUT, [-1.0, 1.0])
assert np.allclose(V_DIR, [4.0, 2.0])
assert np.allclose(P_RAY, [9.0, 6.0])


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


class OptLineSegRay(Scene):
    def construct(self):
        stars = make_starfield(90, seed=211)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · ĐỐI TƯỢNG HÌNH HỌC SƠ CẤP", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Đường Thẳng, Đoạn Thẳng & Tia", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Một tham số θ · Ba hình học", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Map world coords x in [-2, 10], y in [0, 7] into stage
        def pt(x, y):
            return np.array([-2.15 + (x + 1.5) * 0.42, -1.65 + y * 0.58, 0.0])

        ax_x = Arrow(pt(-1.8, 0), pt(9.8, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt(0, -0.4), pt(0, 6.8), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        d1 = Dot(pt(1, 2), radius=0.095, color=GOLD)
        l1 = Text("x₁=(1,2)", font=SANS, font_size=18, color=GOLD).next_to(d1, UP, buff=0.14)
        d2 = Dot(pt(5, 4), radius=0.095, color=CYAN)
        l2 = Text("x₂=(5,4)", font=SANS, font_size=18, color=CYAN).next_to(d2, UP, buff=0.14)
        base_g = VGroup(ax_x, ax_y, d1, l1, d2, l2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Full Line x(θ) = θx₁ + (1−θ)x₂, θ ∈ ℝ (hit θ = 1.5!)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Đường thẳng: x(θ) = θx₁ + (1 − θ)x₂  (θ ∈ ℝ)", color=SKY, size=23, y=4.05)
        card1 = badge_box([
            ("Ví dụ bài học:  x₁ = (1, 2),  x₂ = (5, 4)", GOLD, 22),
            ("• Khi θ chạy tự do trên ℝ, x(θ) quét cả đường thẳng vô hạn!", SKY, 21),
            ("• Tại θ = 1.5 (ngoài [0,1]): x(1.5) = 1.5(1,2) − 0.5(5,4) = (−1, 1).", CORAL, 20),
            ("• Điểm (−1, 1) vượt quá đầu mút x₁ về phía trái!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=SKY)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(base_g), FadeIn(card1), run_time=2.0)

        full_line = Line(pt(-1.5, 0.75), pt(9.5, 6.25), color=SKY, stroke_width=3.6, stroke_opacity=0.65)
        self.play(Create(full_line), run_time=1.5)

        th_tr = ValueTracker(0.0)

        def make_line_walker():
            th = th_tr.get_value()
            pos = th * X1 + (1.0 - th) * X2
            p = pt(pos[0], pos[1])
            inside = 0.0 <= th <= 1.0
            col = MINT if inside else CORAL
            dot = Dot(p, radius=0.105, color=col)
            ring = Circle(radius=0.20, color=col, stroke_width=2.8).move_to(p)
            bar_bg = Line([-2.2, 2.65, 0], [2.2, 2.65, 0], color=WHITE, stroke_opacity=0.25, stroke_width=5.0)
            # Map th in [-1, 2] to [-2.2, 2.2]
            sx = -2.2 + (max(-1.0, min(2.0, th)) + 1.0) / 3.0 * 4.4
            knob = Dot([sx, 2.65, 0], radius=0.11, color=col)
            txt = Text(f"θ = {th:+.2f}  ⇒  x(θ) = ({pos[0]:+.2f}, {pos[1]:+.2f})", font=SANS, font_size=21, color=col).scale_to_fit_width(5.15).move_to([0, -2.15, 0])
            return VGroup(bar_bg, knob, dot, ring, txt)

        walk_obj = always_redraw(make_line_walker)
        self.add(walk_obj)
        self.play(th_tr.animate.set_value(1.5), run_time=12.0, rate_func=smooth)
        out_lbl = Text("x(1.5) = (−1, 1) ngoài đoạn!", font=SANS, font_size=18, color=CORAL).next_to(pt(-1, 1), RIGHT, buff=0.16).shift(DOWN * 0.42)
        self.play(FadeIn(out_lbl), run_time=1.0)
        self.wait(5.5)
        self.play(th_tr.animate.set_value(-0.6), run_time=10.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(1.5), run_time=6.5, rate_func=smooth)
        self.wait(2.5)

        self.remove(walk_obj)
        self.play(FadeOut(Group(cap1, card1, full_line, out_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Line Segment 0 ≤ θ ≤ 1 (hit θ = 0.25 -> (4, 3.5)!)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Đoạn thẳng: 0 ≤ θ ≤ 1  (Cân bằng trọng số)", color=MINT, size=24, y=4.05)
        card2 = badge_box([
            ("Giới hạn 0 ≤ θ ≤ 1 giữ điểm nằm gọn giữa x₁ và x₂:", GOLD, 22),
            ("• θ = 1 tại x₁ = (1,2)   |   θ = 0 tại x₂ = (5,4).", CYAN, 21),
            ("• Tại θ = 0.25:  x(0.25) = 0.25(1,2) + 0.75(5,4) = (4, 3.5).", MINT, 20),
            ("• Vì 1 − θ = 0.75 gấp 3 lần θ = 0.25 → gần x₂ hơn gấp 3 lần!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        seg = Line(pt(1, 2), pt(5, 4), color=MINT, stroke_width=6.0)
        self.play(Create(seg), run_time=1.4)

        seg_tr = ValueTracker(1.0)

        def make_seg_balance():
            th = seg_tr.get_value()
            pos = th * X1 + (1.0 - th) * X2
            p = pt(pos[0], pos[1])
            hit = abs(th - 0.25) < 0.03
            col = GOLD if hit else MINT
            dot = Dot(p, radius=0.11, color=col)
            ring = Circle(radius=0.20, color=col, stroke_width=3.0).move_to(p)
            # Two horizontal weight gauge bars at top of stage
            w_max = 2.0
            b1 = Rectangle(width=max(0.05, th * w_max), height=0.24, fill_color=GOLD, fill_opacity=0.85, stroke_width=0).move_to([-2.35, 2.48, 0], aligned_edge=LEFT)
            b2 = Rectangle(width=max(0.05, (1.0 - th) * w_max), height=0.24, fill_color=CYAN, fill_opacity=0.85, stroke_width=0).move_to([0.35, 2.48, 0], aligned_edge=LEFT)
            t1 = Text(f"θ={th:.2f}", font=SANS, font_size=18, color=GOLD).next_to(b1, UP, buff=0.08)
            t2 = Text(f"1−θ={1-th:.2f}", font=SANS, font_size=18, color=CYAN).next_to(b2, UP, buff=0.08)
            read = Text(f"x({th:.2f}) = ({pos[0]:.2f}, {pos[1]:.2f})", font=SANS, font_size=21, color=col).scale_to_fit_width(5.15).move_to([0, -2.15, 0])
            return VGroup(dot, ring, b1, b2, t1, t2, read)

        seg_obj = always_redraw(make_seg_balance)
        self.add(seg_obj)
        self.play(seg_tr.animate.set_value(0.25), run_time=10.0, rate_func=smooth)
        pseg_lbl = Text("x(0.25) = (4, 3.5) ✓", font=SANS, font_size=18, color=GOLD).next_to(pt(4, 3.5), DR, buff=0.14).shift(DOWN * 0.22)
        self.play(FadeIn(pseg_lbl), run_time=1.0)
        self.wait(6.5)
        self.play(seg_tr.animate.set_value(0.0), run_time=5.0, rate_func=smooth)
        self.play(seg_tr.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        self.play(seg_tr.animate.set_value(0.25), run_time=6.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(seg_obj)
        self.play(FadeOut(Group(cap2, card2, seg, pseg_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Ray x(t) = x₁ + t v, v = (4, 2), t ≥ 0 (hit t = 2 -> (9, 6)!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Tia: x(t) = x₁ + t v  (v = x₂ − x₁, t ≥ 0)", color=LAVENDER, size=23, y=4.05)
        card3 = badge_box([
            ("Tia xuất phát từ x₁ = (1, 2) theo hướng v = x₂ − x₁ = (4, 2):", GOLD, 21),
            ("• t = 0 tại gốc x₁   |   t = 1 đi qua x₂ = (5, 4).", CYAN, 21),
            ("• Tại t = 2:  x(2) = (1, 2) + 2(4, 2) = (9, 6)!", LAVENDER, 21),
            ("• Trong tối ưu hóa: tìm kiếm đường thẳng x⁽ᵏ⁺¹⁾ = x⁽ᵏ⁾ + t d!", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        v_arr = Arrow(pt(1, 2), pt(5, 4), buff=0, color=GOLD, stroke_width=4.5)
        v_lbl = Text("v = (4, 2)", font=SANS, font_size=19, color=GOLD).move_to(pt(3.0, 2.55))
        self.play(GrowArrow(v_arr), FadeIn(v_lbl), run_time=1.8)

        t_ray = ValueTracker(0.01)

        def make_ray_beam():
            tv = t_ray.get_value()
            pos = X1 + tv * V_DIR
            p = pt(pos[0], pos[1])
            hit = abs(tv - 2.0) < 0.06
            col = GOLD if hit else LAVENDER
            beam = Arrow(pt(1, 2), p, buff=0, color=col, stroke_width=5.2)
            tip = Dot(p, radius=0.105, color=WHITE)
            read = Text(f"t = {tv:.2f} ≥ 0  ⇒  x(t) = ({pos[0]:.2f}, {pos[1]:.2f})", font=SANS, font_size=21, color=col).scale_to_fit_width(5.15).move_to([0, -2.15, 0])
            return VGroup(beam, tip, read)

        ray_obj = always_redraw(make_ray_beam)
        self.add(ray_obj)
        self.play(t_ray.animate.set_value(2.0), run_time=14.0, rate_func=smooth)
        pray_lbl = Text("x(2) = (9, 6) ✓", font=SANS, font_size=18, color=GOLD).next_to(pt(9, 6), DL, buff=0.16)
        self.play(FadeIn(pray_lbl), run_time=1.0)
        self.wait(6.0)
        self.play(t_ray.animate.set_value(0.4), run_time=7.0, rate_func=smooth)
        self.play(t_ray.animate.set_value(2.0), run_time=7.0, rate_func=smooth)
        self.wait(4.5)

        self.remove(ray_obj)
        self.play(FadeOut(Group(cap3, card3, v_arr, v_lbl, pray_lbl, base_g)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~30s): Side-by-Side Comparison of the 3 Domains of θ
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("So sánh 3 miền tham số → 3 họ tập hợp lớn", color=GOLD, size=24, y=4.05)
        card4 = badge_box([
            ("Miền tham số θ quyết định bản chất hình học của tập hợp:", GOLD, 22),
            ("• θ ∈ ℝ      →  Đường thẳng  →  Khuôn mẫu TẬP AFFINE", SKY, 21),
            ("• 0 ≤ θ ≤ 1  →  Đoạn thẳng   →  Khuôn mẫu TẬP LỒI", MINT, 21),
            ("• t ≥ 0      →  Tia (Ray)    →  Khuôn mẫu HÌNH NÓN & hướng vô hạn", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        rows = VGroup()
        specs = [
            ("Đường thẳng (θ ∈ ℝ)", 1.9, SKY, -2.3, 2.3),
            ("Đoạn thẳng (0 ≤ θ ≤ 1)", 0.35, MINT, -0.9, 0.9),
            ("Tia (t ≥ 0)", -1.2, LAVENDER, -0.9, 2.3),
        ]
        for label, yy, col, x0, x1 in specs:
            t_lbl = Text(label, font=SANS, font_size=20, color=col).move_to([0, yy + 0.55, 0])
            ln = Arrow([x0, yy, 0], [x1, yy, 0], buff=0, color=col, stroke_width=5.0) if x1 > 1.5 else Line([x0, yy, 0], [x1, yy, 0], color=col, stroke_width=6.0)
            p_a = Dot([-0.9, yy, 0], radius=0.09, color=GOLD)
            p_b = Dot([0.9, yy, 0], radius=0.09, color=CYAN)
            rows.add(VGroup(t_lbl, ln, p_a, p_b))

        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.4) for r in rows], lag_ratio=0.35), run_time=4.5)
        # Pulse dots along all 3 simultaneously!
        pulse = ValueTracker(0.0)

        def make_trio_dots():
            u = pulse.get_value()
            x_line = 2.1 * math.sin(u)
            x_seg = 0.9 * math.sin(u * 1.2)
            x_ray = -0.9 + 3.0 * (0.5 + 0.5 * math.sin(u * 0.9))
            return VGroup(
                Dot([x_line, 1.9, 0], radius=0.11, color=WHITE),
                Dot([x_seg, 0.35, 0], radius=0.11, color=WHITE),
                Dot([x_ray, -1.2, 0], radius=0.11, color=WHITE),
            )

        trio_d = always_redraw(make_trio_dots)
        self.add(trio_d)
        self.play(pulse.animate.set_value(4.0 * math.pi), run_time=22.0, rate_func=linear)
        self.wait(3.0)
        self.remove(trio_d)
        self.play(FadeOut(Group(cap4, card4, rows)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Đường thẳng, Đoạn thẳng & Tia", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Đường thẳng:  x(θ) = θx₁ + (1−θ)x₂,  θ ∈ ℝ  (không chặn).", SKY, 21),
            ("2. Đoạn thẳng:   0 ≤ θ ≤ 1  (nối kín hai đầu mút x₁, x₂).", MINT, 21),
            ("3. Tia:          x(t) = x₀ + t v,  t ≥ 0  (một hướng v ≠ 0).", LAVENDER, 21),
            ("4. Ứng dụng:     tìm kiếm đường thẳng & hướng vô hạn trong ℝⁿ.", GOLD, 21),
            ("• Bài học 02-01-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
