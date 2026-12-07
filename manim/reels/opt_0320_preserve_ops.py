"""Manim 3D-neon reel (>= 3 min): Operations Preserving Convexity & 3-Branch Pointwise Max.
Lesson: 03-02 Operations That Preserve Convexity (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-02 ───────────────────────────────────
def f_max3(x):
    return max(2.0 * x - 1.0, x * x - 2.0 * x + 2.0, math.exp(-x))

assert abs(f_max3(0.0) - 2.0) < 1e-9
assert abs(f_max3(1.0) - 1.0) < 1e-9
assert abs(f_max3(2.0) - 3.0) < 1e-9
assert f_max3(1.0) <= 0.5 * (f_max3(0.0) + f_max3(2.0))  # 1.0 <= 2.5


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


class OptPreserveConvexFuncs(Scene):
    def construct(self):
        stars = make_starfield(90, seed=320)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-02 PHÉP TOÁN BẢO TOÀN TÍNH LỒI", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Lồi Kỷ Luật (DCP)", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tổng Dương · Max · Hợp Thành · Phối Cảnh", size=33, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Nonnegative Weighted Sum & Affine Precomposition
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Quy tắc 1 · Tổng trọng số không âm  w₁f₁(x) + w₂f₂(x)", color=CYAN, size=23, y=4.08)
        card1 = badge_box([
            ("Tổng trọng số dương & Hợp thành Affine:", GOLD, 22),
            ("• f₁ = x² và f₂ = e⁻ˣ đều lồi ⇒ w₁f₁ + w₂f₂ luôn lồi với w₁, w₂ ≥ 0.", CYAN, 20),
            ("• Hợp thành affine g(x) = f(Ax + b) kéo giãn, tịnh tiến vẫn lồi!", MINT, 20),
            ("• Nhờ đó CVX/CVXPY kiểm tra tính lồi tức thì không cần Hessian!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([x * 1.15, -1.70 + y * 0.72, 0.0])

        ax1_x = Arrow(pt1(-2.2, 0), pt1(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -0.3), pt1(0, 6.0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs1 = np.linspace(-1.7, 1.9, 100)
        f1_c = VMobject(color=SKY, stroke_width=2.4, stroke_opacity=0.55).set_points_smoothly([pt1(x, x * x) for x in xs1])
        f2_c = VMobject(color=PINK, stroke_width=2.4, stroke_opacity=0.55).set_points_smoothly([pt1(x, math.exp(-x)) for x in xs1])
        base1 = VGroup(ax1_x, ax1_y, f1_c, f2_c)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        w_tr = ValueTracker(0.0)

        def make_wsum():
            u = w_tr.get_value()
            w1 = 0.3 + 0.9 * (0.5 + 0.5 * math.sin(u))
            w2 = 0.3 + 0.9 * (0.5 + 0.5 * math.cos(u * 0.8))
            pts = [pt1(x, min(5.8, w1 * x * x + w2 * math.exp(-x))) for x in xs1]
            crv = VMobject(color=MINT, stroke_width=4.8).set_points_smoothly(pts)
            glw = VMobject(color=MINT, stroke_width=11.0, stroke_opacity=0.16).set_points_smoothly(pts)
            read = Text(f"w₁={w1:.2f} ≥ 0,  w₂={w2:.2f} ≥ 0   ⇒   w₁x² + w₂e⁻ˣ luôn lồi ✓", font=SANS, font_size=19, color=MINT).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(glw, crv, read)

        ws_obj = always_redraw(make_wsum)
        self.add(ws_obj)
        self.play(w_tr.animate.set_value(4.5 * math.pi), run_time=35.0, rate_func=linear)
        self.wait(3.5)
        self.remove(ws_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~48s): Worked Example — 3-Branch Pointwise Max Envelope
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Ví dụ bài học · Cực đại 3 nhánh max(2x−1, x²−2x+2, e⁻ˣ)", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Hàm không trơn (có góc nhọn) nhưng vẫn lồi tuyệt đối:", GOLD, 22),
            ("• x=0: f(0) = max(−1, 2, 1) = 2  (nhánh 2 thắng).", CYAN, 20),
            ("• x=1: f(1) = max(1, 1, 0.37) = 1  (góc nhọn = đáy toàn cục!).", MINT, 20),
            ("• x=2: f(2) = max(3, 2, 0.14) = 3  ·  Jensen: 1 ≤ (2+3)/2 = 2.5 ✓", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt2(x, y):
            return np.array([-0.75 + x * 1.35, -1.65 + y * 0.85, 0.0])

        ax2_x = Arrow(pt2(-1.4, 0), pt2(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -0.5), pt2(0, 5.2), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs2 = np.linspace(-1.2, 2.45, 160)
        b1 = VMobject(color=CORAL, stroke_width=2.6, stroke_opacity=0.55).set_points_smoothly([pt2(x, max(-0.8, 2 * x - 1)) for x in xs2])
        b2 = VMobject(color=CYAN, stroke_width=2.6, stroke_opacity=0.55).set_points_smoothly([pt2(x, min(5.1, x * x - 2 * x + 2)) for x in xs2])
        b3 = VMobject(color=LAVENDER, stroke_width=2.6, stroke_opacity=0.55).set_points_smoothly([pt2(x, min(5.1, math.exp(-x))) for x in xs2])
        env_pts = [pt2(x, min(5.1, f_max3(x))) for x in xs2]
        env_c = VMobject(color=GOLD, stroke_width=5.0).set_points_smoothly(env_pts)
        chord_j = DashedLine(pt2(0, 2), pt2(2, 3), color=PINK, stroke_width=3.2)
        base2 = VGroup(ax2_x, ax2_y, b1, b2, b3, env_c, chord_j)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base2), run_time=1.8)

        x2_tr = ValueTracker(-1.0)

        def make_max_scan():
            x = x2_tr.get_value()
            v1 = 2.0 * x - 1.0
            v2 = x * x - 2.0 * x + 2.0
            v3 = math.exp(-x)
            fm = max(v1, v2, v3)
            winner = "2x−1" if fm == v1 else ("x²−2x+2" if fm == v2 else "e⁻ˣ")
            pf = pt2(x, min(5.1, fm))
            beam = DashedLine(pt2(x, 0), pf, color=GOLD, stroke_width=2.5, stroke_opacity=0.6)
            dot = Dot(pf, radius=0.11, color=GOLD)
            ring = Circle(radius=0.22, color=MINT if abs(x - 1.0) < 0.08 else GOLD, stroke_width=2.8).move_to(pf)
            read = Text(
                f"x={x:+.2f}  ·  f(x)={fm:.2f}  [nhánh thắng: {winner}]",
                font=SANS, font_size=19, color=MINT if abs(x - 1.0) < 0.08 else GOLD,
            ).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(beam, dot, ring, read)

        scan_obj = always_redraw(make_max_scan)
        self.add(scan_obj)
        self.play(x2_tr.animate.set_value(0.0), run_time=6.5, rate_func=smooth)
        l0 = Text("f(0)=2", font=SANS, font_size=17, color=CYAN).next_to(pt2(0, 2), UP + LEFT, buff=0.10)
        self.play(FadeIn(l0), run_time=0.7)
        self.play(x2_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        l1 = Text("đáy f(1)=1 ✓", font=SANS, font_size=18, color=MINT).next_to(pt2(1, 1), DOWN, buff=0.16)
        self.play(FadeIn(l1), run_time=0.8)
        self.wait(4.5)
        self.play(x2_tr.animate.set_value(2.0), run_time=8.5, rate_func=smooth)
        l2 = Text("f(2)=3", font=SANS, font_size=17, color=CORAL).next_to(pt2(2, 3), LEFT, buff=0.14)
        self.play(FadeIn(l2), run_time=0.7)
        self.wait(4.0)
        self.play(x2_tr.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(scan_obj)
        self.play(FadeOut(Group(cap2, card2, base2, l0, l1, l2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~36s): Scalar Composition h(g(x)) = exp((x-0.5)^2)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Quy tắc 3 · Hợp thành h(g(x)) với h lồi, không giảm & g lồi", color=LAVENDER, size=21, y=4.08)
        card3 = badge_box([
            ("Quy tắc Hợp thành Vô hướng h(g(x)):", GOLD, 22),
            ("• g lồi + h lồi & không giảm  ⇒  h(g(x)) LỒI (vd: eᵍ⁽ˣ⁾).", MINT, 20),
            ("• g lõm + h lồi & không tăng  ⇒  h(g(x)) LỒI (vd: 1/g(x), g > 0).", CYAN, 20),
            ("• Dưới đây: g(x) = 0.6(x−0.3)² lồi → h(g) = eᵍ⁽ˣ⁾ vẫn lồi chặt!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        def pt3(x, y):
            return np.array([x * 1.15, -1.75 + y * 0.72, 0.0])

        xs3 = np.linspace(-1.7, 2.0, 120)
        g_crv = VMobject(color=CYAN, stroke_width=3.2, stroke_opacity=0.7).set_points_smoothly([pt3(x, 0.6 * (x - 0.3) ** 2) for x in xs3])
        hg_crv = VMobject(color=LAVENDER, stroke_width=4.8).set_points_smoothly([pt3(x, min(5.8, math.exp(0.6 * (x - 0.3) ** 2))) for x in xs3])
        lg_c = Text("g(x)", font=SANS, font_size=18, color=CYAN).move_to(pt3(1.65, 0.8))
        lhg_c = Text("exp(g(x))", font=SANS, font_size=18, color=LAVENDER).move_to(pt3(1.25, 4.3))
        base3 = VGroup(g_crv, hg_crv, lg_c, lhg_c)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base3), run_time=1.5)

        x3_tr = ValueTracker(-1.4)

        def make_comp_probe():
            x = x3_tr.get_value()
            gv = 0.6 * (x - 0.3) ** 2
            hv = math.exp(gv)
            pg = pt3(x, gv)
            ph = pt3(x, min(5.8, hv))
            arr = Arrow(pg, ph, buff=0.06, color=GOLD, stroke_width=3.2)
            dg = Dot(pg, radius=0.085, color=CYAN)
            dh = Dot(ph, radius=0.095, color=LAVENDER)
            read = Text(f"x={x:+.2f}  →  g(x)={gv:.2f}  →  eᵍ⁽ˣ⁾={hv:.2f} (lồi ✓)", font=SANS, font_size=19, color=LAVENDER).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(arr, dg, dh, read)

        comp_obj = always_redraw(make_comp_probe)
        self.add(comp_obj)
        self.play(x3_tr.animate.set_value(1.8), run_time=15.0, rate_func=smooth)
        self.play(x3_tr.animate.set_value(-1.4), run_time=14.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(comp_obj)
        self.play(FadeOut(Group(cap3, card3, base3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Perspective Function g(x, t) = t f(x/t) = x^2 / t
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Quy tắc 4 · Hàm phối cảnh g(x, t) = t · f(x/t) = x²/t (t > 0)", color=MINT, size=21, y=4.08)
        card4 = badge_box([
            ("Hàm Phối cảnh (Perspective) bảo toàn tính lồi:", GOLD, 22),
            ("• Từ f(x) = x² lồi ⇒ g(x, t) = t(x/t)² = x²/t lồi đồng thời theo (x, t)!", MINT, 20),
            ("• Từ f(x) = −log x lồi ⇒ Entropy tương đối t log(t/x) cũng lồi!", CYAN, 20),
            ("• Khi t tăng, parabol x²/t mở rộng đều nhưng luôn giữ bề lõm lên.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        t_pers = ValueTracker(0.45)
        xs4 = np.linspace(-2.1, 2.1, 120)

        def make_persp():
            t = t_pers.get_value()
            pts = [pt3(x, min(5.6, (x * x) / t)) for x in xs4]
            crv = VMobject(color=MINT, stroke_width=4.8).set_points_smoothly(pts)
            glw = VMobject(color=MINT, stroke_width=11.0, stroke_opacity=0.16).set_points_smoothly(pts)
            read = Text(f"t = {t:.2f} > 0   ·   g(x, t) = x² / {t:.2f}   [lồi trên ℝ × ℝ₊₊ ✓]", font=SANS, font_size=19, color=MINT).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(glw, crv, read)

        pers_obj = always_redraw(make_persp)
        self.add(pers_obj)
        self.play(t_pers.animate.set_value(2.6), run_time=14.0, rate_func=smooth)
        self.play(t_pers.animate.set_value(0.5), run_time=13.5, rate_func=smooth)
        self.wait(3.5)

        self.remove(pers_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 4 Quy tắc Vàng Bảo Toàn Tính Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Tổng dương & Affine:  Σ wᵢ fᵢ (wᵢ ≥ 0)  và  f(Ax + b).", CYAN, 21),
            ("• Cực đại từng điểm:    sup_α f_α(x) luôn lồi (giao các epigraph).", GOLD, 21),
            ("• Hợp thành h(g(x)):    h lồi không giảm + g lồi (hoặc ngược lại).", LAVENDER, 21),
            ("• Phối cảnh & Inf:      t·f(x/t) (t > 0) và inf_{y∈C} f(x, y).", MINT, 21),
            ("• Bài học 03-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
