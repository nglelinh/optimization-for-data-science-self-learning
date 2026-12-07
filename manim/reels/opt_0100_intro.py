"""Manim 3D-neon reel (>= 3 min): Chapter 01 Introduction — Convex vs Non-Convex, ERM & Problem Hierarchy.
Lesson: 01-00 Giới thiệu (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-00 ────────────────────────────────
# Convex function: f1(x) = (x - 2)^2 => unique global min at x* = 2, f1(2) = 0
def f1(x):
    return (x - 2.0) ** 2

assert abs(f1(2.0) - 0.0) < 1e-9

# Non-convex function: f2(x) = 1/4 x^4 - 1/3 x^3 - x^2
# f2'(x) = x^3 - x^2 - 2x = x(x - 2)(x + 1) => critical points -1, 0, 2
def f2(x):
    return 0.25 * (x ** 4) - (1.0 / 3.0) * (x ** 3) - (x ** 2)

def f2p(x):
    return (x ** 3) - (x ** 2) - 2.0 * x

def f2pp(x):
    return 3.0 * (x ** 2) - 2.0 * x - 2.0

assert abs(f2p(-1.0)) < 1e-9 and f2pp(-1.0) == 3.0
assert abs(f2(-1.0) - (-5.0 / 12.0)) < 1e-9
assert abs(f2p(0.0)) < 1e-9 and f2pp(0.0) == -2.0
assert abs(f2(0.0) - 0.0) < 1e-9
assert abs(f2p(2.0)) < 1e-9 and f2pp(2.0) == 6.0
assert abs(f2(2.0) - (-8.0 / 3.0)) < 1e-9
assert abs(f2(2.0) / f2(-1.0) - 6.4) < 1e-9

# ERM toy convex objective: L(w) = 0.5*(w - 2.4)^2 + 0.35, R(w) = 0.5*w^2
# Min of L(w) + lam*R(w) is w*(lam) = 2.4 / (1 + lam)
def w_star_erm(lam):
    return 2.4 / (1.0 + lam)

assert abs(w_star_erm(0.0) - 2.4) < 1e-9
assert abs(w_star_erm(1.0) - 1.2) < 1e-9
assert abs(w_star_erm(2.0) - 0.8) < 1e-9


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


class OptCh01Intro(Scene):
    def construct(self):
        stars = make_starfield(90, seed=100)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Rockafellar 1993 & Convex Bowl f1(x) = (x - 2)^2
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · GIỚI THIỆU TỐI ƯU HÓA LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ranh giới Lồi & Không Lồi", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Cánh cửa Tối ưu hóa Hiện đại", size=41, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Hàm lồi f₁(x) = (x − 2)² · Mọi đường đi đều về đúng một đáy!", color=MINT, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        # Coordinate mapping for Act 1: x in [-1.5, 5.5], y in [-1.0, 12.5]
        def pt1(x, y):
            sx = -2.4 + (x + 1.5) * (4.8 / 7.0)
            sy = -1.75 + (y + 0.5) * (3.9 / 13.0)
            return np.array([sx, sy, 0.0])

        ax1_x = Arrow(pt1(-1.4, 0), pt1(5.4, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -0.5), pt1(0, 11.8), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lbl1_x = Text("x", font=SANS, font_size=20, color=WHITE).next_to(ax1_x.get_end(), DOWN, buff=0.12)
        lbl1_y = Text("f₁(x)", font=SANS, font_size=20, color=MINT).next_to(ax1_y.get_end(), RIGHT, buff=0.12)

        xs1 = np.linspace(-1.3, 5.3, 120)
        curve1 = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly([pt1(x, f1(x)) for x in xs1])
        glow1 = curve1.copy().set_stroke(MINT, width=12, opacity=0.18)

        min1_dot = Dot(pt1(2.0, 0.0), radius=0.10, color=GOLD)
        min1_lbl = Text("x* = 2 (Đáy toàn cục duy nhất)", font=SANS, font_size=20, color=GOLD).move_to([0.45, -2.18, 0])

        card1 = badge_box([
            ("Rockafellar (1993): Ranh giới thật sự là Lồi vs. Không lồi!", GOLD, 22),
            ("• f₁(x) = (x − 2)² có f₁'(2) = 0 và f₁''(x) = 2 > 0 mọi nơi.", WHITE, 21),
            ("• Dù xuất phát bên trái (x₀ = −1) hay phải (x₀ = +5)...", CYAN, 21),
            ("  cả hai bóng hạ dốc đều trượt về đúng đáy duy nhất x* = 2!", MINT, 21),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(Create(ax1_x), Create(ax1_y), FadeIn(lbl1_x), FadeIn(lbl1_y), Create(glow1), Create(curve1), FadeIn(card1), run_time=2.2)

        t1 = ValueTracker(0.0)

        def make_balls1():
            s = t1.get_value()
            xl = -1.0 + (2.0 - (-1.0)) * (1.0 - math.exp(-4.2 * s))
            xr = 5.0 + (2.0 - 5.0) * (1.0 - math.exp(-4.2 * s))
            g = VGroup()
            pl = pt1(xl, f1(xl))
            pr = pt1(xr, f1(xr))
            g.add(Dot(pl, radius=0.16, color=CYAN).set_opacity(0.30))
            g.add(Dot(pl, radius=0.095, color=CYAN))
            g.add(Dot(pr, radius=0.16, color=GOLD).set_opacity(0.30))
            g.add(Dot(pr, radius=0.095, color=GOLD))
            info = Text(
                f"Trái: x = {xl:.2f}  |  Phải: x = {xr:.2f}  →  x* = 2.00",
                font=SANS, font_size=19, color=SKY,
            )
            if info.width > 5.25:
                info.scale_to_fit_width(5.25)
            info.move_to([0, 2.88, 0])
            g.add(info)
            return g

        b1_dyn = always_redraw(make_balls1)
        self.add(b1_dyn)
        self.play(t1.animate.set_value(1.0), run_time=12.0, rate_func=linear)
        self.play(FadeIn(min1_dot), FadeIn(min1_lbl), run_time=1.2)
        self.wait(19.8)

        self.remove(b1_dyn)
        self.play(FadeOut(Group(cap1, card1, ax1_x, ax1_y, lbl1_x, lbl1_y, glow1, curve1, min1_dot, min1_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Local Minimum Trap f2(x) = 1/4 x^4 - 1/3 x^3 - x^2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Hàm không lồi f₂(x) = ¼x⁴ − ⅓x³ − x² · Bẫy cực tiểu địa phương!", color=CORAL, size=23, y=4.05)
        card2 = badge_box([
            ("f₂'(x) = x(x − 2)(x + 1) = 0  ⇒  ba điểm dừng: −1, 0, 2", GOLD, 22),
            ("• x = −1: f₂ = −5/12 ≈ −0.42 (Bẫy địa phương, f₂'' = 3 > 0)", CORAL, 20),
            ("• x = 0: f₂ = 0 (Đỉnh đồi cực đại địa phương, f₂'' = −2 < 0)", LAVENDER, 20),
            ("• x = 2: f₂ = −8/3 ≈ −2.67 (Đáy toàn cục, sâu gấp 6.4 lần!)", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x, y):
            sx = -2.35 + (x + 2.2) * (4.7 / 5.2)
            sy = 0.55 + y * 0.68
            return np.array([sx, sy, 0.0])

        ax2_x = Arrow(pt2(-2.15, 0), pt2(2.95, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -3.1), pt2(0, 2.6), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)

        xs2 = np.linspace(-1.95, 2.72, 160)
        curve2 = VMobject(color=PINK, stroke_width=4.5).set_points_smoothly([pt2(x, f2(x)) for x in xs2])
        glow2 = curve2.copy().set_stroke(PINK, width=12, opacity=0.18)

        d_loc = Dot(pt2(-1.0, f2(-1.0)), radius=0.09, color=CORAL)
        l_loc = Text("Bẫy: (−1, −0.42)", font=SANS, font_size=18, color=CORAL).next_to(d_loc, DOWN, buff=0.22)
        d_max = Dot(pt2(0.0, 0.0), radius=0.08, color=LAVENDER)
        l_max = Text("Đỉnh: (0, 0)", font=SANS, font_size=18, color=LAVENDER).next_to(d_max, UP, buff=0.18)
        d_glo = Dot(pt2(2.0, f2(2.0)), radius=0.10, color=MINT)
        l_glo = Text("Toàn cục: (2, −2.67)", font=SANS, font_size=18, color=MINT).next_to(d_glo, DOWN, buff=0.20)

        self.play(Create(ax2_x), Create(ax2_y), Create(glow2), Create(curve2), run_time=2.2)

        # Simulate exact gradient flow from x0 = -2.0 (trapped) and x0 = 0.45 (global min)
        tr_a = [-1.92]
        tr_b = [0.45]
        for _ in range(120):
            tr_a.append(tr_a[-1] - 0.04 * f2p(tr_a[-1]))
            tr_b.append(tr_b[-1] - 0.04 * f2p(tr_b[-1]))

        t2 = ValueTracker(0.0)

        def make_balls2():
            idx = int(round(t2.get_value() * (len(tr_a) - 1)))
            xa = tr_a[idx]
            xb = tr_b[idx]
            pa = pt2(xa, f2(xa))
            pb = pt2(xb, f2(xb))
            g = VGroup()
            g.add(Dot(pa, radius=0.17, color=CORAL).set_opacity(0.30))
            g.add(Dot(pa, radius=0.095, color=CORAL))
            g.add(Dot(pb, radius=0.17, color=MINT).set_opacity(0.30))
            g.add(Dot(pb, radius=0.095, color=MINT))
            status = Text(
                f"Đỏ (x₀=−2): f={f2(xa):.2f} (MẮC KẸT!)  |  Xanh: f={f2(xb):.2f}",
                font=SANS, font_size=18, color=GOLD,
            )
            if status.width > 5.25:
                status.scale_to_fit_width(5.25)
            status.move_to([0, 2.88, 0])
            g.add(status)
            return g

        b2_dyn = always_redraw(make_balls2)
        self.add(b2_dyn)
        self.play(t2.animate.set_value(1.0), run_time=14.0, rate_func=linear)
        self.play(FadeIn(d_loc), FadeIn(l_loc), FadeIn(d_max), FadeIn(l_max), FadeIn(d_glo), FadeIn(l_glo), run_time=1.8)
        self.wait(23.6)

        self.remove(b2_dyn)
        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, glow2, curve2, d_loc, l_loc, d_max, l_max, d_glo, l_glo)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): ERM in Machine Learning: min (1/n)Σℓ + λ R(w)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Khuôn mẫu Học máy (ERM): min (1/n)Σ ℓ(h_w(xᵢ), yᵢ) + λ R(w)", color=CYAN, size=22, y=4.05)
        card3 = badge_box([
            ("Mọi mô hình ML đều quy về:  min_w  Mất mát + λ · Điều chuẩn", GOLD, 21),
            ("• Đường xanh dương: rủi ro thực nghiệm L(w) = ½(w − 2.4)².", SKY, 21),
            ("• Đường tím: thành phần phạt λ R(w) = ½ λ w² kéo w về 0.", LAVENDER, 21),
            ("• Tăng λ ⇒ tổng lồi (vàng) dịch cực tiểu w*(λ) = 2.4/(1+λ)!", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(w, val):
            sx = -2.35 + (w + 0.6) * (4.7 / 4.2)
            sy = -1.75 + val * 0.85
            return np.array([sx, sy, 0.0])

        ax3_x = Arrow(pt3(-0.6, 0), pt3(3.6, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -0.3), pt3(0, 4.9), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        lbl3_x = Text("w", font=SANS, font_size=20, color=WHITE).next_to(ax3_x.get_end(), DOWN, buff=0.12)
        ws3 = np.linspace(-0.4, 3.4, 100)
        loss_curve = VMobject(color=SKY, stroke_width=3.2, stroke_opacity=0.75).set_points_smoothly(
            [pt3(w, 0.5 * (w - 2.4) ** 2 + 0.25) for w in ws3]
        )
        loss_lbl = Text("L(w) dữ liệu", font=SANS, font_size=18, color=SKY).move_to(pt3(3.0, 1.0))

        self.play(Create(ax3_x), Create(ax3_y), FadeIn(lbl3_x), Create(loss_curve), FadeIn(loss_lbl), run_time=2.0)

        lam_tr = ValueTracker(0.0)

        def make_erm():
            lam = lam_tr.get_value()
            g = VGroup()
            if lam > 0.02:
                reg_pts = [pt3(w, 0.5 * lam * w ** 2) for w in ws3 if 0.5 * lam * w ** 2 <= 4.6]
                if len(reg_pts) > 2:
                    g.add(VMobject(color=LAVENDER, stroke_width=2.8, stroke_opacity=0.7).set_points_smoothly(reg_pts))
            tot_pts = []
            for w in ws3:
                val = 0.5 * (w - 2.4) ** 2 + 0.25 + 0.5 * lam * w ** 2
                if val <= 4.7:
                    tot_pts.append(pt3(w, val))
            if len(tot_pts) > 2:
                g.add(VMobject(color=GOLD, stroke_width=4.4).set_points_smoothly(tot_pts))
            ws = w_star_erm(lam)
            vs = 0.5 * (ws - 2.4) ** 2 + 0.25 + 0.5 * lam * ws ** 2
            p_opt = pt3(ws, vs)
            g.add(DashedLine(pt3(ws, 0), p_opt, color=MINT, stroke_width=2.0))
            g.add(Dot(p_opt, radius=0.16, color=MINT).set_opacity(0.35))
            g.add(Dot(p_opt, radius=0.09, color=MINT))
            g.add(Text(f"λ = {lam:.2f}  ⇒  w*(λ) = {ws:.2f}", font=SANS, font_size=22, color=GOLD).move_to([0, 2.95, 0]))
            return g

        erm_dyn = always_redraw(make_erm)
        self.add(erm_dyn)
        self.play(lam_tr.animate.set_value(2.0), run_time=14.0, rate_func=smooth)
        self.wait(3.0)
        self.play(lam_tr.animate.set_value(0.5), run_time=8.0, rate_func=smooth)
        self.wait(10.6)

        self.remove(erm_dyn)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_y, lbl3_x, loss_curve, loss_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Convex Hierarchy Map: LS ⊂ LP ⊂ QP ⊂ SOCP ⊂ SDP
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ phân cấp các họ bài toán tối ưu hóa lồi kinh điển", color=GOLD, size=24, y=4.05)
        card4 = badge_box([
            ("Từ đơn giản đến tổng quát — tất cả đều giải được đa thức!", GOLD, 22),
            ("• LS (Bình phương tối thiểu) & LP (Tuyến tính): nền tảng nhanh nhất.", MINT, 20),
            ("• QP (Bậc hai): Markowitz, SVM  |  SOCP: Nón bậc hai, bền vững.", CYAN, 20),
            ("• SDP (Bán xác định): Tối ưu trên ma trận X ⪰ 0, nới lỏng tổ hợp.", PINK, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        tiers = [
            ("SDP · Ma trận X ⪰ 0", 5.2, 4.7, PINK, 0.35),
            ("SOCP · Nón bậc hai ‖Ax+b‖₂", 4.4, 3.8, LAVENDER, 0.12),
            ("QP · Hàm bậc hai ½xᵀPx", 3.6, 2.9, CYAN, -0.10),
            ("LP · Tuyến tính cᵀx, Ax ≤ b", 2.8, 2.0, GOLD, -0.32),
            ("LS · ‖Ax − b‖₂²", 1.9, 1.15, MINT, -0.52),
        ]
        boxes = VGroup()
        for label, bw, bh, col, cy in tiers:
            rect = RoundedRectangle(
                width=bw, height=bh, corner_radius=0.28,
                fill_color=col, fill_opacity=0.10,
                stroke_color=col, stroke_width=3.0,
            ).move_to([0, cy, 0])
            txt = Text(label, font=SANS, font_size=19, color=col)
            if txt.width > bw - 0.3:
                txt.scale_to_fit_width(bw - 0.3)
            txt.move_to([0, cy + bh / 2.0 - 0.34, 0])
            grp = VGroup(rect, txt)
            boxes.add(grp)

        # Reveal from innermost (LS) outward to SDP!
        for grp in reversed(boxes):
            self.play(GrowFromCenter(grp), run_time=2.6)
            self.wait(1.6)

        # Pulse highlight sweep across all 5 layers
        for grp in reversed(boxes):
            self.play(Indicate(grp[0], color=WHITE, scale_factor=1.03), run_time=1.2)
        self.wait(10.6)

        self.play(FadeOut(Group(cap4, card4, boxes)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Chương 01 Giới thiệu Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Ba thành phần chuẩn: biến x, mục tiêu f₀(x), ràng buộc C.", CYAN, 22),
            ("2. Hàm lồi: mọi cực tiểu địa phương đều là cực tiểu toàn cục.", MINT, 22),
            ("3. Hàm không lồi dễ mắc kẹt ở bẫy nông (f₂ tại x = −1 vs x = 2).", CORAL, 21),
            ("4. Học máy ERM = mất mát dữ liệu + điều chuẩn λ R(w).", GOLD, 22),
            ("5. Phân cấp lồi: LS ⊂ LP ⊂ QP ⊂ SOCP ⊂ SDP · Bài học 01-00.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
