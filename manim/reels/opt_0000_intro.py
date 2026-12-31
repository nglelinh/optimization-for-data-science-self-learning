"""Manim 3D-neon reel (>= 3 min): Chapter 00 Roadmap — 4 Mathematical Pillars & Boundary Optimum.
Lesson: 00 Introduction (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00 Introduction ─────────────────────────
def f_quad(x):
    return (x - 3.0) ** 2 + 2.0


def df_quad(x):
    return 2.0 * (x - 3.0)


X_UNCON = 3.0
F_UNCON = f_quad(X_UNCON)
X_STAR = 4.0
F_STAR = f_quad(X_STAR)
assert abs(df_quad(X_UNCON)) < 1e-12
assert abs(F_UNCON - 2.0) < 1e-12
assert abs(df_quad(X_STAR) - 2.0) < 1e-12
assert abs(F_STAR - 3.0) < 1e-12
assert all(df_quad(x) >= 2.0 for x in np.linspace(4.0, 6.0, 21))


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


class OptCh00Intro(Scene):
    def construct(self):
        stars = make_starfield(90, seed=100)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~36s): 4 Mathematical Pillars Powering Optimization
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · GIỚI THIỆU & BẢN ĐỒ NỀN TẢNG", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bốn Trụ Cột Toán Học", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("của Tối Ưu Hóa Hiện Đại", size=44, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Từ xe tự lái, xếp lịch bay đến huấn luyện LLM", color=SKY, size=25, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Mọi thuật toán tối ưu đều đứng trên 4 trụ cột:", GOLD, 23),
            ("• Giải tích (∇f, ∇²f): la bàn chỉ hướng giảm & độ cong.", CYAN, 21),
            ("• ĐSTT (Ax=b, xᵀQx): khung xương tính toán đa chiều.", MINT, 21),
            ("• Tôpô & Xác suất: đảm bảo tồn tại nghiệm & xử lý nhiễu.", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        center = np.array([0.0, 0.35, 0.0])
        pillars = [
            ("Giải tích", "∇f, ∇²f, Taylor", CYAN, np.array([-1.65, 1.85, 0.0])),
            ("Đại số TT", "Ax ≤ b, xᵀQx", MINT, np.array([1.65, 1.85, 0.0])),
            ("Tập & Tôpô", "Đóng, Compact", GOLD, np.array([-1.65, -1.15, 0.0])),
            ("Xác suất", "E[ℓ], MLE, SGD", PINK, np.array([1.65, -1.15, 0.0])),
        ]

        hub_ring = Circle(radius=0.88, color=LAVENDER, fill_color="#0e1726", fill_opacity=0.95, stroke_width=3.5).move_to(center)
        hub_txt = Text("TỐI ƯU\nHÓA", font=SERIF, font_size=24, color=WHITE, line_spacing=0.9).move_to(center)
        hub = VGroup(hub_ring, hub_txt)

        nodes = VGroup()
        edges = VGroup()
        for name, sub, col, pos in pillars:
            e = Line(pos, center, color=col, stroke_width=2.6, stroke_opacity=0.55)
            edges.add(e)
            box = RoundedRectangle(width=2.25, height=1.18, corner_radius=0.18, fill_color="#071821", fill_opacity=0.95, stroke_color=col, stroke_width=2.4).move_to(pos)
            t1 = Text(name, font=SANS, font_size=22, color=col)
            t2 = Text(sub, font=SANS, font_size=17, color=WHITE)
            lbl = VGroup(t1, t2).arrange(DOWN, buff=0.08).move_to(pos)
            nodes.add(VGroup(box, lbl))

        self.play(FadeIn(hub, scale=0.85), run_time=1.5)
        self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.15), LaggedStart(*[FadeIn(n, scale=0.9) for n in nodes], lag_ratio=0.15), run_time=3.5)

        pulse_tr = ValueTracker(0.0)

        def make_pulses():
            u = pulse_tr.get_value()
            g = VGroup()
            for idx, (_, _, col, pos) in enumerate(pillars):
                frac = (u + idx * 0.25) % 1.0
                p = pos * (1 - frac) + center * frac
                g.add(Dot(p, radius=0.11, color=col).set_opacity(0.4))
                g.add(Dot(p, radius=0.06, color=WHITE))
            ang = u * 2 * math.pi
            orb = center + np.array([math.cos(ang) * 0.98, math.sin(ang) * 0.98, 0.0])
            g.add(Dot(orb, radius=0.08, color=GOLD))
            return g

        pulses = always_redraw(make_pulses)
        self.add(pulses)
        self.play(pulse_tr.animate.set_value(3.0), run_time=24.0, rate_func=linear)
        self.wait(3.5)

        self.remove(pulses)
        self.play(FadeOut(Group(cap1, card1, hub, nodes, edges)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Worked Example — min_{x ∈ [4,6]} (x − 3)² + 2
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Bài toán mẫu: min f(x) = (x − 3)² + 2 trên [4, 6]", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Trụ cột 1 (Giải tích) tìm đáy không ràng buộc:", GOLD, 23),
            ("• f(x) = (x − 3)² + 2  ⇒  f'(x) = 2(x − 3) = 0 ⇔ x = 3.", CYAN, 21),
            ("• f''(x) = 2 > 0 (lồi mạnh): đáy parabol là (3, 2).", MINT, 21),
            ("• Nhưng Trụ cột 3 (Tập hợp) cảnh báo: 3 ∉ [4, 6]!", CORAL, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt_p(x, y_val):
            # x in [0.5, 6.8] -> [-2.4, 2.4]; y in [0, 12] -> [-2.0, 2.25]
            px = -2.4 + (x - 0.5) / 6.3 * 4.8
            py = -2.0 + (y_val / 12.0) * 4.25
            return np.array([px, py, 0.0])

        x_ax = Line(pt_p(0.5, 0), pt_p(6.8, 0), color=WHITE, stroke_opacity=0.30, stroke_width=1.8)
        y_ax = Line(pt_p(0.8, 0), pt_p(0.8, 12), color=WHITE, stroke_opacity=0.25, stroke_width=1.6)
        ticks = VGroup()
        for xv in (1, 2, 3, 4, 5, 6):
            p0 = pt_p(xv, 0)
            ticks.add(Line(p0 + DOWN * 0.07, p0 + UP * 0.07, color=WHITE, stroke_opacity=0.45, stroke_width=1.6))
            ticks.add(Text(str(xv), font=SANS, font_size=17, color=WHITE).next_to(p0, DOWN, buff=0.10))

        xs = np.linspace(0.6, 6.2, 100)
        curve = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt_p(x, f_quad(x)) for x in xs])

        # Highlight feasible region D = [4, 6]
        feas_bar = Line(pt_p(4.0, 0), pt_p(6.0, 0), color=MINT, stroke_width=8.0)
        feas_band = Polygon(
            pt_p(4.0, 0), pt_p(6.0, 0), pt_p(6.0, 11.5), pt_p(4.0, 11.5),
            fill_color=MINT, fill_opacity=0.11, stroke_color=MINT, stroke_width=1.8, stroke_opacity=0.55,
        )
        feas_lbl = Text("Miền khả thi D = [4, 6]", font=SANS, font_size=19, color=MINT).move_to(pt_p(5.0, 10.6))

        uncon_dot = Dot(pt_p(3.0, 2.0), radius=0.11, color=CORAL)
        uncon_lbl = Text("Đáy tự do (3, 2) ∉ D", font=SANS, font_size=19, color=CORAL).next_to(uncon_dot, DOWN + LEFT, buff=0.12)

        self.play(Create(x_ax), Create(y_ax), FadeIn(ticks), Create(curve), run_time=2.5)
        self.play(FadeIn(feas_band), Create(feas_bar), FadeIn(feas_lbl), run_time=2.0)
        self.play(FadeIn(uncon_dot, scale=1.4), FadeIn(uncon_lbl), run_time=1.8)

        x_tr = ValueTracker(1.2)

        def make_probe():
            xv = x_tr.get_value()
            yv = f_quad(xv)
            sl = df_quad(xv)
            p = pt_p(xv, yv)
            dx = 0.65
            p_l = pt_p(xv - dx, yv - sl * dx)
            p_r = pt_p(xv + dx, yv + sl * dx)
            tan_line = Line(p_l, p_r, color=GOLD, stroke_width=3.0)
            in_d = 4.0 <= xv <= 6.0
            d_col = MINT if in_d else CORAL
            dot = Dot(p, radius=0.11, color=d_col)
            ring = Circle(radius=0.20, color=d_col, stroke_width=2.2).move_to(p)
            status = "KHẢ THI" if in_d else "NGOÀI MIỀN D"
            readout = Text(f"x = {xv:.2f}  ·  f(x) = {yv:.2f}  ·  f'(x) = {sl:+.2f}  [{status}]", font=SANS, font_size=20, color=d_col).move_to([0, 3.00, 0])
            if readout.width > 5.5:
                readout.scale_to_fit_width(5.5)
            return VGroup(tan_line, ring, dot, readout)

        probe_dyn = always_redraw(make_probe)
        self.add(probe_dyn)
        self.play(x_tr.animate.set_value(3.0), run_time=7.0, rate_func=smooth)
        self.wait(4.0)
        self.play(x_tr.animate.set_value(5.8), run_time=9.0, rate_func=smooth)
        self.wait(3.5)
        self.play(x_tr.animate.set_value(4.0), run_time=7.5, rate_func=smooth)
        self.wait(4.0)

        self.remove(probe_dyn)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Boundary Optimum vs Interior Stationary Point
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Nghiệm trên biên x* = 4 & Định lý Weierstrass", color=MINT, size=24, y=4.05)
        card3 = badge_box([
            ("Vì sao nghiệm tối ưu nằm ngay tại biên trái x* = 4?", GOLD, 23),
            ("• D = [4, 6] đóng & bị chặn (compact) ⇒ tồn tại min toàn cục.", CYAN, 21),
            ("• Trên [4, 6]: f'(x) ≥ 2 > 0 ⇒ hướng giảm −f'(x) luôn sang trái.", MINT, 21),
            ("• Bị tường x = 4 chặn lại ⇒ x* = 4, giá trị f(4) = 3!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Wall at x = 4
        wall = Line(pt_p(4.0, 0.0), pt_p(4.0, 11.5), color=GOLD, stroke_width=5.0)
        wall_lbl = Text("Tường ràng buộc x = 4", font=SANS, font_size=18, color=GOLD).next_to(pt_p(4.0, 7.8), LEFT, buff=0.12)
        self.play(Create(wall), FadeIn(wall_lbl), run_time=1.8)

        desc_tr = ValueTracker(5.8)

        def make_descent():
            xv = desc_tr.get_value()
            yv = f_quad(xv)
            p = pt_p(xv, yv)
            # Negative gradient arrow pointing left
            neg_arr = Arrow(p, p + LEFT * 0.95, buff=0.05, color=PINK, stroke_width=5.0)
            dot = Dot(p, radius=0.12, color=MINT)
            at_wall = abs(xv - 4.0) < 0.04
            msg = "CHẠM BIÊN x* = 4: −f'(4) = −2 bị tường chặn! f(4) = 3" if at_wall else f"Hạ dốc trong D: x = {xv:.2f}, −f'(x) = {-df_quad(xv):.2f} (sang trái)"
            col_m = GOLD if at_wall else PINK
            lbl = Text(msg, font=SANS, font_size=20, color=col_m).move_to([0, 3.00, 0])
            if lbl.width > 5.5:
                lbl.scale_to_fit_width(5.5)
            return VGroup(neg_arr, dot, lbl)

        desc_dyn = always_redraw(make_descent)
        self.add(desc_dyn)
        self.play(desc_tr.animate.set_value(4.0), run_time=10.0, rate_func=smooth)

        star_ring = Circle(radius=0.25, color=GOLD, stroke_width=3.8).move_to(pt_p(4.0, 3.0))
        star_lbl = Text("x* = 4, f* = 3 ✓", font=SANS, font_size=21, color=GOLD).next_to(pt_p(4.0, 3.0), RIGHT, buff=0.18)
        self.play(Create(star_ring), FadeIn(star_lbl), run_time=1.8)
        self.wait(8.0)

        # Repeat slide from x=5.5 -> 4.0 to reinforce geometric wall stopping
        self.play(desc_tr.animate.set_value(5.5), run_time=4.5, rate_func=smooth)
        self.play(desc_tr.animate.set_value(4.0), run_time=6.5, rate_func=smooth)
        self.wait(7.5)

        self.remove(desc_dyn)
        self.play(FadeOut(Group(cap3, card3, x_ax, y_ax, ticks, curve, feas_band, feas_bar, feas_lbl, uncon_dot, uncon_lbl, wall, wall_lbl, star_ring, star_lbl)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~39s): Interactive Roadmap of Chapter 00 (00-01 -> 00-05)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Lộ trình 5 chặng Chương 00 → AI Hiện đại", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Mỗi bài trong Chương 00 mở khóa trực tiếp một công cụ lõi:", GOLD, 23),
            ("• 00-01 Giải tích & 00-02 ĐSTT: Gradient, Hessian, Ax=b.", CYAN, 21),
            ("• 00-03 Tôpô & 00-04 Xác suất: Compact, MLE, Jensen, SGD.", MINT, 21),
            ("• 00-05 Ứng dụng 2022–2025: Autodiff, LoRA & Diffusion!", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        stops = [
            ("00-01  Giải tích", "Liên tục · ∇f · Taylor", CYAN, np.array([0.0, 2.25, 0.0])),
            ("00-02  Đại số tuyến tính", "Chuẩn · Ax=b · Giá trị riêng", MINT, np.array([0.0, 1.30, 0.0])),
            ("00-03  Tập hợp & Tôpô", "Đóng · Compact · Weierstrass", GOLD, np.array([0.0, 0.35, 0.0])),
            ("00-04  Xác suất & TK", "ERM · MLE/MAP · Jensen", PINK, np.array([0.0, -0.60, 0.0])),
            ("00-05  AI 2022–2025", "Autodiff · LoRA · Diffusion", LAVENDER, np.array([0.0, -1.55, 0.0])),
        ]

        spine = Line(stops[0][3] + LEFT * 2.25, stops[-1][3] + LEFT * 2.25, color=TEAL, stroke_width=3.2, stroke_opacity=0.6)
        self.play(Create(spine), run_time=1.2)

        step_tr = ValueTracker(0.0)

        def make_roadmap():
            u = step_tr.get_value()
            active = min(4, int(round(u)))
            g = VGroup()
            for i, (head, desc, col, pos) in enumerate(stops):
                is_cur = (i == active)
                op = 1.0 if i <= active else 0.35
                sw = 3.2 if is_cur else 1.6
                dot_p = pos + LEFT * 2.25
                g.add(Dot(dot_p, radius=0.14 if is_cur else 0.09, color=col).set_opacity(op))
                box = RoundedRectangle(width=4.45, height=0.76, corner_radius=0.14, fill_color="#071821", fill_opacity=0.92 * op, stroke_color=col, stroke_width=sw, stroke_opacity=op).move_to(pos + RIGHT * 0.32)
                t1 = Text(head, font=SANS, font_size=20, color=col).set_opacity(op)
                t2 = Text(desc, font=SANS, font_size=16, color=WHITE).set_opacity(op)
                txt_g = VGroup(t1, t2).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
                if txt_g.width > 4.1:
                    txt_g.scale_to_fit_width(4.1)
                txt_g.move_to(box.get_center())
                g.add(box, txt_g)
            # Moving orb on spine
            y_orb = stops[0][3][1] - (u / 4.0) * (stops[0][3][1] - stops[-1][3][1])
            orb_p = np.array([-2.25, y_orb, 0.0])
            g.add(Dot(orb_p, radius=0.22, color=GOLD).set_opacity(0.35))
            g.add(Dot(orb_p, radius=0.10, color=WHITE))
            return g

        road_dyn = always_redraw(make_roadmap)
        self.add(road_dyn)
        for k in (0.0, 1.0, 2.0, 3.0, 4.0):
            if k > 0:
                self.play(step_tr.animate.set_value(k), run_time=4.5, rate_func=smooth)
            self.wait(3.2)

        self.remove(road_dyn)
        self.play(FadeOut(Group(cap4, card4, spine)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Chương 00 Giới thiệu Tối ưu hóa", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Tối ưu hóa kết hợp 4 trụ cột: Giải tích, ĐSTT, Tôpô, Xác suất.", CYAN, 22),
            ("2. Đặt f'(x) = 0 chỉ đúng khi nghiệm nằm trong phần trong miền D.", GOLD, 22),
            ("3. Khi có ràng buộc (D = [4, 6]), nghiệm thường nằm ngay trên biên.", MINT, 22),
            ("4. Chương 00 tạo ngôn ngữ trực tiếp cho Autodiff, LoRA & Diffusion.", PINK, 21),
            ("• Bài học 00 Giới thiệu · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
