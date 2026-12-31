"""Manim 3D-neon reel (>= 3 min): Foundations in Modern AI — Reverse-mode Autodiff, LoRA & Diffusion Score Matching.
Lesson: 00-05 Applications and Recent Developments (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-05 Applications & Recent ─────────────
# 1. Reverse-mode Autodiff: L(w) = (w*x - y)^2 at x=2, w=3, y=10
X_AD, W_AD, Y_AD = 2.0, 3.0, 10.0
Z_AD = W_AD * X_AD        # 6
E_AD = Z_AD - Y_AD        # -4
L_AD = E_AD ** 2          # 16
DL_DE = 2.0 * E_AD        # -8
DL_DZ = DL_DE * 1.0       # -8
DL_DW = DL_DZ * X_AD      # -16
assert abs(Z_AD - 6.0) < 1e-12 and abs(E_AD - (-4.0)) < 1e-12 and abs(L_AD - 16.0) < 1e-12
assert abs(DL_DE - (-8.0)) < 1e-12 and abs(DL_DW - (-16.0)) < 1e-12

# 2. LoRA Parameter Savings on 1024x1024 layer with r=8
D_LORA, K_LORA, R_LORA = 1024, 1024, 8
FULL_PARAMS = D_LORA * K_LORA                    # 1,048,576
LORA_PARAMS = R_LORA * (D_LORA + K_LORA)         # 16,384
RATIO_PCT = 100.0 * LORA_PARAMS / FULL_PARAMS    # 1.5625%
SAVED_PCT = 100.0 - RATIO_PCT                    # 98.4375%
assert FULL_PARAMS == 1048576
assert LORA_PARAMS == 16384
assert abs(RATIO_PCT - 1.5625) < 1e-9
assert abs(SAVED_PCT - 98.4375) < 1e-9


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


class OptCh00Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=105)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~37s): Bridge from Chapter 00 Foundations to 2022-2026 AI
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · 00-05 ỨNG DỤNG AI HIỆN ĐẠI (2022–2025)", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Từ Nền Tảng Toán Học", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("đến Autodiff, LoRA & Diffusion", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("3 đột phá AI gần đây đều sinh trực tiếp từ Chương 00", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Công thức thế kỷ 18–19 vận hành hệ thống AI 2022–2026:", GOLD, 22),
            ("• Quy tắc dây chuyền  →  Vi phân tự động ngược (Autodiff).", CYAN, 21),
            ("• Hạng ma trận (ĐSTT) →  Tinh chỉnh hạng thấp LoRA (W₀ + BA).", MINT, 21),
            ("• Gradient log-mật độ →  Score Matching & Mô hình Khuếch tán.", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=1.8)

        rows = [
            ("Quy tắc dây chuyền", "Autodiff & JAXopt", CYAN, 1.75),
            ("Hạng ma trận thấp", "LoRA: W = W₀ + BA", MINT, 0.35),
            ("∇ₓ log p_t(x)", "Diffusion / EDM", PINK, -1.05),
        ]
        left_boxes = VGroup()
        right_boxes = VGroup()
        bridges = VGroup()
        for ltxt, rtxt, col, yy in rows:
            lb = RoundedRectangle(width=2.15, height=0.95, corner_radius=0.14, fill_color="#071821", fill_opacity=0.95, stroke_color=col, stroke_width=2.2).move_to([-1.55, yy, 0])
            lt = Text(ltxt, font=SANS, font_size=18, color=col)
            if lt.width > 1.95:
                lt.scale_to_fit_width(1.95)
            lt.move_to(lb.get_center())
            rb = RoundedRectangle(width=2.15, height=0.95, corner_radius=0.14, fill_color="#0e1726", fill_opacity=0.95, stroke_color=GOLD, stroke_width=2.2).move_to([1.55, yy, 0])
            rt = Text(rtxt, font=SANS, font_size=18, color=GOLD)
            if rt.width > 1.95:
                rt.scale_to_fit_width(1.95)
            rt.move_to(rb.get_center())
            arr = Arrow([-0.42, yy, 0], [0.42, yy, 0], buff=0, color=col, stroke_width=4.0)
            left_boxes.add(VGroup(lb, lt))
            right_boxes.add(VGroup(rb, rt))
            bridges.add(arr)

        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in left_boxes], lag_ratio=0.2), run_time=2.5)
        self.play(LaggedStart(*[GrowArrow(a) for a in bridges], lag_ratio=0.2), LaggedStart(*[FadeIn(b, shift=LEFT * 0.2) for b in right_boxes], lag_ratio=0.2), run_time=2.8)

        flow_tr = ValueTracker(0.0)

        def make_bridge_pulses():
            u = flow_tr.get_value()
            g = VGroup()
            for idx, (_, _, col, yy) in enumerate(rows):
                frac = (u + idx * 0.33) % 1.0
                px = -0.42 + frac * 0.84
                g.add(Dot([px, yy, 0], radius=0.10, color=col).set_opacity(0.45))
                g.add(Dot([px, yy, 0], radius=0.055, color=WHITE))
            return g

        bp_dyn = always_redraw(make_bridge_pulses)
        self.add(bp_dyn)
        self.play(flow_tr.animate.set_value(4.0), run_time=24.0, rate_func=linear)
        self.wait(3.5)

        self.remove(bp_dyn)
        self.play(FadeOut(Group(cap1, card1, left_boxes, right_boxes, bridges)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~47s): Reverse-Mode Autodiff on L(w) = (wx − y)²
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Autodiff ngược cho L(w) = (wx − y)² (x=2, w=3, y=10)", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("Một lượt xuôi + một lượt ngược lấy trọn gradient ∂L/∂w:", GOLD, 22),
            ("• Lượt xuôi: z = wx = 6  →  e = z − y = −4  →  L = e² = 16.", CYAN, 21),
            ("• Lượt ngược: ∂L/∂e = 2e = −8  →  ∂L/∂z = −8  →  ∂L/∂w = −16.", PINK, 21),
            ("• Dấu âm (−16) báo cần tăng w để kéo z = 6 tiến sát y = 10!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # 4 computational graph nodes
        g_nodes = [
            ("w = 3", "x = 2", CYAN, np.array([-2.15, 0.55, 0.0])),
            ("z = wx", "6", SKY, np.array([-0.72, 0.55, 0.0])),
            ("e = z−y", "−4", GOLD, np.array([0.72, 0.55, 0.0])),
            ("L = e²", "16", PINK, np.array([2.15, 0.55, 0.0])),
        ]
        node_objs = VGroup()
        fwd_edges = VGroup()
        for i, (top_s, val_s, col, pos) in enumerate(g_nodes):
            c = Circle(radius=0.52, color=col, fill_color="#071821", fill_opacity=0.95, stroke_width=3.0).move_to(pos)
            t1 = Text(top_s, font=SANS, font_size=15, color=col)
            t2 = Text(val_s, font=SANS, font_size=19, color=WHITE)
            vg = VGroup(t1, t2).arrange(DOWN, buff=0.05).move_to(pos)
            node_objs.add(VGroup(c, vg))
            if i < 3:
                p_a = g_nodes[i][3] + RIGHT * 0.54
                p_b = g_nodes[i + 1][3] + LEFT * 0.54
                fwd_edges.add(Arrow(p_a, p_b, buff=0, color=CYAN, stroke_width=3.5))

        st2 = Text("Lượt xuôi (Forward Pass): tính giá trị từ trái sang phải...", font=SANS, font_size=20, color=CYAN).move_to([0, 3.00, 0])
        if st2.width > 5.5:
            st2.scale_to_fit_width(5.5)
        self.play(FadeIn(st2), FadeIn(node_objs[0]), run_time=1.8)
        for i in range(3):
            self.play(GrowArrow(fwd_edges[i]), FadeIn(node_objs[i + 1], scale=1.15), run_time=2.8)
            self.wait(1.8)

        # Backward pass arrows & gradient labels underneath
        st2b = Text("Lượt ngược (Backward Pass): nhân quy tắc dây chuyền!", font=SANS, font_size=20, color=PINK).move_to([0, 3.00, 0])
        if st2b.width > 5.5:
            st2b.scale_to_fit_width(5.5)
        self.play(Transform(st2, st2b), run_time=1.2)

        bwd_data = [
            (3, 2, "∂L/∂e = 2e = −8", PINK),
            (2, 1, "∂L/∂z = −8·1 = −8", CORAL),
            (1, 0, "∂L/∂w = −8·2 = −16", MINT),
        ]
        bwd_objs = VGroup()
        for src, dst, glbl, col in bwd_data:
            p_s = g_nodes[src][3] + DOWN * 0.65
            p_d = g_nodes[dst][3] + DOWN * 0.65
            ba = CurvedArrow(p_s, p_d, angle=-0.45, color=col, stroke_width=4.0)
            gl = Text(glbl, font=SANS, font_size=18, color=col).move_to([(p_s[0] + p_d[0]) / 2.0, -0.85 - (3 - src) * 0.42, 0])
            self.play(Create(ba), FadeIn(gl, shift=UP * 0.1), run_time=3.5)
            bwd_objs.add(ba, gl)
            self.wait(3.2)

        imp_txt = Text("Vi phân ẩn (JAXopt): ∇_θ x* = −(∇ₓF)⁻¹ ∇_θF", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.05, 0])
        self.play(FadeIn(imp_txt), run_time=1.5)
        self.wait(6.5)

        self.play(FadeOut(Group(cap2, card2, st2, node_objs, fwd_edges, bwd_objs, imp_txt)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): LoRA Low-Rank Adaptation W = W₀ + BA (98.44% Savings!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · LoRA: W = W₀ + BA tiết kiệm 98.44% tham số!", color=MINT, size=24, y=4.05)
        card3 = badge_box([
            ("Ví dụ bài học: lớp tuyến tính 1024 × 1024, chọn hạng r = 8:", GOLD, 22),
            ("• Tinh chỉnh toàn phần W₀: 1024 × 1024 = 1,048,576 tham số.", CORAL, 21),
            ("• LoRA (B: 1024×8, A: 8×1024): 16,384 tham số = chỉ 1.56%!", MINT, 21),
            ("• Đóng băng W₀, gộp BA vào W₀ khi suy luận ⇒ không tăng độ trễ!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Geometric matrix diagram: W0 (square) + B (tall thin) * A (wide thin)
        w0_sq = Square(side_length=2.15, color=SKY, fill_color=SKY, fill_opacity=0.18, stroke_width=3.0).move_to([-1.45, 0.85, 0])
        w0_lbl = Text("W₀ (Đóng băng)\n1024 × 1024", font=SANS, font_size=18, color=SKY, line_spacing=0.9).move_to(w0_sq.get_center())
        plus_t = Text("+", font=SERIF, font_size=36, color=GOLD).move_to([-0.05, 0.85, 0])
        b_rect = Rectangle(width=0.45, height=2.15, color=MINT, fill_color=MINT, fill_opacity=0.35, stroke_width=3.0).move_to([0.65, 0.85, 0])
        b_lbl = Text("B\n1024×8", font=SANS, font_size=14, color=MINT).next_to(b_rect, DOWN, buff=0.10)
        a_rect = Rectangle(width=1.55, height=0.45, color=PINK, fill_color=PINK, fill_opacity=0.35, stroke_width=3.0).move_to([1.90, 0.85, 0])
        a_lbl = Text("A (8×1024)", font=SANS, font_size=15, color=PINK).next_to(a_rect, DOWN, buff=0.18)

        self.play(FadeIn(w0_sq), FadeIn(w0_lbl), FadeIn(plus_t), FadeIn(b_rect), FadeIn(b_lbl), FadeIn(a_rect), FadeIn(a_lbl), run_time=2.5)

        # Animated parameter compression bar at bottom of stage (y = -1.55)
        bar_bg = RoundedRectangle(width=5.1, height=0.52, corner_radius=0.12, fill_color="#0e1726", fill_opacity=0.95, stroke_color=WHITE, stroke_opacity=0.35, stroke_width=1.8).move_to([0, -1.45, 0])
        self.play(FadeIn(bar_bg), run_time=1.0)

        frac_tr = ValueTracker(1.0)  # 1.0 -> 0.015625

        def make_param_bar():
            f = frac_tr.get_value()
            bw = max(0.14, 4.9 * f)
            col = CORAL if f > 0.35 else (GOLD if f > 0.08 else MINT)
            fill = RoundedRectangle(width=bw, height=0.36, corner_radius=0.08, fill_color=col, fill_opacity=0.88, stroke_width=0)
            fill.move_to(bar_bg.get_center()).align_to(bar_bg, LEFT).shift(RIGHT * 0.10)
            n_p = int(round(f * FULL_PARAMS))
            pct = f * 100.0
            st = Text(f"Tham số huấn luyện: {n_p:,} ({pct:.2f}%)", font=SANS, font_size=21, color=col).move_to([0, 3.00, 0])
            cap_b = Text(f"Tiết kiệm {100.0 - pct:.2f}% bộ nhớ gradient!", font=SANS, font_size=19, color=MINT if f < 0.05 else GOLD).next_to(bar_bg, DOWN, buff=0.16)
            return VGroup(fill, st, cap_b)

        bar_dyn = always_redraw(make_param_bar)
        self.add(bar_dyn)
        self.wait(4.0)
        self.play(frac_tr.animate.set_value(LORA_PARAMS / FULL_PARAMS), run_time=12.0, rate_func=smooth)
        self.wait(9.0)
        self.play(frac_tr.animate.set_value(0.25), run_time=4.5, rate_func=smooth)
        self.play(frac_tr.animate.set_value(LORA_PARAMS / FULL_PARAMS), run_time=5.5, rate_func=smooth)
        self.wait(3.0)

        self.remove(bar_dyn)
        self.play(FadeOut(Group(cap3, card3, w0_sq, w0_lbl, plus_t, b_rect, b_lbl, a_rect, a_lbl, bar_bg)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): Score Matching & Diffusion Reverse-Time Denoising
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Score Matching ∇ₓ log p_t(x) & Khuếch tán ngược", color=LAVENDER, size=24, y=4.05)
        card4 = badge_box([
            ("Sinh ảnh từ nhiễu trắng Gauss bằng trường vector Score:", GOLD, 22),
            ("• Mạng s_θ(x, t) học xấp xỉ trường score ∇ₓ log p_t(x).", CYAN, 21),
            ("• Bước giải ODE/SDE ngược kéo hạt nhiễu về vùng mật độ dữ liệu cao!", MINT, 21),
            ("• EDM (Karras et al., NeurIPS 2022): FID 1.79 chỉ sau 35 bước.", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        rng = np.random.default_rng(505)
        n_part = 54
        c4 = np.array([0.0, 0.25, 0.0])
        # Initial Gaussian noise cloud
        noise_pts = rng.normal(0.0, 1.15, size=(n_part, 2))
        noise_pts = np.clip(noise_pts, -2.35, 2.35)
        # Target clean twin-ring / twin-mode data manifold
        target_pts = []
        for i in range(n_part):
            ang = 2 * math.pi * (i % (n_part // 2)) / (n_part // 2)
            center_m = np.array([-1.15, 0.15]) if i < n_part // 2 else np.array([1.15, -0.15])
            target_pts.append(center_m + 0.65 * np.array([math.cos(ang), math.sin(ang)]))
        target_pts = np.array(target_pts)

        den_tr = ValueTracker(0.0)  # 0 = pure Gaussian noise -> 1 = clean data manifold

        def make_diffusion():
            u = den_tr.get_value()
            g = VGroup()
            # Faint score vector field arrows pointing toward the two rings
            for gx in np.linspace(-2.0, 2.0, 5):
                for gy in np.linspace(-1.6, 1.6, 4):
                    p = np.array([gx, gy])
                    m1 = np.array([-1.15, 0.15])
                    m2 = np.array([1.15, -0.15])
                    d1 = m1 - p
                    d2 = m2 - p
                    w1 = math.exp(-0.5 * float(d1 @ d1))
                    w2 = math.exp(-0.5 * float(d2 @ d2))
                    vec = (w1 * d1 + w2 * d2) / (w1 + w2 + 1e-6)
                    nv = np.linalg.norm(vec)
                    if nv > 0.15:
                        vec = vec / nv * 0.34
                        p0 = c4 + np.array([gx, gy, 0.0])
                        g.add(Arrow(p0, p0 + np.array([vec[0], vec[1], 0.0]), buff=0, color=TEAL, stroke_width=1.8, stroke_opacity=0.35 + 0.30 * u, max_tip_length_to_length_ratio=0.32))
            # Moving particles
            col_p = interpolate_color(ManimColor(CORAL), ManimColor(MINT), u)
            for i in range(n_part):
                cur = (1 - u) * noise_pts[i] + u * target_pts[i]
                g.add(Dot(c4 + np.array([cur[0], cur[1], 0.0]), radius=0.075, color=col_p))
            step_num = int(round(u * 35))
            st = Text(f"Khử nhiễu ngược ODE: bước {step_num}/35  ·  theo ∇ₓ log p_t(x)", font=SANS, font_size=20, color=col_p).move_to([0, 3.00, 0])
            if st.width > 5.5:
                st.scale_to_fit_width(5.5)
            g.add(st)
            return g

        diff_dyn = always_redraw(make_diffusion)
        self.add(diff_dyn)
        self.wait(3.0)
        self.play(den_tr.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(6.5)
        self.play(den_tr.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        self.play(den_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(1.0)

        self.remove(diff_dyn)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~23s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · 00-05 Ứng dụng AI Hiện đại", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Autodiff ngược & vi phân ẩn (JAXopt) hiện thực hóa quy tắc dây chuyền.", CYAN, 21),
            ("2. LoRA (W = W₀ + BA) dùng hạng thấp cắt giảm 98.44% số tham số.", GOLD, 22),
            ("3. Diffusion Models khử nhiễu theo trường score ∇ₓ log p_t(x).", MINT, 22),
            ("4. Mọi đột phá AI 2022–2026 đều đứng trên toán nền Chương 00.", PINK, 22),
            ("• Bài học 00-05 Ứng dụng gần đây · Tối ưu hóa cho KHDL.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
