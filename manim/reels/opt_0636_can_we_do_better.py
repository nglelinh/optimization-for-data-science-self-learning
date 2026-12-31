"""Manim 3D-neon reel (>= 3 min): Chapter 06-03-06 Can We Do Better?
Lesson: 06-03-06 Nesterov lower bound Omega(1/k^2) & Nesterov Accelerated Gradient.
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03-06 ──────────────────────────────
# Smooth convex with target eps = 1e-4:
eps_target = 1e-4
steps_gd = int(round(1.0 / eps_target))       # 10,000
steps_nag = int(round(1.0 / math.sqrt(eps_target)))  # 100
assert steps_gd == 10000
assert steps_nag == 100

# Strongly convex with kappa = 10,000:
kappa_sc = 10000.0
rho_gd = 1.0 - 1.0 / kappa_sc                 # 0.9999
rho_nag = 1.0 - 1.0 / math.sqrt(kappa_sc)     # 0.99
assert abs(rho_gd - 0.9999) < 1e-12
assert abs(rho_nag - 0.99) < 1e-12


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


class OptCanWeDoBetter(Scene):
    def construct(self):
        stars = make_starfield(90, seed=636)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-03-06", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Liệu Có Thể Nhanh Hơn Nữa?", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Cận dưới Nesterov Ω(1/k²) & Bước nhìn trước", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Chuỗi khớp nối Nesterov — mỗi bước đánh thức 1 tọa độ
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Hàm xấu nhất · Sau k bước chỉ đánh thức tối đa k tọa độ", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Mô hình Hộp đen Bậc nhất (First-Order Oracle):", GOLD, 20),
            ("• x⁽ᵏ⁾ ∈ x⁽⁰⁾ + span{∇f(x⁽⁰⁾), …, ∇f(x⁽ᵏ⁻¹⁾)}.", WHITE, 20),
            ("• Chuỗi bậc hai Nesterov chỉ truyền tín hiệu sang 1 tọa độ mỗi bước!", CYAN, 20),
            ("• Mọi thuật toán bậc nhất bị chặn bởi cận dưới Ω(1/k²).", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.0,
        )

        n_coords = 10
        xs_c = np.linspace(-2.25, 2.25, n_coords)
        step_tr = ValueTracker(1.0)

        def make_chain_bars():
            k_val = step_tr.get_value()
            g = VGroup()
            for i in range(n_coords):
                # Coordinate i+1 wakes up when k >= i+1
                act = max(0.06, min(1.0, k_val - i))
                col = GOLD if act > 0.85 else (CYAN if act > 0.1 else "#1e3a44")
                h = 2.6 * act * math.exp(-0.12 * i)
                bar = Rectangle(width=0.34, height=max(0.14, h), fill_color=col, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.0)
                bar.move_to([xs_c[i], -0.95 + max(0.14, h) / 2.0, 0])
                g.add(bar)
            g.add(fit_readout(f"Bước k = {int(round(k_val))}  ·  Số tọa độ khác 0 tối đa = {min(n_coords, int(math.ceil(k_val)))}", GOLD))
            return g

        cb_obj = always_redraw(make_chain_bars)
        self.add(cb_obj)
        self.play(step_tr.animate.set_value(10.0), run_time=18.0, rate_func=linear)
        self.wait(3.0)
        self.play(step_tr.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        self.play(step_tr.animate.set_value(10.0), run_time=7.0, rate_func=smooth)
        self.wait(1.0)
        self.remove(cb_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Đua tốc độ O(1/k) vs O(1/k²) với ε = 10⁻⁴
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Đua tốc độ · GD O(1/k) vs Nesterov O(1/k²) tới ε = 10⁻⁴", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Cần sai số ε = 10⁻⁴ trên hàm lồi L-trơn:", GOLD, 20),
            ("• GD thường O(1/ε):  tốn cỡ 10.000 vòng lặp.", CORAL, 20),
            ("• Tăng tốc Nesterov O(1/√ε):  chỉ tốn √10.000 = 100 vòng lặp!", MINT, 20),
            ("• Nhanh hơn gấp 100 lần với chi phí mỗi bước gần như y hệt.", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(k_norm, log_err):
            # k_norm in [0, 1] -> x in [-2.3, 2.3], log_err in [-4.2, 0] -> y in [-1.5, 2.3]
            px = -2.3 + k_norm * 4.6
            py = 2.3 + (log_err / 4.2) * 3.8
            return np.array([px, py, 0.0])

        ax2_x = Arrow(pt2(0, -4.2), pt2(1.05, -4.2), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -4.2), pt2(0, 0.25), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        target_line = DashedLine(pt2(0, -4.0), pt2(1.0, -4.0), color=GOLD, stroke_width=2.4)
        target_lbl = Text("ε = 10⁻⁴", font=SANS, font_size=16, color=GOLD).next_to(target_line, UP, buff=0.06).align_to(target_line, RIGHT)
        self.play(FadeIn(Group(ax2_x, ax2_y, target_line, target_lbl)), run_time=1.0)

        p_tr = ValueTracker(0.02)

        def make_race_curves():
            pv = p_tr.get_value()
            n_samp = 40
            ts = np.linspace(0.01, pv, n_samp)
            pts_gd = []
            pts_nag = []
            for s in ts:
                k_eff = 1.0 + s * 99.0  # 1..100
                e_gd = math.log10(1.0 / k_eff)
                e_nag = math.log10(1.0 / (k_eff * k_eff))
                pts_gd.append(pt2(s, max(-4.2, e_gd)))
                pts_nag.append(pt2(s, max(-4.2, e_nag)))
            c_gd = VMobject(color=CORAL, stroke_width=3.6).set_points_smoothly(pts_gd)
            c_nag = VMobject(color=MINT, stroke_width=4.0).set_points_smoothly(pts_nag)
            d_gd = Dot(pts_gd[-1], radius=0.09, color=CORAL)
            d_nag = Dot(pts_nag[-1], radius=0.095, color=MINT)
            k_now = int(round(1.0 + pv * 99.0))
            read = fit_readout(f"k = {k_now}/100  ·  GD: {1.0/k_now:.4f}   |   NAG: {1.0/(k_now*k_now):.5f}", GOLD)
            return VGroup(c_gd, c_nag, d_gd, d_nag, read)

        rc_obj = always_redraw(make_race_curves)
        self.add(rc_obj)
        self.play(p_tr.animate.set_value(1.0), run_time=19.0, rate_func=smooth)
        self.wait(4.0)
        self.play(p_tr.animate.set_value(0.25), run_time=6.5, rate_func=smooth)
        self.play(p_tr.animate.set_value(1.0), run_time=8.1, rate_func=smooth)
        self.wait(1.0)
        self.remove(rc_obj)
        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, target_line, target_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Cơ chế Nhìn trước  y⁽ᵏ⁾ = x⁽ᵏ⁾ + βₖ(x⁽ᵏ⁾ − x⁽ᵏ⁻¹⁾)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bí quyết Nesterov · Nhìn trước tới y⁽ᵏ⁾ rồi mới tính ∇f(y⁽ᵏ⁾)", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Chỉ cộng thêm vector miễn phí để bẻ cong quỹ đạo:", GOLD, 20),
            ("• Bước nhìn trước:  y⁽ᵏ⁾ = x⁽ᵏ⁾ + βₖ(x⁽ᵏ⁾ − x⁽ᵏ⁻¹⁾).", CYAN, 20),
            ("• Cập nhật:  x⁽ᵏ⁺¹⁾ = y⁽ᵏ⁾ − t∇f(y⁽ᵏ⁾)  (hệ số βₖ ≈ (k−1)/(k+2)).", MINT, 20),
            ("• GD zíc-zắc chậm chạp; Nesterov lướt êm vào tâm thung lũng.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Precompute 2D trajectories on f(x1, x2) = 0.5*(x1^2 + 12*x2^2)
        def run_gd_nag(n_steps=26):
            xg = np.array([-2.2, 0.95])
            gd_pts = [xg.copy()]
            t_gd = 1.0 / 12.0
            for _ in range(n_steps):
                g = np.array([xg[0], 12.0 * xg[1]])
                xg = xg - t_gd * g
                gd_pts.append(xg.copy())

            xn = np.array([-2.2, 0.95])
            xp = xn.copy()
            nag_pts = [xn.copy()]
            t_nag = 1.0 / 12.0
            for k in range(1, n_steps + 1):
                beta = (k - 1.0) / (k + 2.0)
                y = xn + beta * (xn - xp)
                g = np.array([y[0], 12.0 * y[1]])
                xnext = y - t_nag * g
                xp = xn
                xn = xnext
                nag_pts.append(xn.copy())
            return gd_pts, nag_pts

        gd_traj, nag_traj = run_gd_nag(26)
        th_e = np.linspace(0, 2 * math.pi, 64)
        contours = VGroup()
        for c_val in (0.4, 1.2, 2.5):
            rx = math.sqrt(2 * c_val) * 0.95
            ry = math.sqrt(2 * c_val / 12.0) * 1.45
            pts = [np.array([rx * math.cos(t), 0.35 + ry * math.sin(t), 0.0]) for t in th_e]
            contours.add(VMobject(color=TEAL, stroke_width=2.0, stroke_opacity=0.45).set_points_smoothly(pts))
        self.play(FadeIn(contours), run_time=1.0)

        idx_tr = ValueTracker(0.0)

        def to_stage(p):
            return np.array([p[0] * 0.95, 0.35 + p[1] * 1.45, 0.0])

        def make_traj_race():
            fv = idx_tr.get_value()
            k_i = int(fv)
            frac = fv - k_i
            k_next = min(len(gd_traj) - 1, k_i + 1)

            def interp(traj):
                pts = [to_stage(traj[j]) for j in range(k_i + 1)]
                cur = traj[k_i] * (1.0 - frac) + traj[k_next] * frac
                pts.append(to_stage(cur))
                return pts, cur

            pg, cg = interp(gd_traj)
            pn, cn = interp(nag_traj)
            lg = VMobject(color=CORAL, stroke_width=3.2).set_points_as_corners(pg)
            ln = VMobject(color=MINT, stroke_width=3.8).set_points_as_corners(pn)
            dg = Dot(pg[-1], radius=0.085, color=CORAL)
            dn = Dot(pn[-1], radius=0.095, color=MINT)
            eg = 0.5 * (cg[0] ** 2 + 12.0 * cg[1] ** 2)
            en = 0.5 * (cn[0] ** 2 + 12.0 * cn[1] ** 2)
            read = fit_readout(f"Bước {k_i:02d}  ·  GD f={eg:.3f}   |   Nesterov f={en:.4f}", GOLD)
            return VGroup(lg, ln, dg, dn, read)

        tr_obj = always_redraw(make_traj_race)
        self.add(tr_obj)
        self.play(idx_tr.animate.set_value(26.0), run_time=20.0, rate_func=linear)
        self.wait(4.0)
        self.play(idx_tr.animate.set_value(8.0), run_time=6.0, rate_func=smooth)
        self.play(idx_tr.animate.set_value(26.0), run_time=7.6, rate_func=smooth)
        self.wait(1.0)
        self.remove(tr_obj)
        self.play(FadeOut(Group(cap3, card3, contours)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Hẻm núi κ = 10.000 & hệ số co √κ
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Lồi mạnh κ = 10.000 · GD co 0.9999 vs Nesterov co 0.99", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Trên bài toán lồi mạnh điều kiện xấu  κ = 10.000:", GOLD, 20),
            ("• GD thường phụ thuộc κ:  hệ số co 1 − 1/10.000 = 0.9999.", CORAL, 20),
            ("• Nesterov phụ thuộc √κ = 100:  hệ số co 1 − 1/100 = 0.99.", MINT, 20),
            ("• Số vòng lặp giảm đúng 100 lần  (√κ thay vì κ)!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        th_c = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        rings_3d = [
            np.column_stack([
                r * 1.45 * np.cos(th_c),
                r * 0.42 * np.sin(th_c),
                np.full_like(th_c, 0.55 * (r ** 2) - 0.8),
            ])
            for r in (0.55, 1.05, 1.55)
        ]

        def make_3d_canyon():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.05, azim=az)
            g = VGroup()
            apex = np.array([0.0, 0.0, -0.8]) @ R.T
            ap2 = np.array([apex[0] * 0.95, 0.35 + apex[1] * 0.95, 0.0])
            for pts3, col in zip(rings_3d, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.5, stroke_opacity=0.85).set_points_smoothly(pts2))
            for ga in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
                top3 = np.array([1.55 * 1.45 * math.cos(ga), 1.55 * 0.42 * math.sin(ga), 0.55 * 1.55 ** 2 - 0.8]) @ R.T
                tp2 = np.array([top3[0] * 0.95, 0.35 + top3[1] * 0.95, 0.0])
                g.add(Line(ap2, tp2, color=TEAL, stroke_width=2.0, stroke_opacity=0.55))
            g.add(Dot(ap2, radius=0.10, color=GOLD))
            return g

        canyon_obj = always_redraw(make_3d_canyon)
        self.add(canyon_obj)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(canyon_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Công thức Định lý Nesterov & Tóm tắt
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Định lý Cận dưới Nesterov", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Định lý Nesterov:  f(x⁽ᵏ⁾) − f* ≥ 3L‖x⁽⁰⁾ − x*‖² / [32(k+1)²].", GOLD, 20),
            ("• Lồi trơn:  GD tốn O(1/ε)  vs  Nesterov tối ưu O(1/√ε).", CYAN, 20),
            ("• Lồi mạnh:  GD tốn O(κ log(1/ε))  vs  Nesterov O(√κ log(1/ε)).", MINT, 20),
            ("• Cơ chế:  Tính gradient tại điểm nhìn trước y⁽ᵏ⁾ = x⁽ᵏ⁾ + βₖΔx.", LAVENDER, 20),
            ("• Bài học 06-03-06 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
