"""Manim 3D-neon reel (>= 3 min): Conic Programming (CP).
Lesson: 05-06 Quy Hoach Non (CP) (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-06 ───────────────────────────────────
# Mixed Cone Program:
# min_{x1, x2} -x1 - x2  s.t.  x1 >= 0, x2 >= 0, sqrt(x1^2 + x2^2) <= 2
# Standard CP form: Gx + s = h, s in K = R_+^2 x Q^3
# Optimal: x* = (sqrt(2), sqrt(2)), f* = -2*sqrt(2) ~= -2.8284
# Slack s* = (sqrt(2), sqrt(2), 2, sqrt(2), sqrt(2))
x_opt = math.sqrt(2.0)
f_opt = -2.0 * x_opt
assert abs(math.hypot(x_opt, x_opt) - 2.0) < 1e-12
assert abs(f_opt - (-2.8284271247461903)) < 1e-12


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


class OptConicProg(Scene):
    def construct(self):
        stars = make_starfield(90, seed=506)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · QUY HOẠCH NÓN (CP)", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Nón Thống Nhất", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Từ Điển Nón Chuẩn · Tích Đề-các · Đối Ngẫu Nón", size=29, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): 3D Standard Cones Dictionary (R_+^3, Q^3, S_+^2, K_exp)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Từ điển Nón chuẩn:  LP, SOCP, SDP, và Nón Mũ", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Mọi bài toán lồi đều chung cấu trúc:  min cᵀx  s.t.  Gx + s = h, s ∈ K:", GOLD, 20),
            ("• K = ℝ₊ⁿ (LP)  ·  K = Qⁿ (SOCP)  ·  K = S₊ⁿ (SDP).", CYAN, 20),
            ("• K_exp = cl{(x,y,z) : y > 0, y·e^(x/y) ≤ z} sinh ra Logistic & Entropy!", MINT, 19),
            ("• Chỉ đổi ĐÚNG 1 ký hiệu nón K mà giải được cả thế giới tối ưu!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        az_tr = ValueTracker(0.4)
        mode_tr = ValueTracker(0.0)  # 0..1: R+ -> Q3 -> K_exp
        th_vals = np.linspace(0, 2 * math.pi, 40, endpoint=False)

        def make_cone_dict():
            az = az_tr.get_value()
            m = mode_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            apex3 = np.array([0.0, 0.0, -1.25])
            ap = apex3 @ R.T
            ap2 = np.array([ap[0] * 0.92, 0.35 + ap[1] * 0.92, 0.0])

            for idx, h_val in enumerate([0.65, 1.30, 1.95]):
                pts3 = []
                for th in th_vals:
                    c, s = math.cos(th), math.sin(th)
                    r_sq = 0.85 / max(abs(c), abs(s), 1e-4) * 0.85
                    r_ci = 0.85
                    r_ex = 0.85 * (1.0 + 0.35 * c - 0.18 * (s * s))
                    if m < 0.5:
                        w = m * 2.0
                        r = r_sq * (1 - w) + r_ci * w
                    else:
                        w = (m - 0.5) * 2.0
                        r = r_ci * (1 - w) + r_ex * w
                    pts3.append([h_val * r * c, h_val * r * s, -1.25 + h_val * 1.25])
                pts3 = np.array(pts3)
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                col = [TEAL, CYAN, PINK][idx]
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.88).set_points_smoothly(pts2))

            for k in range(4):
                th = k * math.pi / 2.0 + math.pi / 4.0
                c, s = math.cos(th), math.sin(th)
                r_sq = 0.85 / max(abs(c), abs(s), 1e-4) * 0.85
                r_ci = 0.85
                r_ex = 0.85 * (1.0 + 0.35 * c - 0.18 * (s * s))
                r = (r_sq * (1 - m * 2) + r_ci * (m * 2)) if m < 0.5 else (r_ci * (1 - (m - 0.5) * 2) + r_ex * ((m - 0.5) * 2))
                tip3 = np.array([1.95 * r * c, 1.95 * r * s, -1.25 + 1.95 * 1.25])
                tp = tip3 @ R.T
                tp2 = np.array([tp[0] * 0.92, 0.35 + tp[1] * 0.92, 0.0])
                g.add(Line(ap2, tp2, color=GOLD, stroke_width=2.0, stroke_opacity=0.6))

            if m < 0.33:
                lbl, col = "K = ℝ₊ⁿ  (Góc phần tư không âm · LP)", MINT
            elif m < 0.72:
                lbl, col = "K = Qⁿ  (Nón bậc hai · SOCP)", CYAN
            else:
                lbl, col = "K = K_exp  (Nón mũ · Logistic / Entropy)", PINK
            g.add(fit_readout(lbl, col))
            return g

        dict_obj = always_redraw(make_cone_dict)
        self.add(dict_obj)
        self.play(az_tr.animate.set_value(0.4 + 2.0 * math.pi), mode_tr.animate.set_value(0.5), run_time=19.0, rate_func=linear)
        self.play(az_tr.animate.set_value(0.4 + 4.0 * math.pi), mode_tr.animate.set_value(1.0), run_time=19.0, rate_func=linear)
        self.wait(2.0)
        self.remove(dict_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Worked Example — Mixed Cone Program min -x1 - x2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Ví dụ:  min −x₁ − x₂  s.t.  x₁, x₂ ≥ 0,  ‖x‖₂ ≤ 2", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Bài toán hỗn hợp trên tích nón  K = ℝ₊² × Q³:", GOLD, 20),
            ("• Miền khả thi: phần tư đĩa tròn góc phần tư I, bán kính r = 2.", WHITE, 20),
            ("• Quét đường mức −x₁ − x₂ = c xuống tới tiếp điểm trên cung tròn.", CYAN, 20),
            ("• Nghiệm tối ưu:  x* = (√2, √2) ≈ (1.41, 1.41),  f* = −2√2 ≈ −2.83 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x1, x2):
            return np.array([-1.25 + x1 * 1.25, -1.05 + x2 * 1.25, 0.0])

        ax1 = Arrow(pt2(-0.35, 0), pt2(2.7, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax2 = Arrow(pt2(0, -0.35), pt2(0, 2.7), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax1.get_end(), DOWN, buff=0.06)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax2.get_end(), RIGHT, buff=0.06)

        arc_pts = [pt2(0, 0)] + [pt2(2.0 * math.cos(th), 2.0 * math.sin(th)) for th in np.linspace(0, math.pi / 2.0, 40)]
        qdisk = Polygon(*arc_pts, fill_color=TEAL, fill_opacity=0.24, stroke_color=TEAL, stroke_width=3.4)
        qlbl = Text("‖x‖₂ ≤ 2", font=SANS, font_size=18, color=TEAL).move_to(pt2(0.85, 0.85))
        base_ex = VGroup(ax1, ax2, lx1, lx2, qdisk, qlbl)
        self.play(FadeIn(base_ex), run_time=1.4)

        c_tr = ValueTracker(0.5)

        def make_level_line():
            cv = c_tr.get_value()
            at_opt = abs(cv - 2.0 * x_opt) < 0.06
            col = GOLD if at_opt else CYAN
            p_a = pt2(-0.2, cv + 0.2)
            p_b = pt2(cv + 0.2, -0.2)
            ln = DashedLine(p_a, p_b, color=col, stroke_width=3.2)
            pm = pt2(cv / 2.0, cv / 2.0)
            dp = Dot(pm, radius=0.105, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(pm)
            status = "TIẾP XÚC x*=(√2, √2) ✓" if at_opt else ("KHẢ THI" if cv < 2.0 * x_opt else "NGOÀI MIỀN ✗")
            read = fit_readout(f"f = −(x₁ + x₂) = { -cv:+.2f}   [{status}]", col)
            return VGroup(ln, dp, ring, read)

        lvl_obj = always_redraw(make_level_line)
        self.add(lvl_obj)
        self.play(c_tr.animate.set_value(2.0 * x_opt), run_time=14.0, rate_func=smooth)
        d_opt = Dot(pt2(x_opt, x_opt), radius=0.11, color=GOLD)
        l_opt = Text("x*=(√2, √2)", font=SANS, font_size=18, color=GOLD).next_to(d_opt, UP + RIGHT, buff=0.08)
        self.play(FadeIn(d_opt), FadeIn(l_opt), run_time=1.0)
        self.wait(5.0)
        self.play(c_tr.animate.set_value(3.35), run_time=7.5, rate_func=smooth)
        self.play(c_tr.animate.set_value(2.0 * x_opt), run_time=7.5, rate_func=smooth)
        self.wait(3.0)
        self.remove(lvl_obj)
        self.play(FadeOut(Group(cap2, card2, base_ex, d_opt, l_opt)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Packing into Cartesian Product K = R_+^2 x Q^3
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Đóng gói tích nón:  Gx + s = h,  s ∈ ℝ₊² × Q³", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Mọi phi tuyến đều được đóng gói sạch vào hình học của nón s ∈ K:", GOLD, 20),
            ("• (s₁, s₂) = (x₁, x₂) ∈ ℝ₊²  (hai ràng buộc tuyến tính không âm).", CYAN, 20),
            ("• (s₃, s₄, s₅) = (2, x₁, x₂) ∈ Q³  vì  √(s₄² + s₅²) ≤ s₃.", MINT, 20),
            ("• Tại nghiệm x*:  s* = (√2, √2, 2, √2, √2)ᵀ  với √(2 + 2) = 2 ✓", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        phi_tr = ValueTracker(0.1)

        def make_slack_bars():
            phi = phi_tr.get_value()
            x1v = 2.0 * math.cos(phi)
            x2v = 2.0 * math.sin(phi)
            s_vals = [x1v, x2v, 2.0, x1v, x2v]
            labels = ["s₁=x₁", "s₂=x₂", "s₃=2", "s₄=x₁", "s₅=x₂"]
            cols = [MINT, MINT, GOLD, CYAN, CYAN]
            g = VGroup()
            xs = [-1.9, -0.95, 0.0, 0.95, 1.9]
            by0 = -1.25
            for xv, sv, lb, col in zip(xs, s_vals, labels, cols):
                bh = (sv / 2.2) * 2.8
                bg = Line([xv, by0, 0], [xv, by0 + 2.8, 0], color=WHITE, stroke_opacity=0.18, stroke_width=16.0)
                fg = Line([xv, by0, 0], [xv, by0 + bh, 0], color=col, stroke_width=16.0)
                t_top = Text(f"{sv:.2f}", font=SANS, font_size=17, color=col).next_to([xv, by0 + bh, 0], UP, buff=0.08)
                t_bot = Text(lb, font=SANS, font_size=16, color=WHITE).next_to([xv, by0, 0], DOWN, buff=0.10)
                g.add(bg, fg, t_top, t_bot)
            b_r = Text("ℝ₊²", font=SANS, font_size=22, color=MINT).move_to([-1.42, 2.15, 0])
            b_q = Text("Q³  (√(s₄²+s₅²) = 2.00 ≤ s₃)", font=SANS, font_size=20, color=CYAN).move_to([0.95, 2.15, 0])
            g.add(b_r, b_q)
            at_opt = abs(phi - math.pi / 4.0) < 0.05
            f_now = -(x1v + x2v)
            read = fit_readout(f"s = ({x1v:.2f}, {x2v:.2f}, 2.00, {x1v:.2f}, {x2v:.2f})  ·  f = {f_now:.2f}" + (" ★" if at_opt else ""), GOLD if at_opt else CYAN)
            g.add(read)
            return g

        slack_obj = always_redraw(make_slack_bars)
        self.add(slack_obj)
        self.play(phi_tr.animate.set_value(math.pi / 2.0 - 0.1), run_time=17.0, rate_func=smooth)
        self.play(phi_tr.animate.set_value(math.pi / 4.0), run_time=14.0, rate_func=smooth)
        self.wait(8.0)
        self.remove(slack_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Conic Duality & Gap -> 0 (Clarabel / SCS / MOSEK)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Đối ngẫu Nón:  Khe hở đối ngẫu cᵀx + bᵀy → 0", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Tính đối xứng đẹp giữa bài toán Gốc (K) và Đối ngẫu (K*):", GOLD, 20),
            ("• Gốc:  min cᵀx  s.t.  Gx + s = h, s ∈ K.", CYAN, 20),
            ("• Đối ngẫu:  max −hᵀz  s.t.  Gᵀz + c = 0, z ∈ K*.", PINK, 20),
            ("• Khi khe hở sᵀz → 0, bộ giải chứng nhận nghiệm tối ưu toàn cục ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        gap_tr = ValueTracker(0.0)

        def make_duality():
            u = gap_tr.get_value()
            p_val = -1.2 * (1 - u) + f_opt * u
            d_val = -4.4 * (1 - u) + f_opt * u
            gap = p_val - d_val
            def vy(val):
                return -1.2 + ((val - (-4.6)) / 3.6) * 3.2

            py = vy(p_val)
            dy = vy(d_val)
            oy = vy(f_opt)
            opt_line = DashedLine([-2.3, oy, 0], [2.3, oy, 0], color=GOLD, stroke_width=2.4)
            p_line = Line([-2.2, py, 0], [-0.15, py, 0], color=CYAN, stroke_width=5.0)
            d_line = Line([0.15, dy, 0], [2.2, dy, 0], color=PINK, stroke_width=5.0)
            p_lbl = Text(f"Gốc: {p_val:.2f}", font=SANS, font_size=19, color=CYAN).next_to(p_line, UP, buff=0.10)
            d_lbl = Text(f"Đối ngẫu: {d_val:.2f}", font=SANS, font_size=19, color=PINK).next_to(d_line, DOWN, buff=0.10)
            gap_arr = DoubleArrow([0, dy, 0], [0, py, 0], buff=0.05, color=MINT if gap < 0.1 else GOLD, stroke_width=3.0) if gap > 0.12 else Dot([0, oy, 0], radius=0.12, color=GOLD)
            status = "HỘI TỤ TỐI ƯU f* = −2.83 ✓" if gap < 0.08 else f"Khe hở đối ngẫu = {gap:.2f}"
            read = fit_readout(status, GOLD if gap < 0.08 else MINT)
            return VGroup(opt_line, p_line, d_line, p_lbl, d_lbl, gap_arr, read)

        dual_obj = always_redraw(make_duality)
        self.add(dual_obj)
        self.play(gap_tr.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(5.0)
        self.play(gap_tr.animate.set_value(0.25), run_time=4.5, rate_func=smooth)
        self.play(gap_tr.animate.set_value(1.0), run_time=3.5, rate_func=smooth)
        self.wait(1.0)
        self.remove(dual_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Formula & Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ngôn ngữ máy của Tối ưu hóa Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("Bài toán Quy hoạch Nón (CP):", GOLD, 22),
            ("  min cᵀx + d   s.t.   Fx + g ≼_K 0,   Ax = b", CYAN, 21),
            ("• K = ℝ₊ⁿ → LP  |  K = Qⁿ → SOCP  |  K = S₊ⁿ → SDP.", MINT, 20),
            ("• Tích Đề-các K = ℝ₊ × Q × S₊ xử lý bài toán hỗn hợp trong 1 bộ giải.", LAVENDER, 20),
            ("• Đối ngẫu nón (K*) là nền tảng của Clarabel, SCS và MOSEK.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.8, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
