"""Manim 3D-neon reel (>= 3 min): Lesson 06-03-02 — Convergence Analysis & Proof (O(1/k)).
Lesson: 06-03-02 (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03-02 ────────────────────────────────
# f(x) = 0.5*x^2 (L = 1, x* = 0, f* = 0), t = 0.5 <= 1/L, x^(0) = 2
xs = [2.0, 1.0, 0.5, 0.25]
fs = [0.5 * x * x for x in xs]
ds = [x * x for x in xs]
assert fs == [2.0, 0.5, 0.125, 0.03125]
assert ds == [4.0, 1.0, 0.25, 0.0625]
# Link 2 at i=0->1: f(x1) - f* = 0.5 <= (1/(2*0.5))*(4 - 1) = 3.0
assert fs[1] <= (ds[0] - ds[1])
# Link 3 telescoping at k=3: sum = 0.65625 <= 3.9375 <= 4.0; bound = 4/(2*0.5*3) = 1.3333
assert abs(sum(fs[1:]) - 0.65625) < 1e-12
assert abs((ds[0] - ds[3]) - 3.9375) < 1e-12
assert abs(4.0 / (2.0 * 0.5 * 3.0) - 4.0 / 3.0) < 1e-12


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


def fit_readout(txt, color, y=-2.22, max_w=5.35, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptConvProof(Scene):
    def construct(self):
        stars = make_starfield(90, seed=632)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-03-02 · CHỨNG MINH HỘI TỤ O(1/k)", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bí Mật Hàm Thế Năng Lyapunov", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Ba mắt xích chứng minh tốc độ O(1/k)", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt1(x, val):
            return np.array([-1.85 + x * 1.65, -1.35 + val * 1.55, 0.0])

        ax_x = Arrow(pt1(-0.3, 0), pt1(2.4, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -0.2), pt1(0, 2.3), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx = Text("x", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        lf = Text("f(x)=½x²", font=SANS, font_size=17, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)
        xs_c = np.linspace(-0.2, 2.2, 45)
        f_pts = [pt1(x, 0.5 * x * x) for x in xs_c]
        f_curve = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(f_pts)
        base_1d = VGroup(ax_x, ax_y, lx, lf, f_curve)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Mắt xích 1 — Quỹ đạo f(x)=½x² & Bổ đề giảm
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Mắt xích 1 · Bổ đề Giảm: f(x⁺) ≤ f(x) − (t/2)‖∇f(x)‖²", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Kiểm chứng trên f(x) = ½x² (L = 1, t = 0.5, x⁽⁰⁾ = 2):", GOLD, 20),
            ("• x⁽⁰⁾ = 2.00  ⇒  f = 2.000,   ‖x⁽⁰⁾ − x*‖² = 4.000.", WHITE, 20),
            ("• x⁽¹⁾ = 1.00  ⇒  f = 0.500,   ‖x⁽¹⁾ − x*‖² = 1.000.", CYAN, 20),
            ("• x⁽²⁾ = 0.50  ⇒  f = 0.125;   x⁽³⁾ = 0.25 ⇒ f = 0.03125.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_1d), FadeIn(card1), run_time=2.2,
        )

        x_tr = ValueTracker(2.0)

        def make_desc_1d():
            xv = x_tr.get_value()
            fv = 0.5 * xv * xv
            p = pt1(xv, fv)
            dp = Dot(p, radius=0.105, color=GOLD)
            drop = DashedLine(p, pt1(xv, 0), color=GOLD, stroke_width=2.0)
            read = fit_readout(f"x = {xv:.2f}  ·  f(x) = {fv:.4f}  ·  ‖x − x*‖² = {xv*xv:.4f}", GOLD)
            return VGroup(drop, dp, read)

        d1d_obj = always_redraw(make_desc_1d)
        self.add(d1d_obj)
        for target, rt in [(1.0, 8.0), (0.5, 7.0), (0.25, 7.0), (2.0, 6.0), (0.25, 8.0)]:
            self.play(x_tr.animate.set_value(target), run_time=rt, rate_func=smooth)
            self.wait(0.6)
        self.remove(d1d_obj)
        self.play(FadeOut(Group(cap1, card1, base_1d)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Mắt xích 2 — Hàm thế năng Lyapunov (đổi khoảng cách lấy giảm f)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Mắt xích 2 · Đổi ‖x⁽ⁱ⁾−x*‖² − ‖x⁽ⁱ⁺¹⁾−x*‖² lấy giảm sai số f", color=MINT, size=21, y=4.08)
        card2 = badge_box([
            ("Hoàn thành bình phương từ cận dưới lồi + Bổ đề giảm:", GOLD, 20),
            ("• f(x⁺) − f* ≤ (1/2t)(‖x − x*‖² − ‖x⁺ − x*‖²).", CYAN, 20),
            ("• Tại bước i=0→1:  0.500 ≤ (1/1.0)(4.000 − 1.000) = 3.000 ✓.", MINT, 20),
            ("• Thế năng khoảng cách giảm đều qua từng bước về 0!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Continuous Lyapunov bar comparison: potential drop vs function error
        step_tr = ValueTracker(0.0)

        def make_lyap_bars():
            sv = step_tr.get_value()
            # Interpolate x = 2 * 0.5^sv, x_next = x * 0.5
            x_cur = 2.0 * (0.5 ** sv)
            x_nxt = 0.5 * x_cur
            f_nxt = 0.5 * x_nxt * x_nxt
            pot_drop = x_cur * x_cur - x_nxt * x_nxt
            h_f = min(3.8, f_nxt * 0.90)
            h_p = min(3.8, pot_drop * 0.90)
            bf = Rectangle(width=1.4, height=max(0.08, h_f), fill_color=CYAN, fill_opacity=0.85, stroke_color=CYAN, stroke_width=2.4)
            bf.move_to([-1.25, -1.55 + max(0.08, h_f) / 2.0, 0])
            bp = Rectangle(width=1.4, height=max(0.08, h_p), fill_color=GOLD, fill_opacity=0.85, stroke_color=GOLD, stroke_width=2.4)
            bp.move_to([1.25, -1.55 + max(0.08, h_p) / 2.0, 0])
            lf1 = Text(f"f(x⁺)−f*\n{f_nxt:.3f}", font=SANS, font_size=18, color=CYAN).next_to(bf, UP, buff=0.10)
            lp1 = Text(f"Δ‖x−x*‖²\n{pot_drop:.3f}", font=SANS, font_size=18, color=GOLD).next_to(bp, UP, buff=0.10)
            read = fit_readout(f"Bước i={sv:.1f}  ·  {f_nxt:.3f} ≤ {pot_drop:.3f}  [BĐT ĐÚNG ✓]", MINT)
            return VGroup(bf, bp, lf1, lp1, read)

        ly_obj = always_redraw(make_lyap_bars)
        self.add(ly_obj)
        self.play(step_tr.animate.set_value(2.5), run_time=16.0, rate_func=smooth)
        self.wait(4.0)
        self.play(step_tr.animate.set_value(0.0), run_time=10.0, rate_func=smooth)
        self.play(step_tr.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        self.remove(ly_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Mắt xích 3 — Tổng lồng nhau (Telescoping Sum) & O(1/k)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Mắt xích 3 · Tổng lồng nhau tự triệt tiêu → Cận O(1/k)", color=GOLD, size=21, y=4.08)
        card3 = badge_box([
            ("Cộng dồn i = 0..k−1 (k = 3), các số hạng giữa triệt tiêu sạch:", GOLD, 19),
            ("• Tổng sai số: 0.5 + 0.125 + 0.03125 = 0.65625.", CYAN, 20),
            ("• Tổng lồng nhau: (‖x⁽⁰⁾‖² − ‖x⁽³⁾‖²)/(2t) = 3.9375 ≤ 4.0.", MINT, 20),
            ("• Chia cho k = 3:  f(x⁽³⁾) = 0.03125 ≤ 4/(2·0.5·3) = 1.3333 ✓.", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Animate telescoping budget bar (height 4.0) vs stacked error blocks
        k_prog = ValueTracker(0.0)

        def make_tele():
            pr = k_prog.get_value()
            # Budget box height = 3.8 represents 4.0
            budget = Rectangle(width=2.4, height=3.8, color=GOLD, stroke_width=2.8, fill_color=GOLD, fill_opacity=0.10).move_to([0, 0.35, 0])
            # Stacked errors: 0.5, 0.125, 0.03125 scaled by 3.8/4.0 = 0.95
            tot = 0.5 * min(1.0, pr * 3.0) + 0.125 * max(0.0, min(1.0, pr * 3.0 - 1.0)) + 0.03125 * max(0.0, min(1.0, pr * 3.0 - 2.0))
            h_tot = max(0.08, tot * 0.95)
            filled = Rectangle(width=2.3, height=h_tot, color=CYAN, fill_color=CYAN, fill_opacity=0.80, stroke_width=0)
            filled.move_to([0, 0.35 - 1.9 + h_tot / 2.0, 0])
            b_lbl = Text("Ngân sách telescoping: ‖x⁽⁰⁾−x*‖²/(2t) = 4.0", font=SANS, font_size=16, color=GOLD).next_to(budget, UP, buff=0.12)
            read = fit_readout(f"Tổng Σ(f−f*) = {tot:.5f}  ≤  3.9375  ≤  4.000", CYAN)
            return VGroup(budget, filled, b_lbl, read)

        tl_obj = always_redraw(make_tele)
        self.add(tl_obj)
        self.play(k_prog.animate.set_value(1.0), run_time=16.0, rate_func=smooth)
        self.wait(4.5)
        self.play(k_prog.animate.set_value(0.35), run_time=8.5, rate_func=smooth)
        self.play(k_prog.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        self.remove(tl_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~35s): 3D Neon — Vòng tròn thế năng co lại về đích
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Vòng tròn thế năng Lyapunov co dần về x*", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Ý nghĩa của định lý hội tụ 06-03-02:", GOLD, 21),
            ("• Chỉ cần f lồi & L-trơn, bước cố định t ≤ 1/L luôn giảm f đều.", CYAN, 20),
            ("• Tốc độ O(1/k) là cận trường hợp xấu nhất (cần O(1/ε) bước).", MINT, 20),
            ("• Nếu có thêm lồi mạnh, tốc độ tăng vọt lên O(cᵏ) (bài 06-03-04).", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        ly_rings = [
            np.column_stack([r * np.cos(th_c), r * np.sin(th_c), np.full_like(th_c, 0.42 * r * r - 1.0)])
            for r in (2.0, 1.0, 0.5, 0.25)
        ]

        def make_3d_lyap():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(ly_rings, (LAVENDER, CYAN, TEAL, MINT)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.90, 0.35 + p[1] * 0.90, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.85).set_points_smoothly(pts2))
            c0 = np.array([0.0, 0.0, -1.0]) @ R.T
            g.add(Dot([c0[0] * 0.90, 0.35 + c0[1] * 0.90, 0.0], radius=0.10, color=GOLD))
            return g

        l3d = always_redraw(make_3d_lyap)
        self.add(l3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(2.6)
        self.remove(l3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Định lý Hội tụ O(1/k) · Bài học 06-03-02", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Định lý (t ≤ 1/L):  f(x⁽ᵏ⁾) − f* ≤ ‖x⁽⁰⁾ − x*‖₂² / (2tk).", GOLD, 20),
            ("• Mắt xích 1: Bổ đề Giảm f(x⁺) ≤ f(x) − (t/2)‖∇f(x)‖².", CYAN, 19),
            ("• Mắt xích 2: Thế năng f(x⁺) − f* ≤ (1/2t)(‖x−x*‖² − ‖x⁺−x*‖²).", MINT, 19),
            ("• Mắt xích 3: Tổng lồng nhau + đơn điệu giảm f(x⁽ⁱ⁾).", LAVENDER, 19),
            ("• Bài học 06-03-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
