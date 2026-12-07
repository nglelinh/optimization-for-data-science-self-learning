"""Manim 3D-neon reel (>= 3 min): Recent Applications — Differentiable Convex Opt Layers, Theseus & SPO+.
Lesson: 04-09 Applications Recent (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-09 ───────────────────────────────────
# x*(theta) = argmin_{0 <= x <= 1} 0.5*(x - theta)^2 = clip(theta, 0, 1)
def clip01(th):
    return float(np.clip(th, 0.0, 1.0))

assert abs(clip01(0.4) - 0.4) < 1e-9
assert abs(clip01(1.8) - 1.0) < 1e-9
assert abs(clip01(-0.5) - 0.0) < 1e-9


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


class OptCh04Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=409)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-09 · ỨNG DỤNG HIỆN ĐẠI", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Lớp Tối Ưu Lồi Khả Vi", size=45, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("cvxpylayers · Theseus · Khấu Hao & SPO+", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Live Differentiable Projection Layer x*(θ) = clip(θ,0,1)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Vi phân ẩn xuyên qua lớp argmin: x*(θ) = clip(θ, 0, 1)", color=MINT, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · x*(θ) = argmin_{0 ≤ x ≤ 1} ½(x − θ)²:", GOLD, 21),
            ("• Phần trong (0 < θ < 1, vd θ = 0.4): x* = θ  ⇒  dx*/dθ = 1.", MINT, 20),
            ("• Chạm biên (θ > 1, vd θ = 1.8): x* = 1 bị kẹp  ⇒  dx*/dθ = 0.", CORAL, 20),
            ("• Hóa ra lớp tối ưu lồi hoạt động giống hàm kích hoạt ReLU cắt trên!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        # Top sub-plot: parabola 0.5*(x - theta)^2 on [0, 1]; Bottom sub-plot: curve x*(theta)
        def pt_top(x, y):
            return np.array([-0.85 + x * 1.45, 1.35 + y * 0.95, 0.0])

        def pt_bot(th, xstar):
            return np.array([-0.85 + th * 1.45, -1.30 + xstar * 1.25, 0.0])

        # Feasible slab [0, 1] on top
        slab = Rectangle(
            width=1.45, height=1.75,
            fill_color=TEAL, fill_opacity=0.16, stroke_color=TEAL, stroke_width=2.2,
        ).move_to(pt_top(0.5, 0.85))
        ax_top = Line(pt_top(-1.0, 0), pt_top(2.2, 0), color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        t_slab = Text("Miền khả thi [0, 1]", font=SANS, font_size=16, color=TEAL).move_to(pt_top(0.5, 1.85))

        # Bottom curve x*(theta) = clip(theta, 0, 1)
        ax_bot = Line(pt_bot(-1.0, 0), pt_bot(2.2, 0), color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        clip_curve = VMobject(color=CYAN, stroke_width=4.0).set_points_as_corners([
            pt_bot(-1.0, 0.0), pt_bot(0.0, 0.0), pt_bot(1.0, 1.0), pt_bot(2.2, 1.0)
        ])
        t_clip = Text("x*(θ) = clip(θ, 0, 1)", font=SANS, font_size=17, color=CYAN).move_to(pt_bot(1.45, 1.25))
        app1_base = VGroup(slab, ax_top, t_slab, ax_bot, clip_curve, t_clip)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(app1_base), FadeIn(card1), run_time=2.2,
        )

        th_tr = ValueTracker(-0.55)
        xs_par = np.linspace(-0.95, 2.15, 70)

        def make_clip_probe():
            th = th_tr.get_value()
            xs_opt = clip01(th)
            # Parabola shifted to theta, clipped vertically to stay inside top area
            pts_p = [pt_top(x, min(1.65, 0.55 * (x - th) ** 2)) for x in xs_par]
            par = VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts_p)
            d_th = Dot(pt_top(th, 0.0), radius=0.085, color=LAVENDER)
            d_opt = Dot(pt_top(xs_opt, min(1.65, 0.55 * (xs_opt - th) ** 2)), radius=0.11, color=MINT)
            d_bot = Dot(pt_bot(th, xs_opt), radius=0.11, color=MINT if 0.0 < th < 1.0 else CORAL)
            ring_b = Circle(radius=0.20, color=MINT if 0.0 < th < 1.0 else CORAL, stroke_width=2.4).move_to(pt_bot(th, xs_opt))
            grad = 1.0 if 0.0 < th < 1.0 else 0.0
            col = MINT if grad > 0.5 else CORAL
            read = Text(
                f"θ = {th:+.2f}  ·  x*(θ) = {xs_opt:.2f}  ·  dx*/dθ = {grad:.0f}",
                font=SANS, font_size=20, color=col,
            ).scale_to_fit_width(5.15).move_to([0, -2.22, 0])
            return VGroup(par, d_th, d_opt, d_bot, ring_b, read)

        clip_probe = always_redraw(make_clip_probe)
        self.add(clip_probe)
        self.play(th_tr.animate.set_value(0.40), run_time=10.5, rate_func=smooth)
        l_04 = Text("θ=0.4: dx*/dθ=1 ✓", font=SANS, font_size=16, color=MINT).next_to(pt_bot(0.4, 0.4), LEFT, buff=0.14)
        self.play(FadeIn(l_04), run_time=0.8)
        self.wait(3.0)
        self.play(th_tr.animate.set_value(1.80), run_time=11.0, rate_func=smooth)
        l_18 = Text("θ=1.8: dx*/dθ=0", font=SANS, font_size=16, color=CORAL).next_to(pt_bot(1.8, 1.0), DOWN, buff=0.14)
        self.play(FadeIn(l_18), run_time=0.8)
        self.wait(3.0)
        self.play(th_tr.animate.set_value(-0.40), run_time=6.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.65), run_time=5.0, rate_func=smooth)

        self.remove(clip_probe)
        self.play(FadeOut(Group(cap1, card1, app1_base, l_04, l_18)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Forward Solve & Implicit KKT Backward Pass (No Unroll!)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Lan truyền ngược không cần lưu 100 bước lặp GPU!", color=CYAN, size=22, y=4.08)
        card2 = badge_box([
            ("Vi phân ẩn KKT (cvxpylayers 2019 & JAXopt 2022):", GOLD, 21),
            ("• Bước xuôi: giải bài toán lồi lấy nghiệm x*(θ) thỏa F(x*, θ) = 0.", CYAN, 20),
            ("• Bước ngược: giải ĐÚNG 1 hệ tuyến tính −(∇ₓF)⁻¹ ∇_θF.", MINT, 20),
            ("• Bộ nhớ O(1) thay vì khai triển (unroll) hàng trăm vòng lặp!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        # Draw 3 pipeline boxes inside stage
        def make_node(label, sub, y_pos, col):
            box = RoundedRectangle(
                width=4.6, height=1.12, corner_radius=0.18,
                fill_color="#0b242c", fill_opacity=0.94,
                stroke_color=col, stroke_width=2.6,
            ).move_to([0, y_pos, 0])
            t1 = Text(label, font=SANS, font_size=21, color=col).move_to([0, y_pos + 0.19, 0])
            t2 = Text(sub, font=SANS, font_size=16, color=WHITE).move_to([0, y_pos - 0.22, 0])
            return VGroup(box, t1, t2)

        n_nn = make_node("Mạng Nơ-ron (PyTorch / JAX)", "Xuất tham số θ từ dữ liệu", 2.15, LAVENDER)
        n_opt = make_node("Lớp Tối Ưu Lồi x*(θ)", "Giải KKT: F(x*, ν*; θ) = 0", 0.35, CYAN)
        n_loss = make_node("Hàm Mất Mát ℓ(x*(θ))", "Đánh giá quyết định cuối cùng", -1.45, GOLD)
        arr_f1 = Arrow([ -0.9, 1.56, 0], [-0.9, 0.94, 0], buff=0, color=MINT, stroke_width=3.2)
        arr_f2 = Arrow([ -0.9, -0.24, 0], [-0.9, -0.86, 0], buff=0, color=MINT, stroke_width=3.2)
        arr_b1 = Arrow([ 0.9, -0.86, 0], [0.9, -0.24, 0], buff=0, color=CORAL, stroke_width=3.2)
        arr_b2 = Arrow([ 0.9, 0.94, 0], [0.9, 1.56, 0], buff=0, color=CORAL, stroke_width=3.2)
        lbl_fw = Text("Xuôi", font=SANS, font_size=16, color=MINT).move_to([-1.65, 1.25, 0])
        lbl_bw = Text("Vi phân ẩn", font=SANS, font_size=16, color=CORAL).move_to([1.95, 1.25, 0])
        pipe_base = VGroup(n_nn, n_opt, n_loss, arr_f1, arr_f2, arr_b1, arr_b2, lbl_fw, lbl_bw)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(pipe_base), run_time=1.8)

        pulse_tr = ValueTracker(0.0)

        def make_pulse():
            u = pulse_tr.get_value() % 4.0
            if u < 2.0:
                # Forward green pulse from y=2.15 down to -1.45 along x=-0.9
                y = 2.15 - (u / 2.0) * 3.60
                p = np.array([-0.9, y, 0.0])
                col = MINT
                txt = "Lượt xuôi: θ → giải KKT → x*(θ) → ℓ(x*)"
            else:
                # Backward coral pulse from y=-1.45 up to 2.15 along x=+0.9
                y = -1.45 + ((u - 2.0) / 2.0) * 3.60
                p = np.array([0.9, y, 0.0])
                col = CORAL
                txt = "Lượt ngược: −(∇ₓF)⁻¹∇_θF truyền gradient!"
            dot = Dot(p, radius=0.14, color=col)
            ring = Circle(radius=0.28, color=col, stroke_width=2.6).move_to(p)
            read = Text(txt, font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.28, 0])
            return VGroup(dot, ring, read)

        pulse_obj = always_redraw(make_pulse)
        self.add(pulse_obj)
        self.play(pulse_tr.animate.set_value(12.0), run_time=34.5, rate_func=linear)
        self.wait(1.5)

        self.remove(pulse_obj)
        self.play(FadeOut(Group(cap2, card2, pipe_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): SPO+ Convex Surrogate vs Discontinuous Decision Loss
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · SPO+ (2022) & Theseus: Nới lỏng hàm mất mát quyết định", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Dự đoán rồi Tối ưu (Smart Predict-then-Optimize — SPO+):", GOLD, 21),
            ("• Mất mát quyết định thật có dạng bậc thang (đạo hàm = 0 hoặc ∞!).", CORAL, 20),
            ("• SPO+ dùng nới lỏng đối ngẫu tạo chặn trên LỒI khả vi mượt.", MINT, 20),
            ("• Còn với bài toán phi lồi (SLAM/Robot), dùng Theseus (Gauss-Newton).", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt_spo(u, v):
            return np.array([u * 1.15, -1.25 + v * 1.15, 0.0])

        ax_sx = Arrow(pt_spo(-2.2, 0), pt_spo(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_sy = Arrow(pt_spo(0, -0.3), pt_spo(0, 3.4), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        # Step loss: 0 for u < 0, jump to 1.6 for u >= 0
        step_l = VMobject(color=CORAL, stroke_width=4.2).set_points_as_corners([
            pt_spo(-2.1, 0.0), pt_spo(0.0, 0.0), pt_spo(0.0, 1.6), pt_spo(2.1, 1.6)
        ])
        # Convex SPO+ surrogate upper bound: max(0, 1.6 + 1.1*u) smoothed
        us_s = np.linspace(-2.1, 2.1, 120)
        pts_spo = [pt_spo(u, 0.72 * math.log(1.0 + math.exp(1.8 * (u + 0.85)))) for u in us_s]
        spo_curve = VMobject(color=MINT, stroke_width=4.4).set_points_smoothly(pts_spo)
        glow_spo = VMobject(color=MINT, stroke_width=10.0, stroke_opacity=0.16).set_points_smoothly(pts_spo)
        t_step = Text("Mất mát bậc thang (không đạo hàm!)", font=SANS, font_size=16, color=CORAL).move_to(pt_spo(1.1, 1.85))
        t_spo = Text("Hàm thay thế lồi SPO+", font=SANS, font_size=17, color=MINT).move_to(pt_spo(-0.85, 2.85))
        spo_base = VGroup(ax_sx, ax_sy, step_l, glow_spo, spo_curve, t_step, t_spo)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(spo_base), run_time=1.8)

        u_tr = ValueTracker(1.85)

        def make_spo_gd():
            u = u_tr.get_value()
            y_spo = 0.72 * math.log(1.0 + math.exp(1.8 * (u + 0.85)))
            y_step = 1.6 if u >= 0.0 else 0.0
            p_s = pt_spo(u, y_spo)
            p_st = pt_spo(u, y_step)
            gap = Line(p_st, p_s, color=GOLD, stroke_width=3.6)
            d1 = Dot(p_s, radius=0.11, color=MINT)
            d2 = Dot(p_st, radius=0.09, color=CORAL)
            read = Text(
                f"Sai số dự đoán u={u:+.2f} · SPO+={y_spo:.2f} ≥ L_thật={y_step:.2f}",
                font=SANS, font_size=19, color=MINT,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(gap, d1, d2, read)

        spo_probe = always_redraw(make_spo_gd)
        self.add(spo_probe)
        self.play(u_tr.animate.set_value(-1.65), run_time=14.5, rate_func=smooth)
        self.wait(3.0)
        self.play(u_tr.animate.set_value(1.40), run_time=9.0, rate_func=smooth)
        self.play(u_tr.animate.set_value(-1.40), run_time=9.5, rate_func=smooth)
        self.wait(1.0)

        self.remove(spo_probe)
        self.play(FadeOut(Group(cap3, card3, spo_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon Amortized Optimization Manifold (x*(θ) Surface)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Hình học 3D: Ánh xạ nghiệm x*(θ) & Tối ưu khấu hao", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Tối ưu hóa khấu hao (Amortized Optimization — Amos 2023):", GOLD, 21),
            ("• Thay vì giải lại từ đầu cho hàng triệu tham số θ₁, θ₂ khác nhau...", WHITE, 20),
            ("• Mạng nơ-ron học trực tiếp bề mặt nghiệm x̂(θ) ≈ x*(θ)!", CYAN, 20),
            ("• Sai số luôn được kiểm chứng bằng phần dư KKT ‖F(x̂, θ)‖.", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # 3D smooth clamped manifold z = clip(0.5*(u+v), -0.9, 0.9)
        grid_u = np.linspace(-1.7, 1.7, 24)
        slices_u = [
            np.column_stack([grid_u, np.full_like(grid_u, v0), np.clip(0.55 * (grid_u + v0), -0.95, 0.95)])
            for v0 in (-1.4, -0.7, 0.0, 0.7, 1.4)
        ]
        slices_v = [
            np.column_stack([np.full_like(grid_u, u0), grid_u, np.clip(0.55 * (u0 + grid_u), -0.95, 0.95)])
            for u0 in (-1.4, -0.7, 0.0, 0.7, 1.4)
        ]
        az_tr = ValueTracker(0.5)

        def make_3d_manifold():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for arr in slices_u:
                rot = arr @ R.T
                pts = [np.array([p[0] * 1.05, 0.35 + p[1] * 1.05, 0.0]) for p in rot]
                g.add(VMobject(color=CYAN, stroke_width=3.2, stroke_opacity=0.88).set_points_smoothly(pts))
            for arr in slices_v:
                rot = arr @ R.T
                pts = [np.array([p[0] * 1.05, 0.35 + p[1] * 1.05, 0.0]) for p in rot]
                g.add(VMobject(color=LAVENDER, stroke_width=2.8, stroke_opacity=0.75).set_points_smoothly(pts))
            # Moving optimal dot on the manifold
            s_val = math.sin(az) * 1.2
            p_dot = np.array([s_val, 0.3, float(np.clip(0.55 * (s_val + 0.3), -0.95, 0.95))]) @ R.T
            dp2 = np.array([p_dot[0] * 1.05, 0.35 + p_dot[1] * 1.05, 0.0])
            g.add(Dot(dp2, radius=0.13, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.5).move_to(dp2))
            return g

        m3d_obj = always_redraw(make_3d_manifold)
        self.add(m3d_obj)
        self.play(az_tr.animate.set_value(0.5 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.2)
        self.remove(m3d_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Khuôn mẫu 3 bước Tối ưu Khả vi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Bước 1 (Bài toán trong):  x*(θ) ∈ argmin_{x ∈ C(θ)} f(x; θ)", CYAN, 21),
            ("• Bước 2 (Hệ KKT ẩn):       F(x*, ν*; θ) = 0  (điều kiện dừng)", GOLD, 21),
            ("• Bước 3 (Vi phân ẩn):      ∂x*/∂θ = −(∇ₓF)⁻¹ ∇_θF  (O(1) bộ nhớ)", MINT, 20),
            ("• Hệ sinh thái:  cvxpylayers · JAXopt · Theseus · Amortized · SPO+", LAVENDER, 19),
            ("• Bài học 04-09 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
