"""Manim 3D-neon reel (>= 3 min): Chapter 01-06 Quiz Review — 3 Convexity Gates, Traps A/B/C, Epigraph |x| & Quiz Calculations.
Lesson: 01-06 Bài tập trắc nghiệm - Bài toán tối ưu hóa (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-06 ────────────────────────────────
# Trap B counterexample: x = (1, 0), y = (-1, 0) in {x1^2+x2^2 >= 1}, midpoint (0, 0) has 0 < 1
X_B = np.array([1.0, 0.0])
Y_B = np.array([-1.0, 0.0])
MID_B = 0.5 * (X_B + Y_B)
assert np.dot(X_B, X_B) >= 1.0 and np.dot(Y_B, Y_B) >= 1.0 and np.dot(MID_B, MID_B) < 1.0

# Quiz Q21: min f(x) = x^2 + 4x + 3 => f'(x) = 2x + 4 = 0 => x* = -2, f(-2) = -1
assert (-2.0) ** 2 + 4.0 * (-2.0) + 3.0 == -1.0

# Quiz Q24-25: min x^2 + y^2 s.t. x + y = 1, x,y >= 0 => x* = (0.5, 0.5), p* = 0.5
assert abs(0.5 ** 2 + 0.5 ** 2 - 0.5) < 1e-9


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


class OptCh01Quiz(Scene):
    def construct(self):
        stars = make_starfield(90, seed=106)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Three Golden Gates for Recognizing Convex Problems
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · BÀI 01-06 · ÔN TẬP TRẮC NGHIỆM", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("3 Chốt Kiểm tra Tính Lồi", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tránh Bẫy & Giải nhanh Quiz", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Phản xạ 5 giây phân loại bài toán Lồi vs. Không lồi", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Ba chốt vàng để bài toán là Tối ưu hóa Lồi:", GOLD, 22),
            ("• Chốt 1: min f₀(x) với f₀ lồi  (hoặc max f₀ với f₀ lõm).", CYAN, 21),
            ("• Chốt 2: Bất đẳng thức gᵢ(x) ≤ 0 với mỗi gᵢ là hàm lồi.", MINT, 21),
            ("• Chốt 3: Đẳng thức hⱼ(x) = aⱼᵀx + bⱼ = 0 BẮT BUỘC là affine!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1), run_time=1.2)

        gates = [
            ("CHỐT 1 · MỤC TIÊU", "min (lồi)  hoặc  max (lõm)", CYAN, 1.85),
            ("CHỐT 2 · BẤT ĐẲNG THỨC", "gᵢ(x) ≤ 0  với gᵢ LỒI  (u ≥ 0 ⇒ u lõm)", MINT, 0.35),
            ("CHỐT 3 · ĐẲNG THỨC", "hⱼ(x) = aⱼᵀx + bⱼ = 0  (PHẢI AFFINE!)", CORAL, -1.15),
        ]
        gate_objs = VGroup()
        for hd, bd, col, cy in gates:
            box = RoundedRectangle(width=5.2, height=1.18, corner_radius=0.18, fill_color="#091d24", fill_opacity=0.92, stroke_color=col, stroke_width=2.8).move_to([0, cy, 0])
            t1 = Text(hd, font=SANS, font_size=19, color=col).move_to([0, cy + 0.25, 0])
            t2 = Text(bd, font=SANS, font_size=17, color=WHITE)
            if t2.width > 4.8:
                t2.scale_to_fit_width(4.8)
            t2.move_to([0, cy - 0.22, 0])
            chk = Text("✓", font=SANS, font_size=28, color=col).move_to([2.25, cy + 0.25, 0])
            g = VGroup(box, t1, t2, chk)
            gate_objs.add(g)
            self.play(FadeIn(g, shift=RIGHT * 0.15), run_time=2.8)
            self.wait(2.2)

        for g in gate_objs:
            self.play(Indicate(g[0], color=GOLD, scale_factor=1.03), run_time=1.2)
        self.wait(15.4)

        self.play(FadeOut(Group(cap1, card1, gate_objs)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~48s): 3 Classic Trap Problems (A, B, C) from the Lesson!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("3 bài toán 'bẫy' A, B, C · Đảo một dấu ≥ thành ≤ đổi tất cả!", color=CORAL, size=22, y=4.05)
        card2 = badge_box([
            ("Kiểm chứng hình học 3 ví dụ kinh điển của bài 01-06:", GOLD, 21),
            ("• A: x₁ + 2x₂ ≤ 4 (Nửa không gian) ⇒ LP ⊂ Lồi ✓", CYAN, 21),
            ("• B: x₁²+x₂² ≥ 1 (Lỗ rỗng giữa): trung điểm (1,0) & (−1,0) là (0,0) ∉ C ⇒ KHÔNG LỒI ✗", CORAL, 19),
            ("• C: x₁²+x₂² ≤ 1 (Đĩa đặc): mọi đoạn thẳng nằm gọn trong C ⇒ LỒI ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Show B (Non-convex exterior with counterexample segment) vs C (Convex solid disk) side-by-side!
        lc = np.array([-1.42, 0.2, 0.0])
        rc = np.array([1.42, 0.2, 0.0])

        # Left: Problem B (x1^2 + x2^2 >= 1) — shaded outer square with circular hole punched out
        b_outer = Square(side_length=2.35, fill_color=CORAL, fill_opacity=0.22, stroke_color=CORAL, stroke_width=2.0).move_to(lc)
        b_hole = Circle(radius=0.78, fill_color="#071f24", fill_opacity=1.0, stroke_color=CORAL, stroke_width=3.2).move_to(lc)
        b_title = Text("B: x₁²+x₂² ≥ 1 (KHÔNG LỒI ✗)", font=SANS, font_size=14, color=CORAL).move_to(lc + UP * 1.55)

        # Right: Problem C (x1^2 + x2^2 <= 1) — solid glowing mint disk
        c_disk = Circle(radius=0.78, fill_color=MINT, fill_opacity=0.30, stroke_color=MINT, stroke_width=3.2).move_to(rc)
        c_title = Text("C: x₁²+x₂² ≤ 1 (LỒI ✓)", font=SANS, font_size=14, color=MINT).move_to(rc + UP * 1.55)

        self.play(FadeIn(b_outer), FadeIn(b_hole), FadeIn(b_title), FadeIn(c_disk), FadeIn(c_title), run_time=2.2)

        # Counterexample segment on B: x=(1,0) to y=(-1,0), midpoint (0,0) inside hole!
        bx1 = lc + np.array([0.78, 0.0, 0.0])
        bx2 = lc + np.array([-0.78, 0.0, 0.0])
        b_seg = Line(bx2, bx1, color=GOLD, stroke_width=4.0)
        bd1 = Dot(bx1, radius=0.08, color=WHITE)
        bd2 = Dot(bx2, radius=0.08, color=WHITE)
        b_mid = Dot(lc, radius=0.10, color=CORAL)
        b_mid_ring = Circle(radius=0.18, color=CORAL, stroke_width=2.8).move_to(lc)
        b_note = Text("(0,0) ∉ C!", font=SANS, font_size=18, color=CORAL).move_to(lc + DOWN * 1.52)

        # Valid segment on C + unique optimum at (0,0)
        cx1 = rc + np.array([0.62, 0.45, 0.0])
        cx2 = rc + np.array([-0.55, -0.50, 0.0])
        c_seg = Line(cx2, cx1, color=GOLD, stroke_width=4.0)
        cd1 = Dot(cx1, radius=0.08, color=WHITE)
        cd2 = Dot(cx2, radius=0.08, color=WHITE)
        c_opt = Dot(rc, radius=0.10, color=MINT)
        c_note = Text("x* = (0,0) duy nhất!", font=SANS, font_size=18, color=MINT).move_to(rc + DOWN * 1.52)

        self.play(FadeIn(bd1), FadeIn(bd2), Create(b_seg), run_time=3.0)
        self.play(FadeIn(b_mid), Create(b_mid_ring), FadeIn(b_note), run_time=2.0)
        self.wait(3.0)
        self.play(FadeIn(cd1), FadeIn(cd2), Create(c_seg), FadeIn(c_opt), FadeIn(c_note), run_time=3.5)

        # Top badge for Problem A (LP)
        a_badge = Text("A: min 2x₁−x₂, x₁+2x₂ ≤ 4  ⇒  LP ⊂ Lồi ✓", font=SANS, font_size=20, color=CYAN).move_to([0, 2.85, 0])
        self.play(FadeIn(a_badge), run_time=1.4)
        self.wait(30.5)

        self.play(FadeOut(Group(cap2, card2, b_outer, b_hole, b_title, c_disk, c_title, b_seg, bd1, bd2, b_mid, b_mid_ring, b_note, c_seg, cd1, cd2, c_opt, c_note, a_badge)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Convex Function & Epigraph f(x) = |x| (Quiz Q6, 7, 22)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Câu 6, 7 & 22 · f(x) = |x| có góc nhọn nhưng VẪN LỒI!", color=MINT, size=23, y=4.05)
        card3 = badge_box([
            ("Tính khả vi KHÔNG bắt buộc để hàm là hàm lồi!", GOLD, 22),
            ("• |θx + (1−θ)y| ≤ θ|x| + (1−θ)|y| luôn đúng (dây cung nằm trên).", CYAN, 20),
            ("• Biểu đồ trên epi(f) = {(x, t) : t ≥ |x|} là nón chữ V (tập lồi!).", MINT, 20),
            ("• Quy tắc vàng (Câu 7): f lồi  ⇔  epi(f) là tập lồi.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(x, t):
            sx = x * 0.92
            sy = -1.55 + t * 1.15
            return np.array([sx, sy, 0.0])

        ax3_x = Arrow(pt3(-2.6, 0), pt3(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax3_t = Arrow(pt3(0, -0.2), pt3(0, 3.6), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)

        epi_poly = Polygon(pt3(-2.4, 2.4), pt3(0, 0), pt3(2.4, 2.4), pt3(2.4, 3.4), pt3(-2.4, 3.4), fill_color=MINT, fill_opacity=0.20, stroke_width=0)
        abs_graph = VMobject(color=CYAN, stroke_width=4.6).set_points_as_corners([pt3(-2.4, 2.4), pt3(0, 0), pt3(2.4, 2.4)])
        epi_lbl = Text("epi(f) = {(x, t) : t ≥ |x|}\n(Tập lồi!)", font=SANS, font_size=19, color=MINT).move_to(pt3(0.0, 2.75))

        self.play(Create(ax3_x), Create(ax3_t), FadeIn(epi_poly), Create(abs_graph), FadeIn(epi_lbl), run_time=2.4)

        # Animate chord between x = -1.8 and y = 1.4 with moving theta in [0, 1]
        th_tr = ValueTracker(0.15)
        x_a, y_b = -1.8, 1.4

        def make_chord():
            th = th_tr.get_value()
            xm = th * x_a + (1.0 - th) * y_b
            f_xm = abs(xm)
            chord_y = th * abs(x_a) + (1.0 - th) * abs(y_b)
            g = VGroup()
            g.add(Line(pt3(x_a, abs(x_a)), pt3(y_b, abs(y_b)), color=GOLD, stroke_width=3.6))
            g.add(Dot(pt3(x_a, abs(x_a)), radius=0.08, color=WHITE))
            g.add(Dot(pt3(y_b, abs(y_b)), radius=0.08, color=WHITE))
            g.add(DashedLine(pt3(xm, f_xm), pt3(xm, chord_y), color=PINK, stroke_width=2.4))
            g.add(Dot(pt3(xm, f_xm), radius=0.09, color=CYAN))
            g.add(Dot(pt3(xm, chord_y), radius=0.09, color=GOLD))
            g.add(Text(f"|x_θ| = {f_xm:.2f} ≤ dây cung = {chord_y:.2f} ✓", font=SANS, font_size=20, color=GOLD).move_to([0, 2.95, 0]))
            return g

        ch_dyn = always_redraw(make_chord)
        self.add(ch_dyn)
        self.play(th_tr.animate.set_value(0.85), run_time=12.0, rate_func=smooth)
        self.wait(2.5)
        self.play(th_tr.animate.set_value(0.44), run_time=5.0, rate_func=smooth)
        self.wait(15.7)

        self.remove(ch_dyn)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_t, epi_poly, abs_graph, epi_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~36s): Quiz Calculations — Q24 & Q25 (min x^2+y^2 s.t. x+y=1)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Câu 24 & 25 · min x² + y²  với x + y = 1, x ≥ 0, y ≥ 0", color=GOLD, size=23, y=4.05)
        card4 = badge_box([
            ("Hai câu tính nhanh kinh điển cuối bộ trắc nghiệm:", GOLD, 22),
            ("• Câu 24: Miền khả thi là đoạn thẳng từ (0, 1) đến (1, 0).", CYAN, 21),
            ("• Câu 25: Vòng tròn x²+y² = r² nở dần chạm tiếp tuyến tại (0.5, 0.5)!", MINT, 20),
            ("• Câu 21: min x²+4x+3 ⇒ f'(x)=2x+4=0 ⇒ x* = −2, p* = −1!", PINK, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        def pt4(x, y):
            sx = -1.65 + x * 2.75
            sy = -1.45 + y * 2.75
            return np.array([sx, sy, 0.0])

        ax4_x = Arrow(pt4(-0.15, 0), pt4(1.45, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax4_y = Arrow(pt4(0, -0.15), pt4(0, 1.45), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        seg4 = Line(pt4(0, 1), pt4(1, 0), color=CYAN, stroke_width=5.5)
        l_01 = Text("(0, 1)", font=SANS, font_size=18, color=CYAN).next_to(pt4(0, 1), LEFT, buff=0.14)
        l_10 = Text("(1, 0)", font=SANS, font_size=18, color=CYAN).next_to(pt4(1, 0), DOWN, buff=0.14)

        self.play(Create(ax4_x), Create(ax4_y), Create(seg4), FadeIn(l_01), FadeIn(l_10), run_time=2.2)

        r4_tr = ValueTracker(0.15)

        def make_q25():
            rv = r4_tr.get_value()
            rad_sc = rv * 2.75
            hit = abs(rv - math.sqrt(0.5)) < 0.02
            col = MINT if hit else GOLD
            g = VGroup()
            g.add(Circle(radius=rad_sc, color=col, stroke_width=3.6).move_to(pt4(0, 0)))
            g.add(Text(f"x² + y² = r² = {rv**2:.2f}" + ("  ★ TIẾP XÚC TẠI (0.5, 0.5)!" if hit else ""), font=SANS, font_size=20, color=col).move_to([0, 2.95, 0]))
            return g

        q25_dyn = always_redraw(make_q25)
        self.add(q25_dyn)
        self.play(r4_tr.animate.set_value(math.sqrt(0.5)), run_time=10.0, rate_func=smooth)
        opt4 = Dot(pt4(0.5, 0.5), radius=0.11, color=MINT)
        opt4_l = Text("x* = (0.5, 0.5), p* = 0.5", font=SANS, font_size=19, color=MINT).next_to(opt4, UR, buff=0.15)
        self.play(FadeIn(opt4), FadeIn(opt4_l), run_time=1.2)
        self.wait(20.2)

        self.remove(q25_dyn)
        self.play(FadeOut(Group(cap4, card4, ax4_x, ax4_y, seg4, l_01, l_10, opt4, opt4_l)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bài 01-06 Trắc nghiệm Chương 01", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Ba chốt lồi: min lồi, gᵢ(x) ≤ 0 (gᵢ lồi), hⱼ(x) = 0 (affine).", CYAN, 21),
            ("2. Cẩn thận bẫy đảo dấu: x₁²+x₂² ≥ 1 KHÔNG lồi vì có lỗ rỗng ở (0,0).", CORAL, 20),
            ("3. f lồi ⇔ epi(f) lồi; hàm |x| không khả vi tại 0 nhưng vẫn lồi.", MINT, 21),
            ("4. Câu 21: min x²+4x+3 = −1; Câu 25: min x²+y² (x+y=1) = 0.5.", GOLD, 21),
            ("5. Hãy tự thử sức với đủ 25 câu trắc nghiệm ngay bên dưới!", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
