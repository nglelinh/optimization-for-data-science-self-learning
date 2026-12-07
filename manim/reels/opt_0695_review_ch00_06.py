"""Manim 3D-neon reel (>= 3 min): Chapter 06-10 Comprehensive Review Ch00-06.
Lesson: 06-10 Unified 7-chapter anatomy on Ridge Regression min 0.5||Xw-y||^2 + 0.5||w||^2.
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-10 ──────────────────────────────
# X = diag(1, 2), y = (2, 5)^T
# f(w) = 0.5*||Xw - y||^2 + 0.5*||w||^2
# H = X^T X + I = diag(2, 5) -> m = 2, L = 5, kappa = 2.5
m_r, L_r = 2.0, 5.0
kappa_r = L_r / m_r  # 2.5
assert abs(kappa_r - 2.5) < 1e-12

# grad f(w*) = diag(2, 5)w* - X^T y = (2w1 - 2, 5w2 - 10) = 0 -> w* = (1, 2)^T
w_star = np.array([1.0, 2.0])
t_r = 1.0 / L_r       # 0.2
rho_r = 1.0 - m_r / L_r  # 0.6
assert abs(t_r - 0.2) < 1e-12
assert abs(rho_r - 0.6) < 1e-12
assert 0.6 ** 14 < 1e-3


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


class OptReviewCh0006(Scene):
    def construct(self):
        stars = make_starfield(90, seed=695)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-10", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ôn Tập Tổng Hợp Ch 00–06", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Bốn Cầu Nối Xuyên Suốt Từ Đại Số Đến GD", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt(w1, w2):
            # w1 in [-0.4, 2.4] -> [-2.1, 2.1], w2 in [-0.3, 3.3] -> [-1.45, 2.25]
            px = -2.1 + (w1 + 0.4) / 2.8 * 4.2
            py = -1.45 + (w2 + 0.3) / 3.6 * 3.7
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt(-0.4, 0), pt(2.45, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt(0, -0.3), pt(0, 3.35), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        d_opt = Dot(pt(1.0, 2.0), radius=0.105, color=GOLD)
        l_opt = Text("w*=(1,2)", font=SANS, font_size=16, color=GOLD).next_to(d_opt, RIGHT, buff=0.08)
        th_e = np.linspace(0, 2 * math.pi, 64)
        ell_grp = VGroup()
        for c in (0.6, 1.5, 3.0):
            rx = math.sqrt(2 * c / 2.0)
            ry = math.sqrt(2 * c / 5.0)
            pts = [pt(1.0 + rx * math.cos(t), 2.0 + ry * math.sin(t)) for t in th_e]
            ell_grp.add(VMobject(color=TEAL, stroke_width=2.2, stroke_opacity=0.55).set_points_smoothly(pts))
        base_2d = VGroup(ax_x, ax_y, ell_grp, d_opt, l_opt)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Cầu nối Ch 00–03 — Hessian H = diag(2, 5) & Tính lồi mạnh
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Cầu nối Ch 00–03 · H = XᵀX + I = diag(2, 5) ⇒ m = 2, L = 5", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Giải phẫu bài toán Ridge:  f(w) = ½‖Xw − y‖₂² + ½‖w‖₂²:", GOLD, 20),
            ("• X = diag(1, 2), y = (2, 5)ᵀ  ⇒  H = ∇²f(w) = diag(2, 5) ≻ 0.", WHITE, 20),
            ("• Ch 00 (Trị riêng) → Ch 02 (Nón S₊ⁿ) → Ch 03 (Hàm lồi mạnh m=2, L=5).", CYAN, 20),
            ("• Độ cong dương ở mọi hướng bảo đảm cực tiểu toàn cục duy nhất!", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_2d), FadeIn(card1), run_time=2.2,
        )

        ang_tr = ValueTracker(0.0)

        def make_hessian_sweep():
            av = ang_tr.get_value()
            u1, u2 = math.cos(av), math.sin(av)
            curv = 2.0 * u1 * u1 + 5.0 * u2 * u2
            p_end = pt(1.0 + 0.9 * u1, 2.0 + 0.9 * u2)
            ray = Arrow(pt(1.0, 2.0), p_end, buff=0, color=CYAN, stroke_width=3.8)
            dot = Dot(p_end, radius=0.085, color=GOLD)
            read = fit_readout(f"Hướng u=({u1:+.2f},{u2:+.2f})  ·  Độ cong uᵀHu = {curv:.2f} ∈ [2.0, 5.0]", CYAN)
            return VGroup(ray, dot, read)

        hs_obj = always_redraw(make_hessian_sweep)
        self.add(hs_obj)
        self.play(ang_tr.animate.set_value(2 * math.pi), run_time=18.0, rate_func=linear)
        self.play(ang_tr.animate.set_value(4 * math.pi), run_time=14.6, rate_func=smooth)
        self.wait(1.0)
        self.remove(hs_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Cầu nối Ch 04–05 — Điều kiện tối ưu ∇f(w*) = 0 & QP
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Cầu nối Ch 04–05 · ∇f(w*) = (2w₁−2, 5w₂−10) = 0 ⇒ w* = (1, 2)", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Từ Điều kiện tối ưu (Ch 04) sang Bài toán chuẩn (Ch 05):", GOLD, 20),
            ("• Ch 04:  ∇f(w*) = 0  ⇔  (2w₁* − 2, 5w₂* − 10) = (0, 0)  ⇒  w* = (1, 2).", CYAN, 20),
            ("• Ch 05:  Đây là một QP không ràng buộc & ước lượng MAP Gaussian.", MINT, 20),
            ("• Vector −∇f(w) luôn hướng vào tâm thung lũng lồi toàn cục.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        probe_tr = ValueTracker(0.0)

        def make_grad_probe():
            pv = probe_tr.get_value()
            w1 = 1.0 + 1.05 * math.cos(pv)
            w2 = 2.0 + 1.05 * math.sin(pv)
            g1 = 2.0 * w1 - 2.0
            g2 = 5.0 * w2 - 10.0
            gn = math.hypot(g1, g2)
            sc = 0.22
            p0 = pt(w1, w2)
            p1 = pt(w1 - sc * g1, w2 - sc * g2)
            arr = Arrow(p0, p1, buff=0, color=MINT, stroke_width=3.8)
            dp = Dot(p0, radius=0.09, color=CORAL)
            read = fit_readout(f"w=({w1:.2f},{w2:.2f})  ·  ‖∇f(w)‖₂ = {gn:.2f}  ·  −∇f hướng về w*", GOLD)
            return VGroup(arr, dp, read)

        gp_obj = always_redraw(make_grad_probe)
        self.add(gp_obj)
        self.play(probe_tr.animate.set_value(2 * math.pi), run_time=20.0, rate_func=linear)
        self.play(probe_tr.animate.set_value(3.2 * math.pi), run_time=15.6, rate_func=smooth)
        self.wait(3.0)
        self.remove(gp_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Cầu nối Ch 06 — GD với t = 1/L = 0.2, co 0.6 mỗi bước
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Cầu nối Ch 06 · GD bước t = 0.2, κ = 2.5 ⇒ co 0.6ᵏ (14 bước giảm 1000×)", color=MINT, size=21, y=4.08)
        card3 = badge_box([
            ("Vận hành thuật toán Gradient Descent trên chính bài toán này:", GOLD, 20),
            ("• Bước an toàn:  t = 1/L = 0.2,   chỉ số điều kiện κ = 5/2 = 2.5.", CYAN, 20),
            ("• Hệ số co mỗi bước:  1 − m/L = 1 − 2/5 = 0.6.", MINT, 20),
            ("• Chỉ sau 14 vòng lặp:  0.6¹⁴ ≈ 0.00078  (sai số giảm > 1.000 lần!).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        w_traj = [np.array([0.0, 0.0])]
        w_c = np.array([0.0, 0.0])
        for _ in range(14):
            g = np.array([2.0 * w_c[0] - 2.0, 5.0 * w_c[1] - 10.0])
            w_c = w_c - 0.2 * g
            w_traj.append(w_c.copy())

        k_tr = ValueTracker(0.0)

        def make_gd_14():
            kv = k_tr.get_value()
            ki = min(13, int(kv))
            frac = kv - ki
            cur = w_traj[ki] * (1.0 - frac) + w_traj[ki + 1] * frac
            pts = [pt(p[0], p[1]) for p in w_traj[:ki + 1]] + [pt(cur[0], cur[1])]
            path = VMobject(color=GOLD, stroke_width=3.8).set_points_as_corners(pts)
            dot = Dot(pts[-1], radius=0.095, color=MINT)
            err = 0.5 * ((cur[0] - 1.0) ** 2 * 2.0 + (cur[1] - 2.0) ** 2 * 5.0)
            read = fit_readout(f"Bước k = {kv:.1f}/14  ·  w=({cur[0]:.3f}, {cur[1]:.3f})  ·  f−f* = {err:.5f}", MINT)
            return VGroup(path, dot, read)

        gd_obj = always_redraw(make_gd_14)
        self.add(gd_obj)
        self.play(k_tr.animate.set_value(14.0), run_time=20.0, rate_func=linear)
        self.wait(4.0)
        self.play(k_tr.animate.set_value(3.0), run_time=6.5, rate_func=smooth)
        self.play(k_tr.animate.set_value(14.0), run_time=8.1, rate_func=smooth)
        self.wait(1.0)
        self.remove(gd_obj)
        self.play(FadeOut(Group(cap3, card3, base_2d)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Chảo parabol Ridge & Vòng xoắn 7 chương
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bức tranh 3D · Mọi định lý Chương 06 đều mọc rễ từ Ch 00–05", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Chuỗi logic thống nhất 7 chương đầu:", GOLD, 20),
            ("• Ch 00 (Đại số/Giải tích) → Ch 01 (Bài toán) → Ch 02–03 (Tập & Hàm lồi).", CYAN, 20),
            ("• Ch 04 (Điều kiện tối ưu) → Ch 05 (LP/QP/SOCP/SDP) → Ch 06 (Thuật toán).", MINT, 20),
            ("• Sẵn sàng bước sang Chương 07: Thế giới Tối ưu hóa Không khả vi!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        rings_3d = [
            np.column_stack([r * np.cos(th_c), r * np.sin(th_c) * 0.65, np.full_like(th_c, 0.45 * r * r - 0.8)])
            for r in (0.55, 1.05, 1.55)
        ]

        def make_3d_unity():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.02, azim=az)
            g = VGroup()
            for pts3, col in zip(rings_3d, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.82).set_points_smoothly(pts2))
            t_sp = np.linspace(0, 3.2 * math.pi, 40)
            r_sp = 1.45 * (1.0 - t_sp / (3.4 * math.pi))
            sp3 = np.column_stack([r_sp * np.cos(t_sp), r_sp * np.sin(t_sp) * 0.65, 0.45 * r_sp ** 2 - 0.8])
            sp_rot = sp3 @ R.T
            sp2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in sp_rot]
            g.add(VMobject(color=GOLD, stroke_width=3.8).set_points_smoothly(sp2))
            g.add(Dot(sp2[-1], radius=0.10, color=GOLD))
            return g

        un_obj = always_redraw(make_3d_unity)
        self.add(un_obj)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(un_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Bốn Cầu nối Vàng
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bốn Cầu Nối Ch 00–06", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Cầu nối 1 (00→02→03):  H ≻ 0 định nghĩa nón S₊ⁿ và hàm lồi bậc hai.", GOLD, 20),
            ("• Cầu nối 2 (02–03→04):  Lồi ⇒ cực tiểu địa phương = toàn cục (∇f=0).", CYAN, 20),
            ("• Cầu nối 3 (04→05):  Biến đổi tương đương dựng LP⊂QP⊂QCQP⊂SOCP⊂SDP.", MINT, 20),
            ("• Cầu nối 4 (03→06):  L và m quyết định trọn tốc độ GD, Momentum, SGD.", LAVENDER, 20),
            ("• Bài học 06-10 · Ôn tập Tổng hợp Nền tảng Tối ưu hóa Lồi.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
