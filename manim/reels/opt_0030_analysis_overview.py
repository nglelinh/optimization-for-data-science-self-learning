"""Manim 3D-neon reel (>= 3 min): Real Analysis & Set Theory — Open/Closed, inf vs min, Weierstrass & Epigraph.
Lesson: 00-03 Real Analysis and Set Theory (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-03 Real Analysis & Set Theory ────────
SEQ_OPEN = [1.0 / (2 ** k) for k in range(8)]
assert all(0.0 < x <= 1.0 for x in SEQ_OPEN)
assert SEQ_OPEN[-1] < 0.01
INF_VAL = 0.0
MIN_CLOSED = 0.0
assert abs(INF_VAL - MIN_CLOSED) < 1e-12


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


class OptAnalysisOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=103)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Open Disk ||x|| < 1 vs Closed Compact Disk ||x|| ≤ 1
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · 00-03 GIẢI TÍCH THỰC & TẬP HỢP", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tập Hợp & Tôpô Thực", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Compact, inf vs min & Epigraph", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Điểm trong (lân cận ε nằm gọn) vs Điểm biên (chạm ngưỡng)", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Câu hỏi đầu tiên trước khi chạy bất kỳ thuật toán tối ưu nào:", GOLD, 22),
            ("• Tập mở {‖x‖₂ < 1}: mọi điểm đều có hình cầu ε nằm hẳn bên trong.", CYAN, 21),
            ("• Tập đóng {‖x‖₂ ≤ 1}: chứa trọn đường biên ⇒ đóng & bị chặn = Compact!", MINT, 21),
            ("• Định lý Weierstrass: f liên tục trên tập compact luôn đạt min!", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=1.8)

        c1 = np.array([0.0, 0.25, 0.0])
        R = 1.85
        disk_fill = Circle(radius=R, fill_color=CYAN, fill_opacity=0.16, stroke_width=0).move_to(c1)
        disk_solid = Circle(radius=R, color=MINT, stroke_width=4.0).move_to(c1)
        disk_dash = DashedVMobject(Circle(radius=R, color=CORAL, stroke_width=3.6).move_to(c1), num_dashes=36)
        self.play(FadeIn(disk_fill), Create(disk_solid), run_time=2.0)

        # Animate probe point moving from interior (0.4, 0.3) to boundary (R, 0)
        r_tr = ValueTracker(0.55)
        eps_tr = ValueTracker(0.55)

        def make_nbhd():
            rr = r_tr.get_value()
            ep = eps_tr.get_value()
            pos = c1 + np.array([rr, 0.0, 0.0])
            inside = (rr + ep) <= R + 1e-3
            on_bd = abs(rr - R) < 0.05
            col = MINT if inside else CORAL
            ball = Circle(radius=ep, color=col, fill_color=col, fill_opacity=0.22, stroke_width=2.8).move_to(pos)
            dot = Dot(pos, radius=0.10, color=WHITE)
            msg = "ĐIỂM BIÊN ‖x‖ = 1: mọi hình cầu ε đều cắt ra ngoài!" if on_bd else (
                f"ĐIỂM TRONG ‖x‖ = {rr/R:.2f} < 1: hình cầu ε nằm trọn trong D" if inside else f"Lân cận ε chạm ra ngoài (r = {rr/R:.2f})"
            )
            lbl = Text(msg, font=SANS, font_size=20, color=col).move_to([0, 3.00, 0])
            if lbl.width > 5.5:
                lbl.scale_to_fit_width(5.5)
            return VGroup(ball, dot, lbl)

        nbhd_dyn = always_redraw(make_nbhd)
        self.add(nbhd_dyn)
        self.wait(3.0)
        self.play(r_tr.animate.set_value(R), eps_tr.animate.set_value(0.45), run_time=9.0, rate_func=smooth)
        self.wait(4.0)
        self.play(eps_tr.animate.set_value(0.20), run_time=5.0, rate_func=smooth)
        self.play(eps_tr.animate.set_value(0.55), run_time=4.0, rate_func=smooth)
        # Flash dashed open boundary vs closed boundary
        self.play(Transform(disk_solid, disk_dash), run_time=2.5)
        self.wait(4.5)

        self.remove(nbhd_dyn)
        self.play(FadeOut(Group(cap1, card1, disk_fill, disk_solid)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~46s): Worked Example — inf vs min on (0, 1] vs [0, 1]
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Bài toán mẫu: min f(x) = x trên (0, 1] vs [0, 1]", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Một dấu ngoặc tròn ( hay vuông [ quyết định sự tồn tại nghiệm!", GOLD, 22),
            ("• Bài toán A trên (0, 1]: dãy x_k = 1/2^k → 0, nhưng 0 ∉ (0, 1]!", CORAL, 21),
            ("• Kết quả A: inf f = 0, nhưng KHÔNG TỒN TẠI min trên (0, 1].", PINK, 21),
            ("• Bài toán B trên [0, 1] (compact): đạt min f = 0 tại x* = 0 ✓", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x, y):
            return np.array([-2.0 + x * 4.0, -1.65 + y * 3.45, 0.0])

        ax2_h = Line(pt2(-0.1, 0), pt2(1.15, 0), color=WHITE, stroke_opacity=0.28, stroke_width=1.8)
        ax2_v = Line(pt2(0, -0.1), pt2(0, 1.15), color=WHITE, stroke_opacity=0.28, stroke_width=1.8)
        lbl0 = Text("0", font=SANS, font_size=18, color=WHITE).next_to(pt2(0, 0), DOWN + LEFT, buff=0.08)
        lbl1 = Text("1", font=SANS, font_size=18, color=WHITE).next_to(pt2(1, 0), DOWN, buff=0.10)
        line_fx = Line(pt2(0.0, 0.0), pt2(1.0, 1.0), color=CYAN, stroke_width=4.0)
        fx_lbl = Text("f(x) = x", font=SANS, font_size=21, color=CYAN).next_to(pt2(0.72, 0.72), UP + LEFT, buff=0.14)

        # Open interval (0, 1]
        hollow0 = Circle(radius=0.12, color=CORAL, fill_color="#071f24", fill_opacity=1.0, stroke_width=3.5).move_to(pt2(0.0, 0.0))
        solid1 = Dot(pt2(1.0, 1.0), radius=0.11, color=CYAN)
        self.play(Create(ax2_h), Create(ax2_v), FadeIn(lbl0), FadeIn(lbl1), Create(line_fx), FadeIn(fx_lbl), FadeIn(hollow0), FadeIn(solid1), run_time=2.4)

        k_tr = ValueTracker(0.0)  # x = 2^(-k)

        def make_inf_chase():
            kv = k_tr.get_value()
            xv = 2.0 ** (-kv)
            p = pt2(xv, xv)
            dot = Dot(p, radius=0.11, color=GOLD)
            vline = DashedLine(pt2(xv, 0), p, color=GOLD, stroke_width=2.0, stroke_opacity=0.6)
            st = Text(f"Trên (0, 1]: x = {xv:.4f} > 0  ·  chưa bao giờ chạm 0!", font=SANS, font_size=20, color=CORAL).move_to([0, 3.00, 0])
            if st.width > 5.5:
                st.scale_to_fit_width(5.5)
            return VGroup(vline, dot, st)

        chase_dyn = always_redraw(make_inf_chase)
        self.add(chase_dyn)
        self.play(k_tr.animate.set_value(7.0), run_time=15.0, rate_func=smooth)
        self.wait(5.0)

        # Now close the interval -> [0, 1] compact!
        self.remove(chase_dyn)
        solid0 = Dot(pt2(0.0, 0.0), radius=0.13, color=MINT)
        ring0 = Circle(radius=0.25, color=MINT, stroke_width=3.5).move_to(pt2(0.0, 0.0))
        st_closed = Text("Đóng lại thành [0, 1] (Compact): min f(x) = 0 tại x* = 0 ✓", font=SANS, font_size=20, color=MINT).move_to([0, 3.00, 0])
        if st_closed.width > 5.5:
            st_closed.scale_to_fit_width(5.5)
        self.play(Transform(hollow0, solid0), Create(ring0), FadeIn(st_closed), run_time=2.5)
        self.wait(17.5)

        self.play(FadeOut(Group(cap2, card2, ax2_h, ax2_v, lbl0, lbl1, line_fx, fx_lbl, hollow0, solid1, ring0, st_closed)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Feasible Set Intersection & Slater Interior Condition
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Miền khả thi = Giao tập ràng buộc & Điều kiện Slater", color=MINT, size=23, y=4.05)
        card3 = badge_box([
            ("Miền khả thi D = {x : g₁(x) ≤ 0} ∩ {x : g₂(x) ≤ 0}:", GOLD, 22),
            ("• Dùng bất đẳng thức lỏng g_i(x) ≤ 0 để D luôn là TẬP ĐÓNG.", CYAN, 21),
            ("• Điểm Slater x̃ nằm hẳn trong phần trong: g_i(x̃) < 0 ∀i.", MINT, 21),
            ("• Điều kiện Slater giúp KKT trở thành điều kiện cần (Chương 12).", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        sep_tr = ValueTracker(1.55)
        c3 = np.array([0.0, 0.25, 0.0])

        def make_venn():
            dx = sep_tr.get_value()
            c_left = c3 + LEFT * dx
            c_right = c3 + RIGHT * dx
            r_v = 1.55
            s1 = Circle(radius=r_v, color=CYAN, fill_color=CYAN, fill_opacity=0.16, stroke_width=3.2).move_to(c_left)
            s2 = Circle(radius=r_v, color=PINK, fill_color=PINK, fill_opacity=0.16, stroke_width=3.2).move_to(c_right)
            l1 = Text("g₁(x) ≤ 0", font=SANS, font_size=19, color=CYAN).move_to(c_left + UP * 1.85)
            l2 = Text("g₂(x) ≤ 0", font=SANS, font_size=19, color=PINK).move_to(c_right + UP * 1.85)
            g = VGroup(s1, s2, l1, l2)
            if dx < 1.35:
                slater_dot = Dot(c3, radius=0.11, color=MINT)
                slater_ring = Circle(radius=min(0.45, r_v - dx - 0.1), color=MINT, stroke_width=2.6).move_to(c3)
                slater_lbl = Text("Điểm Slater x̃ (g_i < 0)", font=SANS, font_size=19, color=MINT).next_to(slater_ring, DOWN, buff=0.14)
                st = Text("Giao khác rỗng có điểm trong ⇒ Thỏa điều kiện Slater ✓", font=SANS, font_size=20, color=MINT).move_to([0, 3.00, 0])
                g.add(slater_ring, slater_dot, slater_lbl, st)
            else:
                st = Text("Đang giao hai tập ràng buộc g₁ ≤ 0 và g₂ ≤ 0...", font=SANS, font_size=20, color=GOLD).move_to([0, 3.00, 0])
                g.add(st)
            return g

        venn_dyn = always_redraw(make_venn)
        self.add(venn_dyn)
        self.wait(3.0)
        self.play(sep_tr.animate.set_value(0.75), run_time=10.0, rate_func=smooth)
        self.wait(9.0)
        self.play(sep_tr.animate.set_value(1.50), run_time=6.0, rate_func=smooth)
        self.play(sep_tr.animate.set_value(0.65), run_time=6.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(venn_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~39s): Epigraph epi(f) = {(x, t) : f(x) ≤ t} & LSC
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Biểu đồ trên epi(f) & Nửa liên tục dưới (LSC)", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Biểu đồ trên (Epigraph) là cây cầu giữa hàm số và tập hợp:", GOLD, 22),
            ("• epi(f) = {(x, t) : f(x) ≤ t} — toàn bộ vùng NẰM TRÊN đồ thị.", CYAN, 21),
            ("• f nửa liên tục dưới (LSC) ⇔ epi(f) là một TẬP ĐÓNG.", MINT, 21),
            ("• f lồi ⇔ epi(f) là một TẬP LỒI (nền tảng trực tiếp Chương 02–03).", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        def pt4(x, y):
            return np.array([x * 0.92, -1.75 + y * 0.95, 0.0])

        ax4_h = Line(pt4(-2.5, 0), pt4(2.5, 0), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ax4_v = Line(pt4(0, -0.2), pt4(0, 4.4), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        xs4 = np.linspace(-2.1, 2.1, 80)
        ys4 = 0.55 * xs4 ** 2 + 0.5
        curve4 = VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly([pt4(x, y) for x, y in zip(xs4, ys4)])
        self.play(Create(ax4_h), Create(ax4_v), Create(curve4), run_time=2.0)

        epi_tr = ValueTracker(0.0)

        def make_epi():
            frac = epi_tr.get_value()
            g = VGroup()
            if frac > 0.02:
                top_y = 4.2
                # Build shaded polygon between curve and top_y
                poly_pts = [pt4(x, y) for x, y in zip(xs4, ys4)] + [pt4(2.1, top_y), pt4(-2.1, top_y)]
                poly = Polygon(*poly_pts, fill_color=LAVENDER, fill_opacity=0.24 * frac, stroke_width=0)
                g.add(poly)
                if frac > 0.5:
                    g.add(Text("epi(f) = {(x, t) : t ≥ f(x)}", font=SANS, font_size=21, color=LAVENDER).move_to(pt4(0.0, 3.15)))
            # Test point (x_t, t_t) rising from below curve into epigraph
            xt = 0.95
            yt = 0.2 + frac * 2.8
            in_epi = yt >= (0.55 * xt ** 2 + 0.5)
            col_p = MINT if in_epi else CORAL
            p_dot = Dot(pt4(xt, yt), radius=0.12, color=col_p)
            st_txt = f"(x, t) ∈ epi(f)  [t = {yt:.2f} ≥ f(x)] ✓" if in_epi else f"(x, t) ∉ epi(f)  [t = {yt:.2f} < f(x)]"
            st = Text(st_txt, font=SANS, font_size=20, color=col_p).move_to([0, 3.00, 0])
            g.add(p_dot, st)
            return g

        epi_dyn = always_redraw(make_epi)
        self.add(epi_dyn)
        self.play(epi_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(7.0)
        self.play(epi_tr.animate.set_value(0.15), run_time=6.5, rate_func=smooth)
        self.play(epi_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(epi_dyn)
        self.play(FadeOut(Group(cap4, card4, ax4_h, ax4_v, curve4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 00-03 Giải tích thực & Tập hợp", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Compact (ℝⁿ) ⇔ đóng & bị chặn (Heine–Borel) ⇒ luôn đạt min.", CYAN, 22),
            ("2. Trên miền mở (0, 1], inf = 0 nhưng không tồn tại min.", GOLD, 22),
            ("3. Luôn dùng ràng buộc lỏng g_i(x) ≤ 0 để giữ miền khả thi đóng.", MINT, 22),
            ("4. epi(f) đóng ⇔ f nửa liên tục dưới; epi(f) lồi ⇔ f là hàm lồi.", PINK, 21),
            ("• Bài học 00-03 Giải tích thực · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
