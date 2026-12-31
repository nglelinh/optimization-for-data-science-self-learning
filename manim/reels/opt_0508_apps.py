"""Manim 3D-neon reel (>= 3 min): Modern Applications (Clarabel, DRO, ReLU SDP, LISTA).
Lesson: 05-08 Ung Dung Hien Dai (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 05-08 ───────────────────────────────────
# ReLU y = max(0, z) on z in [-1, 2]:
# 3 exact conditions: y >= 0, y >= z, y(y - z) = 0
# Gram matrix P = [[1, z, y], [z, Z, W], [y, W, Y]] >= 0
# Linear equalities/inequalities: Y - W = 0, Z - z - 2 <= 0
# LP upper bound at z in [-1, 2]: y <= (2/3)*(z + 1)
assert abs((2.0 / 3.0) * (-1.0 + 1.0) - 0.0) < 1e-12
assert abs((2.0 / 3.0) * (2.0 + 1.0) - 2.0) < 1e-12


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


def clear_vgroup(grp):
    for m in list(grp.submobjects):
        for sub in m.family_members_with_points():
            sub.points = np.zeros((0, 3))
        grp.remove(m)


class OptCh05Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=508)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · ỨNG DỤNG HIỆN ĐẠI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tối Ưu Nón Trong AI & Tài Chính", size=41, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Clarabel · Markowitz DRO · Xác Minh ReLU SDP · LISTA", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~45s): Clarabel (2024) — Homogeneous Self-Dual Conic IPM
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Clarabel (2024):  Bộ giải Tích Đề-các Đa Nón", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Clarabel (Goulart & Chen, 2024 — mặc định mới của CVXPY):", GOLD, 20),
            ("• Giải trực tiếp min ½xᵀPx + qᵀx  s.t.  Ax + s = b,  s ∈ K.", CYAN, 19),
            ("• Tích Đề-các: K = ℝ₊ⁿ × Q × S₊ × K_exp × K_pow (không cần tách QP!).", MINT, 19),
            ("• Nhúng tự đối ngẫu đồng nhất hội tụ chỉ sau ~14 bước IPM ✓.", WHITE, 19),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        # 5 cone badges at top of stage feeding into Clarabel hub & log-residual chart below
        cone_specs = [("ℝ₊", TEAL), ("Q", CYAN), ("S₊", LAVENDER), ("K_exp", GOLD), ("K_pow", PINK)]
        cone_pills = VGroup()
        for idx, (cname, ccol) in enumerate(cone_specs):
            cx = -2.0 + idx * 1.0
            box = RoundedRectangle(width=0.86, height=0.52, corner_radius=0.12, fill_color="#0d222c", fill_opacity=0.95, stroke_color=ccol, stroke_width=2.0).move_to([cx, 2.25, 0])
            txt = Text(cname, font=SANS, font_size=16, color=ccol).move_to([cx, 2.25, 0])
            cone_pills.add(VGroup(box, txt))

        hub = RoundedRectangle(width=3.6, height=0.62, corner_radius=0.16, fill_color="#111a2e", fill_opacity=0.95, stroke_color=GOLD, stroke_width=2.2).move_to([0, 1.15, 0])
        hub_txt = Text("Clarabel IPM (Tự đối ngẫu)", font=SANS, font_size=18, color=GOLD).move_to([0, 1.15, 0])
        wires = VGroup(*[Line([(-2.0 + i * 1.0), 1.99, 0], [(-1.0 + i * 0.5), 1.46, 0], color=cone_specs[i][1], stroke_width=2.0) for i in range(5)])

        # Log residual axes in bottom half of stage: iter k in [0, 14] -> x in [-2.2, 2.2], log10(res) in [-9, 1] -> y in [-1.55, 0.55]
        ax_k = Arrow([-2.3, -1.55, 0], [2.4, -1.55, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax_r = Arrow([-2.2, -1.65, 0], [-2.2, 0.65, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        lbl_k = Text("Bước lặp k", font=SANS, font_size=15, color=WHITE).move_to([1.85, -1.80, 0])
        lbl_r = Text("log₁₀(sai số)", font=SANS, font_size=15, color=WHITE).move_to([-1.25, 0.55, 0])
        tol_line = DashedLine([-2.2, -1.34, 0], [2.25, -1.34, 0], color=MINT, stroke_width=1.8, dash_length=0.1)
        tol_lbl = Text("10⁻⁸ ✓", font=SANS, font_size=14, color=MINT).move_to([2.0, -1.18, 0])

        act1_bg = VGroup(cone_pills, wires, hub, hub_txt, ax_k, ax_r, lbl_k, lbl_r, tol_line, tol_lbl)
        self.play(FadeIn(act1_bg), run_time=2.5)

        iter_tr = ValueTracker(0.0)
        ipm_grp = VGroup()

        def log_res(k):
            # Smooth superlinear IPM convergence from 10^0.5 down to 10^-8.5
            return 0.5 - 0.64 * k - 0.005 * k * k

        def ipm_pt(k, lr):
            px = -2.2 + (k / 14.0) * 4.4
            py = -1.55 + ((lr + 9.0) / 10.0) * 2.1
            return np.array([px, py, 0.0])

        def redraw_ipm():
            clear_vgroup(ipm_grp)
            kv = iter_tr.get_value()
            ks = np.linspace(0.0, max(0.05, kv), max(2, int(kv * 4) + 2))
            pts = [ipm_pt(k, log_res(k)) for k in ks]
            ipm_grp.add(VMobject(color=CYAN, stroke_width=3.6).set_points_as_corners(pts))
            cur_lr = log_res(kv)
            cur_p = ipm_pt(kv, cur_lr)
            ipm_grp.add(Dot(cur_p, radius=0.10, color=GOLD))
            # Pulse active cone pill
            active_i = int(kv * 1.5) % 5
            cx = -2.0 + active_i * 1.0
            ipm_grp.add(RoundedRectangle(width=0.92, height=0.58, corner_radius=0.14, stroke_color=WHITE, stroke_width=2.5).move_to([cx, 2.25, 0]))
            st = "HỘI TỤ CHÍNH XÁC ✓" if cur_lr <= -8.0 else "ĐANG GIẢI IPM"
            col = MINT if cur_lr <= -8.0 else GOLD
            ipm_grp.add(fit_readout(f"k = {kv:.1f} · Sai số ≈ 10^({cur_lr:.1f}) · {st}", col, y=-2.22, sz=18))

        ipm_grp.add_updater(lambda m: redraw_ipm())
        self.add(ipm_grp)
        self.play(iter_tr.animate.set_value(14.0), run_time=35.0, rate_func=smooth)
        self.wait(4.0)
        ipm_grp.clear_updaters()
        clear_vgroup(ipm_grp)
        self.remove(ipm_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~45s): Markowitz QP + Transaction Costs & Wasserstein DRO
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Tài chính:  Markowitz QP + Chi phí & Wasserstein DRO", color=LAVENDER, size=22, y=4.08)
        card2 = badge_box([
            ("Tối ưu danh mục thực tế (cvxportfolio & DRO):", GOLD, 20),
            ("• Markowitz QP: min xᵀΣx − γ·rᵀx  (đường biên hiệu quả lam).", CYAN, 19),
            ("• Phí giao dịch ℓ₁ + tác động SOCP ‖w − w₀‖₂^(3/2): tạo vùng không giao dịch.", GOLD, 19),
            ("• Wasserstein DRO (bán kính ε): bảo vệ danh mục khi phân phối dịch chuyển ✓.", PINK, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(
            FadeOut(act1_bg),
            Transform(cap1, cap2), Transform(card1, card2),
            run_time=2.0,
        )

        # Risk-Return plane: sigma in [0.05, 0.35] -> x in [-2.1, 2.2], ret in [0.04, 0.16] -> y in [-1.5, 2.1]
        def rr_pt(sig, ret):
            px = -2.1 + ((sig - 0.05) / 0.30) * 4.3
            py = -1.5 + ((ret - 0.04) / 0.12) * 3.6
            return np.array([px, py, 0.0])

        ax_s = Arrow([-2.2, -1.55, 0], [2.4, -1.55, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax_ret = Arrow([-2.15, -1.65, 0], [-2.15, 2.35, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        lbl_s = Text("Rủi ro σ", font=SANS, font_size=16, color=WHITE).move_to([1.9, -1.80, 0])
        lbl_ret = Text("Lợi nhuận r", font=SANS, font_size=16, color=WHITE).move_to([-1.25, 2.25, 0])

        # Frontier: sig(r) = sqrt(0.015 + 12*(r - 0.075)^2)
        rs = np.linspace(0.075, 0.155, 50)
        qp_pts = [rr_pt(math.sqrt(0.012 + 16.0 * (r - 0.075) ** 2), r) for r in rs]
        qp_curve = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly(qp_pts)
        w0_dot = Dot(rr_pt(0.16, 0.095), radius=0.11, color=GOLD)
        w0_lbl = Text("w₀ (hiện tại)", font=SANS, font_size=15, color=GOLD).next_to(w0_dot, RIGHT, buff=0.08)

        act2_bg = VGroup(ax_s, ax_ret, lbl_s, lbl_ret, qp_curve, w0_dot, w0_lbl)
        self.play(FadeIn(act2_bg), run_time=2.5)

        eps_tr = ValueTracker(0.0)
        dro_grp = VGroup()

        def redraw_dro():
            clear_vgroup(dro_grp)
            eps = eps_tr.get_value()  # 0 .. 1
            # DRO shifts return down by eps * 0.022 and widens risk slightly
            dro_pts = [rr_pt(math.sqrt(0.012 + 16.0 * (r - 0.075) ** 2) + 0.028 * eps, r - 0.020 * eps) for r in rs]
            dro_grp.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(dro_pts))
            # Optimal portfolio dot moving from QP frontier toward conservative DRO frontier
            r_sel = 0.132 - 0.022 * eps
            s_sel = math.sqrt(0.012 + 16.0 * (0.132 - 0.075) ** 2) + 0.028 * eps
            p_sel = rr_pt(s_sel, r_sel)
            # Wasserstein uncertainty halo around selected portfolio
            if eps > 0.03:
                dro_grp.add(Circle(radius=0.15 + 0.55 * eps, color=PINK, fill_color=PINK, fill_opacity=0.16, stroke_width=2.0).move_to(p_sel))
            dro_grp.add(Dot(p_sel, radius=0.11, color=MINT))
            dro_grp.add(DashedLine(rr_pt(0.16, 0.095), p_sel, color=GOLD, stroke_width=2.0))
            dro_grp.add(fit_readout(f"Bán kính Wasserstein ε = {eps*0.05:.3f} · r_bảo_toàn = {r_sel*100:.1f}%", PINK if eps > 0.3 else CYAN, y=-2.22, sz=18))

        dro_grp.add_updater(lambda m: redraw_dro())
        self.add(dro_grp)
        self.play(eps_tr.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(2.5)
        self.play(eps_tr.animate.set_value(0.5), run_time=14.0, rate_func=smooth)
        self.wait(3.0)
        dro_grp.clear_updaters()
        clear_vgroup(dro_grp)
        self.remove(dro_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~48s): Worked Example — ReLU Verification via SDP
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Ví dụ:  Xác minh ReLU y = max(0, z) bằng SDP", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Nới lỏng Gram SDP cho ReLU trên miền z ∈ [−1, 2]:", GOLD, 20),
            ("• Điều kiện chính xác: y ≥ 0,  y ≥ z,  và y(y − z) = 0.", CYAN, 19),
            ("• Ma trận Gram P = [[1, z, y], [z, Z, W], [y, W, Y]] ≽ 0, Y − W = 0.", MINT, 19),
            ("• Độ chặt vượt trội tam giác LP → MNIST bền vững 0% → 82% (AAAI 2022) ✓.", PINK, 19),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeOut(act2_bg),
            Transform(cap1, cap3), Transform(card1, card3),
            run_time=2.0,
        )

        # Plot z in [-1.2, 2.2] -> x in [-2.0, 2.2], y in [-0.3, 2.3] -> py in [-1.2, 2.0]
        def rz_pt(zv, yv):
            px = -2.0 + ((zv + 1.2) / 3.4) * 4.2
            py = -1.2 + ((yv + 0.3) / 2.6) * 3.2
            return np.array([px, py, 0.0])

        z_ax = Arrow(rz_pt(-1.3, 0), rz_pt(2.3, 0), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        y_ax = Arrow(rz_pt(0, -0.35), rz_pt(0, 2.35), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        # LP Triangle: (-1, 0), (0, 0), (2, 2)
        lp_tri = Polygon(rz_pt(-1, 0), rz_pt(0, 0), rz_pt(2, 2), fill_color=CORAL, fill_opacity=0.22, stroke_color=CORAL, stroke_width=2.4)
        lp_lbl = Text("Miền nới lỏng LP (lỏng)", font=SANS, font_size=15, color=CORAL).move_to(rz_pt(0.15, 1.45))
        # Exact ReLU curve
        relu_line = VMobject(color=CYAN, stroke_width=4.5).set_points_as_corners([rz_pt(-1, 0), rz_pt(0, 0), rz_pt(2, 2)])
        relu_lbl = Text("y = max(0, z)", font=SANS, font_size=16, color=CYAN).move_to(rz_pt(1.5, 0.55))

        act3_bg = VGroup(z_ax, y_ax, lp_tri, lp_lbl, relu_line, relu_lbl)
        self.play(FadeIn(act3_bg), run_time=2.5)

        # Animate SDP tightening factor sdp_t from 0 (LP triangle) to 1 (tight SDP envelope hugging ReLU)
        sdp_t = ValueTracker(0.0)
        sdp_grp = VGroup()

        def redraw_sdp():
            clear_vgroup(sdp_grp)
            t = sdp_t.get_value()
            # Envelope upper curve shrinks from LP line (2/3)(z+1) toward ReLU max(0, z)
            zs = np.linspace(-1.0, 2.0, 45)
            up_pts = []
            for zv in zs:
                y_lp = (2.0 / 3.0) * (zv + 1.0)
                y_ex = max(0.0, zv)
                # SDP keeps a small curvature gap near 0 while hugging tightly
                y_cur = y_lp * (1.0 - 0.86 * t) + y_ex * (0.86 * t)
                up_pts.append(rz_pt(zv, y_cur))
            low_pts = [rz_pt(zv, max(0.0, zv)) for zv in reversed(zs)]
            sdp_grp.add(Polygon(*(up_pts + low_pts), fill_color=MINT, fill_opacity=0.28, stroke_color=MINT, stroke_width=2.8))
            # Gram matrix badge top-left
            gram_txt = Text(f"P ≽ 0 · Y = W · Độ chặt: {int(30 + 68*t)}%", font=SANS, font_size=17, color=MINT if t > 0.7 else GOLD).move_to([-0.2, 2.35, 0])
            sdp_grp.add(gram_txt)
            rob = int(82 * t)
            sdp_grp.add(fit_readout(f"Nới lỏng SDP: y(y−z)=0  →  Độ bền vững MNIST = {rob}% ✓", MINT if t > 0.7 else GOLD, y=-2.22, sz=18))

        sdp_grp.add_updater(lambda m: redraw_sdp())
        self.add(sdp_grp)
        self.play(sdp_t.animate.set_value(1.0), run_time=26.0, rate_func=smooth)
        self.wait(4.0)
        # Sweep z point along ReLU to verify y(y-z)=0
        z_dot_tr = ValueTracker(-1.0)
        z_grp = VGroup()

        def redraw_zdot():
            clear_vgroup(z_grp)
            zv = z_dot_tr.get_value()
            yv = max(0.0, zv)
            z_grp.add(Dot(rz_pt(zv, yv), radius=0.11, color=GOLD))
            z_grp.add(fit_readout(f"z = {zv:+.2f}, y = {yv:.2f}  →  y(y−z) = {yv*(yv-zv):.3f} ✓", CYAN, y=-1.85, sz=17))

        z_grp.add_updater(lambda m: redraw_zdot())
        self.add(z_grp)
        self.play(z_dot_tr.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        z_grp.clear_updaters()
        clear_vgroup(z_grp)
        self.remove(z_grp)
        sdp_grp.clear_updaters()
        clear_vgroup(sdp_grp)
        self.remove(sdp_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Algorithm Unrolling (ISTA vs Learned ISTA)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Algorithm Unrolling:  ISTA cổ điển vs. Learned ISTA", color=MINT, size=22, y=4.08)
        card4 = badge_box([
            ("Kết nối Tối ưu hóa Lồi và Deep Learning (Monga et al., 2021):", GOLD, 20),
            ("• ISTA: x⁽ᵏ⁺¹⁾ = S_λ(x⁽ᵏ⁾ − αAᵀ(Ax⁽ᵏ⁾ − b)) cần hàng chục vòng lặp.", CORAL, 19),
            ("• LISTA: mở cuộn K = 6 bước thành 6 tầng mạng học ma trận W₁, W₂.", CYAN, 19),
            ("• Đạt độ chính xác nghiệm Lasso chỉ sau 6 tầng suy luận ✓.", MINT, 19),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeOut(act3_bg),
            Transform(cap1, cap4), Transform(card1, card4),
            run_time=2.0,
        )

        # Unrolled network diagram on top + convergence comparison below
        layers = VGroup()
        for k in range(6):
            lx = -2.0 + k * 0.8
            lbox = RoundedRectangle(width=0.58, height=0.82, corner_radius=0.10, fill_color="#0e222a", fill_opacity=0.95, stroke_color=CYAN, stroke_width=2.0).move_to([lx, 1.55, 0])
            ltxt = Text(f"T{k+1}", font=SANS, font_size=16, color=WHITE).move_to([lx, 1.55, 0])
            layers.add(VGroup(lbox, ltxt))
            if k < 5:
                layers.add(Arrow([lx + 0.30, 1.55, 0], [lx + 0.50, 1.55, 0], buff=0, color=GOLD, stroke_width=2.0, tip_length=0.10))

        ax_u1 = Arrow([-2.2, -1.45, 0], [2.3, -1.45, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax_u2 = Arrow([-2.15, -1.55, 0], [-2.15, 0.55, 0], buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        lbl_u = Text("Sai số ‖x⁽ᵏ⁾ − x*‖₂ theo số tầng k = 0..6", font=SANS, font_size=16, color=WHITE).move_to([0.1, 0.55, 0])
        act4_bg = VGroup(layers, ax_u1, ax_u2, lbl_u)
        self.play(FadeIn(act4_bg), run_time=2.2)

        k_tr = ValueTracker(0.0)
        unroll_grp = VGroup()

        def u_pt(k, err):
            return np.array([-2.15 + (k / 6.0) * 4.2, -1.45 + err * 1.75, 0.0])

        def redraw_unroll():
            clear_vgroup(unroll_grp)
            kv = k_tr.get_value()
            ks = np.linspace(0.0, max(0.05, kv), max(2, int(kv * 8) + 2))
            ista_pts = [u_pt(k, math.exp(-0.22 * k)) for k in ks]
            lista_pts = [u_pt(k, math.exp(-0.85 * k)) for k in ks]
            unroll_grp.add(VMobject(color=CORAL, stroke_width=3.2).set_points_as_corners(ista_pts))
            unroll_grp.add(VMobject(color=MINT, stroke_width=3.8).set_points_as_corners(lista_pts))
            e_ista = math.exp(-0.22 * kv)
            e_lista = math.exp(-0.85 * kv)
            unroll_grp.add(Dot(u_pt(kv, e_ista), radius=0.09, color=CORAL))
            unroll_grp.add(Dot(u_pt(kv, e_lista), radius=0.10, color=MINT))
            # Highlight current layer
            li = min(5, int(kv))
            unroll_grp.add(RoundedRectangle(width=0.66, height=0.90, corner_radius=0.12, stroke_color=GOLD, stroke_width=2.8).move_to([-2.0 + li * 0.8, 1.55, 0]))
            unroll_grp.add(fit_readout(f"Tầng k={kv:.1f}:  ISTA={e_ista:.2f}  vs.  LISTA={e_lista:.3f} ✓", MINT if kv > 4.5 else CYAN, y=-2.22, sz=18))

        unroll_grp.add_updater(lambda m: redraw_unroll())
        self.add(unroll_grp)
        self.play(k_tr.animate.set_value(6.0), run_time=32.5, rate_func=smooth)
        self.wait(3.5)
        unroll_grp.clear_updaters()
        clear_vgroup(unroll_grp)
        self.remove(unroll_grp)

        # ══════════════════════════════════════════════════════════════════
        # SUMMARY (~10s): Formulas & Key Takeaways at the End
        # ══════════════════════════════════════════════════════════════════
        self.play(FadeOut(act4_bg), FadeOut(stage), FadeOut(cap1), FadeOut(card1), run_time=1.4)

        sum_cap = view_caption("Tóm tắt cốt lõi · Sức mạnh của Quy hoạch Nón hiện đại", color=GOLD, size=24, y=3.75)
        sum_box = badge_box([
            ("1. Clarabel (2024):  min ½xᵀPx + qᵀx  s.t.  Ax + s = b,  s ∈ ℝ₊ × Q × S₊ × K_exp.", CYAN, 19),
            ("2. Tài chính DRO:  Markowitz QP + chi phí ℓ₁/SOCP + cầu Wasserstein ε.", PINK, 19),
            ("3. Xác minh AI (ReLU SDP):  P = [[1,z,y],[z,Z,W],[y,W,Y]] ≽ 0, Y = W.", MINT, 19),
            ("4. Algorithm Unrolling (LISTA):  Mạng nơ-ron học chính các bước ISTA.", GOLD, 19),
        ], y=0.45, w=8.3, h=3.85, accent=GOLD)

        self.play(FadeIn(sum_cap), FadeIn(sum_box), run_time=2.5)
        self.wait(8.5)
