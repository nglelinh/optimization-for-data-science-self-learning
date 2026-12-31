"""Manim 3D-neon reel (>= 3 min): Lesson 06-03-04 — Convergence under Strong Convexity.
Lesson: 06-03-04 (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03-04 ────────────────────────────────
# 2D Ridge: f(x1, x2) = 0.5*(x1^2 + 5*x2^2) + 0.5*lam*(x1^2 + x2^2), lam = 1
# => f(x) = x1^2 + 3*x2^2, H = diag(2, 6), m = 2, L = 6, kappa = 3
M_VAL = 2.0
L_VAL = 6.0
KAPPA = L_VAL / M_VAL
assert KAPPA == 3.0
# Standard step t = 1/L = 1/6 => c = 1 - m/L = 2/3
T_STD = 1.0 / L_VAL
C_STD = 1.0 - M_VAL / L_VAL
assert abs(C_STD - 2.0 / 3.0) < 1e-12
# Optimal step t* = 2/(L + m) = 0.25 => rho = (kappa - 1)/(kappa + 1) = 0.5
T_OPT = 2.0 / (L_VAL + M_VAL)
RHO_OPT = (KAPPA - 1.0) / (KAPPA + 1.0)
assert abs(T_OPT - 0.25) < 1e-12
assert abs(RHO_OPT - 0.5) < 1e-12
# Check x^(0) = (3, 1)^T, t = 1/6 => f0 = 12, grad = (6, 6), x^(1) = (2, 0)^T, f1 = 4 <= 8
F0 = 3.0**2 + 3.0 * (1.0**2)
F1 = 2.0**2 + 3.0 * (0.0**2)
assert F0 == 12.0 and F1 == 4.0 and F1 <= C_STD * F0
# Steps for eps = 1e-6: ceil(ln(12 / 1e-6) / ln(3/2)) = 41
K_EPS = math.ceil(math.log(12.0 / 1e-6) / math.log(1.5))
assert K_EPS == 41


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


class OptStrongConvexConv(Scene):
    def construct(self):
        stars = make_starfield(90, seed=634)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-03-04 · HỘI TỤ LỒI MẠNH", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bùng Nổ Tốc Độ Hội Tụ Tuyến Tính", size=39, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Từ O(1/k) lên O(cᵏ) nhờ tính m-lồi mạnh", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Hai parabol kẹp (m=2, L=6) & BĐT Polyak–Łojasiewicz
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Lồi mạnh + L-trơn · Kẹp giữa 2 parabol & BĐT PL", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Khi f vừa m-lồi mạnh vừa L-trơn (0 < m ≤ λ_i ≤ L):", GOLD, 20),
            ("• Parabol dưới m/2·‖x−x*‖² ≤ f(x)−f* ≤ L/2·‖x−x*‖².", CYAN, 19),
            ("• BĐT PL: ‖∇f(x)‖₂² ≥ 2m(f(x) − f*) — gradient luôn đủ lớn!", MINT, 19),
            ("• Càng xa đáy, lực kéo về nghiệm càng mạnh theo cấp số nhân.", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([x * 1.85, -1.35 + y * 0.42, 0.0])

        ax_x = Arrow(pt1(-1.4, 0), pt1(1.4, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -0.4), pt1(0, 8.8), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs_c = np.linspace(-1.25, 1.25, 45)
        low_c = VMobject(color=MINT, stroke_width=3.0).set_points_smoothly([pt1(x, 1.0 * x * x) for x in xs_c])
        mid_c = VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([pt1(x, 2.0 * x * x) for x in xs_c])
        top_c = VMobject(color=CORAL, stroke_width=3.0).set_points_smoothly([pt1(x, 3.0 * x * x) for x in xs_c])
        lbls = VGroup(
            Text("L=6", font=SANS, font_size=16, color=CORAL).move_to(pt1(1.05, 4.3)),
            Text("f(x)", font=SANS, font_size=17, color=CYAN).move_to(pt1(1.22, 2.9)),
            Text("m=2", font=SANS, font_size=16, color=MINT).move_to(pt1(1.25, 1.3)),
        )
        b1_grp = VGroup(ax_x, ax_y, low_c, mid_c, top_c, lbls)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(b1_grp), FadeIn(card1), run_time=2.2,
        )

        x_pl = ValueTracker(1.2)

        def make_pl():
            xv = x_pl.get_value()
            fv = 2.0 * xv * xv
            gnorm2 = (4.0 * xv) ** 2
            pl_rhs = 2.0 * M_VAL * fv
            p = pt1(xv, fv)
            dot = Dot(p, radius=0.105, color=GOLD)
            drop = DashedLine(p, pt1(xv, 0), color=GOLD, stroke_width=2.0)
            read = fit_readout(f"x={xv:.2f} · ‖∇f‖²={gnorm2:.2f} ≥ 2m(f−f*)={pl_rhs:.2f} ✓", GOLD)
            return VGroup(drop, dot, read)

        pl_obj = always_redraw(make_pl)
        self.add(pl_obj)
        for target, rt in [(0.35, 11.0), (1.15, 9.0), (0.20, 11.0), (0.85, 7.0)]:
            self.play(x_pl.animate.set_value(target), run_time=rt, rate_func=smooth)
            self.wait(0.3)
        self.remove(pl_obj)
        self.play(FadeOut(Group(cap1, card1, b1_grp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Kiểm chứng số Ridge 2D (m=2, L=6, κ=3, c=2/3)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Ví dụ Ridge 2D · f(x) = x₁² + 3x₂² (m=2, L=6, κ=3)", color=MINT, size=21, y=4.08)
        card2 = badge_box([
            ("f(x₁, x₂) = ½(x₁²+5x₂²) + ½(x₁²+x₂²) ⇒ H = diag(2, 6):", GOLD, 19),
            ("• Bước t = 1/L = 1/6 ⇒ hệ số co c = 1 − m/L = 2/3 ≈ 0.6667.", CYAN, 19),
            ("• Tại x⁽⁰⁾=(3, 1)ᵀ: f=12;  x⁽¹⁾=(2, 0)ᵀ: f=4 ≤ (2/3)·12 = 8 ✓.", MINT, 19),
            ("• Bước tối ưu t*=2/(L+m)=0.25 còn co nhanh hơn: ρ=(κ−1)/(κ+1)=0.5!", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt2(x1, x2):
            return np.array([x1 * 0.78, 0.35 + x2 * 0.78, 0.0])

        th = np.linspace(0, 2 * math.pi, 64)
        ellipses = VGroup()
        for fval, col in [(12.0, LAVENDER), (4.0, CYAN), (1.0, TEAL)]:
            a = math.sqrt(fval)
            b = math.sqrt(fval / 3.0)
            pts = [pt2(a * math.cos(t), b * math.sin(t)) for t in th]
            pts.append(pts[0])
            ellipses.add(VMobject(color=col, stroke_width=2.4, stroke_opacity=0.68).set_points_smoothly(pts))
        star_0 = Dot(pt2(0, 0), radius=0.09, color=GOLD)
        el_base = VGroup(ellipses, star_0)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(el_base), run_time=1.4)

        # Trajectory x^(k) for t = 1/6: (3,1) -> (2,0) -> (4/3,0) -> (8/9,0) -> (16/27,0)
        pts_traj = [(3.0, 1.0), (2.0, 0.0), (4.0 / 3.0, 0.0), (8.0 / 9.0, 0.0), (16.0 / 27.0, 0.0)]
        k_seg = ValueTracker(0.0)

        def make_ridge_traj():
            sv = k_seg.get_value()
            idx = min(3, int(sv))
            frac = sv - idx
            p_a = pts_traj[idx]
            p_b = pts_traj[idx + 1]
            cx = p_a[0] + frac * (p_b[0] - p_a[0])
            cy = p_a[1] + frac * (p_b[1] - p_a[1])
            fval = cx * cx + 3.0 * cy * cy
            path_pts = [pt2(*pts_traj[i]) for i in range(idx + 1)] + [pt2(cx, cy)]
            line = VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(path_pts)
            dot = Dot(pt2(cx, cy), radius=0.105, color=GOLD)
            read = fit_readout(f"Bước k={sv:.1f}  ·  x=({cx:.2f}, {cy:.2f})  ·  f(x)={fval:.2f}", GOLD)
            return VGroup(line, dot, read)

        rt_obj = always_redraw(make_ridge_traj)
        self.add(rt_obj)
        for target, rt in [(1.0, 9.0), (2.0, 8.0), (4.0, 10.0), (0.0, 5.0), (2.0, 7.0)]:
            self.play(k_seg.animate.set_value(target), run_time=rt, rate_func=smooth)
            self.wait(0.3)
        self.remove(rt_obj)
        self.play(FadeOut(Group(cap2, card2, el_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Semi-log O(1/k) vs O((2/3)^k) — 41 bước đạt 10^-6!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Semi-Log · Chỉ cần 41 bước để sai số tụt xuống ε = 10⁻⁶!", color=GOLD, size=20, y=4.08)
        card3 = badge_box([
            ("So sánh số bước cần thiết để đạt ε = 10⁻⁶ từ f(x⁽⁰⁾) = 12:", GOLD, 19),
            ("• Lồi thường O(1/k): cần hàng triệu bước (đường cong chậm).", CORAL, 19),
            ("• Lồi mạnh O((2/3)ᵏ): đường thẳng dốc trên đồ thị bán-logarit!", CYAN, 19),
            ("• 12 · (2/3)⁴¹ ≤ 10⁻⁶  ⇒  Chỉ đúng k = 41 bước về đích!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pt_log(k, log_err):
            # k in [0, 42], log_err in [-7, 2]
            px = -2.30 + (k / 42.0) * 4.60
            py = -1.35 + ((log_err + 7.0) / 9.0) * 3.80
            return np.array([px, py, 0.0])

        ax_kx = Arrow(pt_log(0, -7), pt_log(43, -7), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_ly = Arrow(pt_log(0, -7), pt_log(0, 2.2), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        eps_line = DashedLine(pt_log(0, -6), pt_log(42, -6), color=MINT, stroke_width=2.2)
        eps_lbl = Text("ε = 10⁻⁶", font=SANS, font_size=16, color=MINT).next_to(eps_line, UP, buff=0.06, aligned_edge=RIGHT)
        sl_base = VGroup(ax_kx, ax_ly, eps_line, eps_lbl)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(sl_base), run_time=1.4)

        k_log_tr = ValueTracker(1.0)

        def make_semilog():
            kv = max(1.0, k_log_tr.get_value())
            ks = np.linspace(0.0, kv, 40)
            pts_sc = [pt_log(k, math.log10(12.0 * (C_STD ** k))) for k in ks]
            pts_cv = [pt_log(k, math.log10(12.0 / max(1.0, k))) for k in ks]
            c_sc = VMobject(color=CYAN, stroke_width=3.8).set_points_as_corners(pts_sc)
            c_cv = VMobject(color=CORAL, stroke_width=3.2).set_points_as_corners(pts_cv)
            dot_sc = Dot(pts_sc[-1], radius=0.095, color=MINT)
            dot_cv = Dot(pts_cv[-1], radius=0.085, color=CORAL)
            err_sc = 12.0 * (C_STD ** kv)
            read = fit_readout(f"k = {kv:.0f}  ·  Lồi mạnh: {err_sc:.2e}  vs  O(1/k): {12.0/kv:.2f}", CYAN)
            return VGroup(c_cv, c_sc, dot_cv, dot_sc, read)

        sl_obj = always_redraw(make_semilog)
        self.add(sl_obj)
        self.play(k_log_tr.animate.set_value(41.0), run_time=18.0, rate_func=smooth)
        self.wait(4.0)
        self.play(k_log_tr.animate.set_value(12.0), run_time=8.0, rate_func=smooth)
        self.play(k_log_tr.animate.set_value(41.0), run_time=8.5, rate_func=smooth)
        self.remove(sl_obj)
        self.play(FadeOut(Group(cap3, card3, sl_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~35s): 3D Neon — Bát lồi mạnh & quỹ đạo co theo cấp số nhân
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Bát lồi mạnh kéo quỹ đạo về đáy cực nhanh", color=LAVENDER, size=20, y=4.08)
        card4 = badge_box([
            ("Ý nghĩa thực chiến của lồi mạnh & điều chuẩn L2:", GOLD, 20),
            ("• Thêm λ/2·‖x‖₂² (Ridge) lập tức biến bài toán thành λ-lồi mạnh!", CYAN, 19),
            ("• Quá trình tối ưu tăng tốc từ đa thức O(1/k) lên hàm mũ O(cᵏ).", MINT, 19),
            ("• Chỉ số điều kiện κ = L/m càng gần 1, hội tụ càng thần tốc!", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        th_c = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        rings_3d = [
            np.column_stack([
                math.sqrt(fv) * 0.72 * np.cos(th_c),
                math.sqrt(fv / 3.0) * 0.72 * np.sin(th_c),
                np.full_like(th_c, 0.14 * fv - 0.95),
            ])
            for fv in (12.0, 6.0, 2.5, 0.8)
        ]
        traj_3d = np.array([
            [px * 0.72, py * 0.72, 0.14 * (px * px + 3.0 * py * py) - 0.92]
            for px, py in pts_traj + [(0.0, 0.0)]
        ])

        def make_3d_sc():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(rings_3d, (LAVENDER, CYAN, TEAL, MINT)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.0, stroke_opacity=0.80).set_points_smoothly(pts2))
            trot = traj_3d @ R.T
            t2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in trot]
            g.add(VMobject(color=GOLD, stroke_width=4.0).set_points_as_corners(t2))
            for pt in t2:
                g.add(Dot(pt, radius=0.075, color=GOLD))
            return g

        s3d = always_redraw(make_3d_sc)
        self.add(s3d)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=29.5, rate_func=linear)
        self.wait(2.2)
        self.remove(s3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Định lý Hội tụ Lồi mạnh · Bài học 06-03-04", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Định lý (t = 1/L):  f(x⁽ᵏ⁾) − f* ≤ (1 − m/L)ᵏ (f(x⁽⁰⁾) − f*).", GOLD, 19),
            ("• Tối ưu t* = 2/(L+m):  ‖x⁽ᵏ⁾ − x*‖₂ ≤ ((κ−1)/(κ+1))ᵏ ‖x⁽⁰⁾ − x*‖₂.", CYAN, 19),
            ("• Ví dụ Ridge 2D (κ = 3): c = 2/3, đạt ε = 10⁻⁶ sau 41 bước!", MINT, 19),
            ("• Điều chuẩn L2 (Ridge) giúp biến đáy phẳng thành lồi mạnh.", LAVENDER, 19),
            ("• Bài học 06-03-04 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
