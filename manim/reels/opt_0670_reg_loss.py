"""Manim 3D-neon reel (>= 3 min): Chapter 06-07 Regularization & Loss Functions.
Lesson: 06-07 Ridge (L2), Lasso (L1), Elastic Net, and Loss Functions.
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-07 ──────────────────────────────
# 1D problem with y = 3, lambda = 1:
y_strong, lam = 3.0, 1.0
w_ols = y_strong                              # 3.0
w_ridge = y_strong / (1.0 + lam)              # 1.5
w_lasso = max(0.0, y_strong - lam)            # 2.0
assert abs(w_ols - 3.0) < 1e-12
assert abs(w_ridge - 1.5) < 1e-12
assert abs(w_lasso - 2.0) < 1e-12

# Weak feature y = 0.7 < lambda = 1:
y_weak = 0.7
w_ridge_w = y_weak / (1.0 + lam)              # 0.35
w_lasso_w = max(0.0, abs(y_weak) - lam)       # 0.0
assert abs(w_ridge_w - 0.35) < 1e-12
assert w_lasso_w == 0.0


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


class OptRegLoss(Scene):
    def construct(self):
        stars = make_starfield(90, seed=670)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-07", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Điều Chuẩn & Hàm Mất Mát", size=43, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Hình học Ridge L2 · Lasso L1 · MSE vs Huber", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Hình học 2D — Hình tròn Ridge vs Hình thoi Lasso chạm trục
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Hình học 2D · Đỉnh nhọn hình thoi L1 triệt tiêu w₂ = 0", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Tại sao Lasso tạo nghiệm thưa (w₂ = 0) còn Ridge thì không?", GOLD, 20),
            ("• Miền Ridge ‖w‖₂ ≤ r (tròn trơn): đường elip chạm ngoài trục.", CYAN, 20),
            ("• Miền Lasso ‖w‖₁ ≤ r (hình thoi): có góc nhọn nằm đúng trên trục!", MINT, 20),
            ("• Khi elip mở rộng từ w_OLS, nó va trúng đỉnh (r, 0) trước!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([x * 1.15, 0.25 + y * 1.15, 0.0])

        ax1_x = Arrow(pt1(-2.2, 0), pt1(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -1.9), pt1(0, 2.2), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        l2_disk = Circle(radius=1.0 * 1.15, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.2).move_to(pt1(0, 0))
        l1_diam = Polygon(pt1(1, 0), pt1(0, 1), pt1(-1, 0), pt1(0, -1), color=MINT, fill_color=MINT, fill_opacity=0.18, stroke_width=3.2)
        d_ols = Dot(pt1(1.35, 1.45), radius=0.095, color=GOLD)
        l_ols = Text("w_OLS", font=SANS, font_size=16, color=GOLD).next_to(d_ols, RIGHT, buff=0.08)
        base1 = VGroup(ax1_x, ax1_y, l2_disk, l1_diam, d_ols, l_ols)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        sc_tr = ValueTracker(0.25)
        th_e = np.linspace(0, 2 * math.pi, 64)

        def make_ellipse_grow():
            sv = sc_tr.get_value()
            # Tilted ellipse around (1.35, 1.45)
            pts = []
            for t in th_e:
                u = sv * 1.15 * math.cos(t)
                v = sv * 0.55 * math.sin(t)
                ex = 1.35 + u * 0.85 - v * 0.52
                ey = 1.45 + u * 0.52 + v * 0.85
                pts.append(pt1(ex, ey))
            hit_l1 = abs(sv - 1.12) < 0.08
            col = GOLD if hit_l1 else CORAL
            el = VMobject(color=col, stroke_width=3.4).set_points_smoothly(pts)
            d_hit = Dot(pt1(1.0, 0.0), radius=0.10 if hit_l1 else 0.06, color=MINT)
            status = "CHẠM ĐỈNH (1, 0) ⇒ w₂=0 ✓" if hit_l1 else "MỞ RỘNG ĐỒNG MỨC OLS"
            read = fit_readout(f"Bán kính elip = {sv:.2f}  ·  [{status}]", col)
            return VGroup(el, d_hit, read)

        eg_obj = always_redraw(make_ellipse_grow)
        self.add(eg_obj)
        self.play(sc_tr.animate.set_value(1.12), run_time=15.0, rate_func=smooth)
        self.wait(4.5)
        self.play(sc_tr.animate.set_value(0.45), run_time=6.5, rate_func=smooth)
        self.play(sc_tr.animate.set_value(1.12), run_time=7.6, rate_func=smooth)
        self.wait(1.2)
        self.remove(eg_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Co trọng số 1D — y = 3 vs y = 0.7 với λ = 1
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Co trọng số 1D (λ = 1) · Ngưỡng mềm Lasso cắt về 0 khi |y| ≤ λ", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("So sánh trực tiếp với λ = 1 (ví dụ bài học):", GOLD, 20),
            ("• Đặc trưng mạnh y = 3.0:  OLS = 3.0,  Ridge = 1.5,  Lasso = 2.0.", CYAN, 20),
            ("• Đặc trưng yếu y = 0.7 < λ:  Ridge = 0.35 ≠ 0,  Lasso = 0.0!", MINT, 20),
            ("• Soft-thresholding:  sign(y) · max(|y| − λ, 0) tự động lọc nhiễu.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(y_val, w_val):
            px = -2.2 + (y_val / 3.6) * 4.4
            py = -1.4 + (w_val / 3.6) * 3.8
            return np.array([px, py, 0.0])

        ax2_x = Arrow(pt2(-0.1, 0), pt2(3.6, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -0.1), pt2(0, 3.6), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        line_ols = Line(pt2(0, 0), pt2(3.4, 3.4), color=WHITE, stroke_opacity=0.45, stroke_width=2.2)
        line_ridge = Line(pt2(0, 0), pt2(3.4, 1.7), color=CYAN, stroke_width=3.2)
        line_lasso = VMobject(color=MINT, stroke_width=3.8).set_points_as_corners([pt2(0, 0), pt2(1.0, 0.0), pt2(3.4, 2.4)])
        dz_line = DashedLine(pt2(1.0, 0), pt2(1.0, 2.5), color=GOLD, stroke_width=2.2)
        dz_lbl = Text("λ = 1", font=SANS, font_size=16, color=GOLD).next_to(dz_line, UP, buff=0.06)
        base2 = VGroup(ax2_x, ax2_y, line_ols, line_ridge, line_lasso, dz_line, dz_lbl)
        self.play(FadeIn(base2), run_time=1.2)

        y_tr = ValueTracker(0.2)

        def make_shrink_probe():
            yv = y_tr.get_value()
            wr = yv / 2.0
            wl = max(0.0, yv - 1.0)
            vline = DashedLine(pt2(yv, 0), pt2(yv, yv), color=GOLD, stroke_width=2.0)
            dr = Dot(pt2(yv, wr), radius=0.09, color=CYAN)
            dl = Dot(pt2(yv, wl), radius=0.095, color=MINT)
            do = Dot(pt2(yv, yv), radius=0.075, color=WHITE)
            read = fit_readout(f"y = {yv:.2f}  ·  OLS={yv:.2f}  |  Ridge={wr:.2f}  |  Lasso={wl:.2f}", GOLD)
            return VGroup(vline, do, dr, dl, read)

        sp_obj = always_redraw(make_shrink_probe)
        self.add(sp_obj)
        self.play(y_tr.animate.set_value(0.7), run_time=8.0, rate_func=smooth)
        self.wait(3.5)
        self.play(y_tr.animate.set_value(3.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(y_tr.animate.set_value(0.7), run_time=7.0, rate_func=smooth)
        self.wait(2.4)
        self.remove(sp_obj)
        self.play(FadeOut(Group(cap2, card2, base2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Hàm mất mát MSE vs Huber vs MAE trước ngoại lai
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Hàm mất mát · MSE bùng nổ bậc hai vs Huber miễn nhiễm ngoại lai", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Chọn hàm mất mát theo bản chất nhiễu & tác vụ:", GOLD, 20),
            ("• MSE  ½e²: trơn nhưng nhạy ngoại lai (phạt bình phương).", CORAL, 20),
            ("• MAE  |e|: bền ngoại lai nhưng không khả vi tại e = 0.", CYAN, 20),
            ("• Huber Loss: bậc hai quanh 0, tuyến tính ở xa — hội tụ cả hai ưu điểm!", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(e, val):
            px = e * 0.88
            py = -1.35 + val * 0.65
            return np.array([px, py, 0.0])

        ax3_x = Arrow(pt3(-2.8, 0), pt3(2.8, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -0.2), pt3(0, 5.4), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        es = np.linspace(-2.6, 2.6, 80)

        def huber(e, d=1.0):
            return 0.5 * e * e if abs(e) <= d else d * (abs(e) - 0.5 * d)

        c_mse = VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly([pt3(e, 0.5 * e * e) for e in es])
        c_mae = VMobject(color=CYAN, stroke_width=3.0).set_points_as_corners([pt3(e, abs(e)) for e in es])
        c_hub = VMobject(color=MINT, stroke_width=3.8).set_points_smoothly([pt3(e, huber(e, 1.0)) for e in es])
        base3 = VGroup(ax3_x, ax3_y, c_mse, c_mae, c_hub)
        self.play(FadeIn(base3), run_time=1.2)

        e_tr = ValueTracker(-2.4)

        def make_loss_probe():
            ev = e_tr.get_value()
            vm = 0.5 * ev * ev
            va = abs(ev)
            vh = huber(ev, 1.0)
            vl = Line(pt3(ev, 0), pt3(ev, max(vm, va)), color=GOLD, stroke_width=2.0)
            dm = Dot(pt3(ev, vm), radius=0.085, color=CORAL)
            da = Dot(pt3(ev, va), radius=0.085, color=CYAN)
            dh = Dot(pt3(ev, vh), radius=0.095, color=MINT)
            read = fit_readout(f"Sai số e={ev:+.2f}  ·  MSE={vm:.2f}  |  MAE={va:.2f}  |  Huber={vh:.2f}", GOLD)
            return VGroup(vl, dm, da, dh, read)

        lp_obj = always_redraw(make_loss_probe)
        self.add(lp_obj)
        self.play(e_tr.animate.set_value(2.4), run_time=19.0, rate_func=smooth)
        self.wait(3.5)
        self.play(e_tr.animate.set_value(0.0), run_time=7.5, rate_func=smooth)
        self.play(e_tr.animate.set_value(2.2), run_time=7.4, rate_func=smooth)
        self.wait(1.0)
        self.remove(lp_obj)
        self.play(FadeOut(Group(cap3, card3, base3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Khối bát diện L1 (|w₁|+|w₂|+|w₃| ≤ 1)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Khối bát diện L1 với 6 đỉnh nhọn trên trục tọa độ", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Trong không gian p chiều (ℝ³ và cao hơn):", GOLD, 20),
            ("• Khối cầu L1 là đa diện có 2p đỉnh nhọn trên các trục.", CYAN, 20),
            ("• Elastic Net trộn λ₁‖w‖₁ + ½λ₂‖w‖₂² để giữ cả thưa lẫn lồi mạnh.", MINT, 20),
            ("• Đường điều chuẩn (Regularization Path) nối từ OLS về 0.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.3)
        oct_verts = np.array([
            [1.6, 0, 0], [-1.6, 0, 0],
            [0, 1.6, 0], [0, -1.6, 0],
            [0, 0, 1.6], [0, 0, -1.6],
        ])
        oct_edges = [
            (0, 2), (2, 1), (1, 3), (3, 0),
            (4, 0), (4, 1), (4, 2), (4, 3),
            (5, 0), (5, 1), (5, 2), (5, 3),
        ]

        def make_3d_octa():
            az = az_tr.get_value()
            R = rot_matrix(elev=0.95, azim=az)
            rot = oct_verts @ R.T
            pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
            g = VGroup()
            for i, j in oct_edges:
                g.add(Line(pts2[i], pts2[j], color=MINT, stroke_width=3.2, stroke_opacity=0.82))
            for p in pts2:
                g.add(Dot(p, radius=0.09, color=GOLD))
            return g

        oct_obj = always_redraw(make_3d_octa)
        self.add(oct_obj)
        self.play(az_tr.animate.set_value(0.3 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(oct_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Công thức chốt bài
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Điều chuẩn & Hàm mất mát", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Ridge (L2):  w* = (XᵀX + λI)⁻¹Xᵀy  — lồi mạnh, co đều mọi trọng số.", GOLD, 20),
            ("• Lasso (L1):  S_λ(y) = sign(y)max(|y| − λ, 0)  — chọn đặc trưng thưa.", CYAN, 20),
            ("• Elastic Net:  λ₁‖w‖₁ + ½λ₂‖w‖₂²  — vừa thưa vừa ổn định nhóm tương quan.", MINT, 20),
            ("• Huber Loss:  bậc hai khi |e| ≤ δ, tuyến tính khi |e| > δ (bền ngoại lai).", LAVENDER, 20),
            ("• Bài học 06-07 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
