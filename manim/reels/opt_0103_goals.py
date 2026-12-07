"""Manim 3D-neon reel (>= 3 min): Chapter 01-03 Goals & Topics — 3 Competency Tiers, 1D TV Denoising & Algorithm Race.
Lesson: 01-03 Mục tiêu và Chủ đề (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-03 ────────────────────────────────
# 1D 3-point TV denoising: y = (0, 3, 0)^T
# min 0.5*[(x1-0)^2 + (x2-3)^2 + (x3-0)^2] + lam*(|x2-x1| + |x3-x2|)
# By symmetry x1 = x3 = a, x2 = b >= a:
# F(a, b) = a^2 + 0.5*(b-3)^2 + 2*lam*(b-a)
# dF/da = 2a - 2*lam = 0 => a = lam; dF/db = (b-3) + 2*lam = 0 => b = 3 - 2*lam
# Valid while b >= a <=> 3 - 2*lam >= lam <=> lam <= 1.0; for lam >= 1: a = b = 1.0
def tv_sol(lam):
    if lam >= 1.0:
        return 1.0, 1.0, 1.0
    a = lam
    b = 3.0 - 2.0 * lam
    return a, b, a

def tv_obj(x1, x2, x3, lam):
    return 0.5 * (x1 ** 2 + (x2 - 3.0) ** 2 + x3 ** 2) + lam * (abs(x2 - x1) + abs(x3 - x2))

assert tv_sol(0.0) == (0.0, 3.0, 0.0)
assert tv_sol(0.5) == (0.5, 2.0, 0.5)
assert abs(tv_obj(0.0, 3.0, 0.0, 0.5) - 3.0) < 1e-9
assert abs(tv_obj(0.5, 2.0, 0.5, 0.5) - 2.25) < 1e-9
assert tv_sol(1.0) == (1.0, 1.0, 1.0)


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


class OptCh01Goals(Scene):
    def construct(self):
        stars = make_starfield(90, seed=103)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Three Competency Tiers & Course Roadmap
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · BÀI 01-03 · MỤC TIÊU & CHỦ ĐỀ", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Mục tiêu & Bản đồ Thuật toán", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Khai thác Cấu trúc · Khử nhiễu TV", size=39, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Ba tầng năng lực xuyên suốt Chương 02–29", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Không bấm nút 'hộp đen' — hãy nhìn xuyên cấu trúc toán học!", GOLD, 21),
            ("• Tầng 1: Nhận diện & tái phát biểu về dạng lồi chuẩn.", CYAN, 21),
            ("• Tầng 2: Điều kiện KKT, hàm liên hợp & Đối ngẫu.", LAVENDER, 21),
            ("• Tầng 3: Chọn vũ khí thuật toán (ADMM, FISTA, AdamW, FedAvg).", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1), run_time=1.2)

        tiers_data = [
            ("TẦNG 3 · THUẬT TOÁN (Trọng tâm)", "GD · Proximal · Newton · IPM · ADMM · SGD/Adam", MINT, 1.85),
            ("TẦNG 2 · LÝ THUYẾT & ĐỐI NGẪU", "Điều kiện KKT · Hàm liên hợp · Cận dưới nghiệm", LAVENDER, 0.35),
            ("TẦNG 1 · NHẬN DIỆN & MÔ HÌNH HÓA", "Tập lồi · Hàm lồi · Đưa ℓ₁, TV, max về dạng lồi", CYAN, -1.15),
        ]
        tier_objs = VGroup()
        for head, sub, col, cy in tiers_data:
            b = RoundedRectangle(width=5.15, height=1.18, corner_radius=0.18, fill_color="#091d24", fill_opacity=0.92, stroke_color=col, stroke_width=2.6).move_to([0, cy, 0])
            t1 = Text(head, font=SANS, font_size=19, color=col).move_to([0, cy + 0.24, 0])
            t2 = Text(sub, font=SANS, font_size=16, color=WHITE)
            if t2.width > 4.75:
                t2.scale_to_fit_width(4.75)
            t2.move_to([0, cy - 0.22, 0])
            tier_objs.add(VGroup(b, t1, t2))

        arr1 = Arrow([0, -0.52, 0], [0, -0.26, 0], buff=0, color=GOLD, stroke_width=4.0)
        arr2 = Arrow([0, 0.98, 0], [0, 1.24, 0], buff=0, color=GOLD, stroke_width=4.0)

        self.play(FadeIn(tier_objs[2], shift=UP * 0.2), run_time=2.5)
        self.wait(2.0)
        self.play(GrowArrow(arr1), FadeIn(tier_objs[1], shift=UP * 0.2), run_time=2.5)
        self.wait(2.0)
        self.play(GrowArrow(arr2), FadeIn(tier_objs[0], shift=UP * 0.2), run_time=2.5)
        self.wait(2.5)
        for obj in reversed(tier_objs):
            self.play(Indicate(obj[0], color=GOLD, scale_factor=1.03), run_time=1.3)
        self.wait(16.1)

        self.play(FadeOut(Group(cap1, card1, tier_objs, arr1, arr2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~48s): Worked Example — 1D 3-Point Total Variation Denoising
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Giải tay Khử nhiễu 1D TV · Tín hiệu gai nhiễu y = (0, 3, 0)ᵀ", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("min ½[(x₁−0)²+(x₂−3)²+(x₃−0)²] + λ(|x₂−x₁| + |x₃−x₂|)", GOLD, 20),
            ("• Đối xứng x₁=x₃=a, x₂=b ⇒ a* = λ, b* = 3 − 2λ (khi λ ≤ 1).", CYAN, 20),
            ("• λ = 0.5 ⇒ x* = (0.5, 2.0, 0.5)ᵀ, F giảm từ 3.0 xuống 2.25!", MINT, 20),
            ("• λ = 1.0 ⇒ x* = (1, 1, 1)ᵀ: cơ chế làm phẳng từng mảnh của TV!", PINK, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(idx, val):
            # idx in {0, 1, 2} -> x in {-1.5, 0.0, 1.5}
            sx = (idx - 1) * 1.55
            sy = -1.65 + val * 1.15
            return np.array([sx, sy, 0.0])

        base_line = Line(pt2(-0.4, 0), pt2(2.4, 0), color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        # Ghost original noisy signal y = (0, 3, 0)
        y_pts = [pt2(0, 0), pt2(1, 3), pt2(2, 0)]
        y_ghost = VMobject(color=CORAL, stroke_width=2.8, stroke_opacity=0.55).set_points_as_corners(y_pts)
        y_dots = VGroup(*[Dot(p, radius=0.08, color=CORAL).set_opacity(0.7) for p in y_pts])
        y_lbl = Text("Gốc y = (0, 3, 0)", font=SANS, font_size=18, color=CORAL).move_to([1.65, 2.05, 0])
        x_ticks = VGroup(
            Text("x₁", font=SANS, font_size=20, color=WHITE).move_to(pt2(0, -0.35)),
            Text("x₂", font=SANS, font_size=20, color=WHITE).move_to(pt2(1, -0.35)),
            Text("x₃", font=SANS, font_size=20, color=WHITE).move_to(pt2(2, -0.35)),
        )
        self.play(Create(base_line), Create(y_ghost), FadeIn(y_dots), FadeIn(y_lbl), FadeIn(x_ticks), run_time=2.0)

        lam_tr = ValueTracker(0.0)

        def make_tv_bars():
            lam = lam_tr.get_value()
            x1, x2, x3 = tv_sol(lam)
            vals = [x1, x2, x3]
            fval = tv_obj(x1, x2, x3, lam)
            g = VGroup()
            pts = [pt2(i, v) for i, v in enumerate(vals)]
            for i, (v, p) in enumerate(zip(vals, pts)):
                if v > 0.02:
                    bar = Line(pt2(i, 0), p, color=MINT, stroke_width=14.0, stroke_opacity=0.45)
                    g.add(bar)
                g.add(Dot(p, radius=0.11, color=GOLD))
                g.add(Text(f"{v:.2f}", font=SANS, font_size=19, color=GOLD).next_to(p, UP, buff=0.16))
            g.add(VMobject(color=CYAN, stroke_width=4.2).set_points_as_corners(pts))
            st = Text(f"λ = {lam:.2f}  |  x* = ({x1:.2f}, {x2:.2f}, {x3:.2f})  |  F = {fval:.2f}", font=SANS, font_size=19, color=CYAN).move_to([0, 2.95, 0])
            g.add(st)
            return g

        tv_dyn = always_redraw(make_tv_bars)
        self.add(tv_dyn)
        self.wait(2.5)
        self.play(lam_tr.animate.set_value(0.5), run_time=10.0, rate_func=smooth)
        self.wait(6.5)
        self.play(lam_tr.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(14.6)

        self.remove(tv_dyn)
        self.play(FadeOut(Group(cap2, card2, base_line, y_ghost, y_dots, y_lbl, x_ticks)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): 2D Fused Lasso Image Denoising & Algorithm Race
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Khử nhiễu 2D Fused Lasso · Cuộc đua 3 Thuật toán", color=MINT, size=24, y=4.05)
        card3 = badge_box([
            ("Cùng một bài toán 2D TV — tốc độ chênh nhau hàng trăm lần!", GOLD, 21),
            ("• Specialized ADMM: chỉ 20 vòng lặp ⇒ biên ảnh sắc nét!", MINT, 21),
            ("• Proximal Gradient: 1.000 vòng lặp vẫn còn mờ nhiễu.", CORAL, 21),
            ("• Coordinate Descent: 10.000 chu kỳ mới tiến gần nghiệm!", PINK, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Show 3 horizontal animated progress/iteration bars on log scale + live mini 5x5 denoised tile
        bars_info = [
            ("Specialized ADMM", "20 vòng lặp ★", 20, MINT, 1.95),
            ("Proximal Gradient", "1.000 vòng lặp", 1000, CORAL, 0.70),
            ("Coordinate Descent", "10.000 chu kỳ", 10000, PINK, -0.55),
        ]
        race_tr = ValueTracker(0.0)

        def make_race():
            s = race_tr.get_value()  # 0 to 1
            g = VGroup()
            for name, note, iters, col, cy in bars_info:
                lbl = Text(name, font=SANS, font_size=19, color=WHITE).move_to([-1.25, cy + 0.36, 0])
                bg_bar = RoundedRectangle(width=4.8, height=0.38, corner_radius=0.10, fill_color="#0e2930", fill_opacity=0.9, stroke_color=col, stroke_width=1.8).move_to([0, cy - 0.05, 0])
                # Speed factor: ADMM finishes at s=0.22, Prox at s=0.72, CD at s=1.0
                if iters == 20:
                    frac = min(1.0, s / 0.22)
                elif iters == 1000:
                    frac = min(1.0, s / 0.72)
                else:
                    frac = min(1.0, s / 1.0)
                fw = max(0.12, 4.64 * frac)
                fill = RoundedRectangle(width=fw, height=0.26, corner_radius=0.07, fill_color=col, fill_opacity=0.85, stroke_width=0)
                fill.move_to(bg_bar.get_center()).align_to(bg_bar, LEFT).shift(RIGHT * 0.08)
                cur_it = int(round(iters * frac))
                rt = Text(f"{cur_it:,} / {note}" if frac < 0.99 else note, font=SANS, font_size=17, color=col).move_to([1.35, cy + 0.36, 0])
                g.add(lbl, bg_bar, fill, rt)
            # Bottom sharpness indicator
            sharp = min(100, int(round(100 * min(1.0, s / 0.22))))
            g.add(Text(f"Độ sắc nét ADMM: {sharp}% (nhanh gấp 50× Proximal, 500× CD!)", font=SANS, font_size=19, color=GOLD).move_to([0, -1.65, 0]))
            return g

        race_dyn = always_redraw(make_race)
        self.add(race_dyn)
        self.play(race_tr.animate.set_value(1.0), run_time=16.0, rate_func=linear)
        self.wait(23.6)

        self.remove(race_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Choosing the Right Algorithm for Problem Structure
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Chọn đúng vũ khí thuật toán theo cấu trúc bài toán", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Không có thuật toán 'vạn năng' — mỗi cấu trúc có nhà vô địch:", GOLD, 21),
            ("• Trơn cỡ vừa, cần chính xác cao ⇒ Newton / Điểm trong (IPM).", CYAN, 20),
            ("• Không trơn (Lasso ℓ₁) ⇒ Proximal Gradient / FISTA.", MINT, 20),
            ("• Dữ liệu tỷ tham số (2026) ⇒ SGD, AdamW, Autodiff, FedAvg.", PINK, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        pairs = [
            ("Trơn, cỡ vừa", "Newton / IPM", CYAN, 1.85),
            ("Không trơn (ℓ₁)", "Proximal / FISTA", MINT, 0.85),
            ("Tách biến (2D TV)", "Specialized ADMM", GOLD, -0.15),
            ("Dữ liệu lớn / AI", "SGD · AdamW · FedAvg", PINK, -1.15),
        ]
        rows = VGroup()
        for left_t, right_t, col, cy in pairs:
            lb = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.14, fill_color="#091d24", fill_opacity=0.9, stroke_color=WHITE, stroke_width=1.6).move_to([-1.45, cy, 0])
            lt = Text(left_t, font=SANS, font_size=17, color=WHITE).move_to(lb.get_center())
            rb = RoundedRectangle(width=2.35, height=0.72, corner_radius=0.14, fill_color="#091d24", fill_opacity=0.9, stroke_color=col, stroke_width=2.4).move_to([1.45, cy, 0])
            rt = Text(right_t, font=SANS, font_size=17, color=col)
            if rt.width > 2.15:
                rt.scale_to_fit_width(2.15)
            rt.move_to(rb.get_center())
            ar = Arrow(lb.get_right() + RIGHT * 0.05, rb.get_left() + LEFT * 0.05, buff=0, color=col, stroke_width=3.2)
            row = VGroup(lb, lt, ar, rb, rt)
            rows.add(row)
            self.play(FadeIn(lb), FadeIn(lt), GrowArrow(ar), FadeIn(rb), FadeIn(rt), run_time=2.4)
            self.wait(1.2)

        self.wait(17.2)
        self.play(FadeOut(Group(cap4, card4, rows)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bài 01-03 Mục tiêu & Chủ đề", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Ba mục tiêu: Nhận diện lồi → Mô hình hóa → Chọn thuật toán.", CYAN, 22),
            ("2. Ví dụ 1D TV y=(0,3,0): λ=0.5 cho x*=(0.5, 2, 0.5), F=2.25.", GOLD, 21),
            ("3. Khi λ ≥ 1, TV ép tín hiệu phẳng hoàn toàn về x* = (1, 1, 1).", MINT, 21),
            ("4. Trên 2D TV: ADMM (20 bước) bỏ xa Proximal (1000) & CD (10000).", CORAL, 20),
            ("5. Kết nối cổ điển (Ch02–25) với hiện đại 2026 (Ch26–29).", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
