"""Manim 3D-neon reel (>= 3 min): Chapter 06-04 Gradient Boosting.
Lesson: 06-04 Gradient Boosting (Functional Gradient Descent).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-04 ──────────────────────────────
xs_data = np.array([1.0, 2.0, 3.0])
ys_data = np.array([10.0, 12.0, 20.0])
eta = 0.5

F0 = np.full(3, np.mean(ys_data))  # [14, 14, 14]
loss0 = 0.5 * np.sum((ys_data - F0) ** 2)  # 28.0
assert abs(F0[0] - 14.0) < 1e-12
assert abs(loss0 - 28.0) < 1e-12

# m = 1: r^(1) = [-4, -2, +6], stump split x <= 2.5 -> (-3, -3, +6)
r1 = ys_data - F0
h1 = np.array([-3.0, -3.0, 6.0])
F1 = F0 + eta * h1  # [12.5, 12.5, 17.0]
loss1 = 0.5 * np.sum((ys_data - F1) ** 2)  # 7.75
assert np.allclose(r1, [-4.0, -2.0, 6.0])
assert np.allclose(F1, [12.5, 12.5, 17.0])
assert abs(loss1 - 7.75) < 1e-12

# m = 2: r^(2) = [-2.5, -0.5, +3.0], stump split x <= 2.5 -> (-1.5, -1.5, +3.0)
r2 = ys_data - F1
h2 = np.array([-1.5, -1.5, 3.0])
F2 = F1 + eta * h2  # [11.75, 11.75, 18.5]
loss2 = 0.5 * np.sum((ys_data - F2) ** 2)  # 2.6875
assert np.allclose(r2, [-2.5, -0.5, 3.0])
assert abs(loss2 - 2.6875) < 1e-12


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


class OptGradBoost(Scene):
    def construct(self):
        stars = make_starfield(90, seed=640)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-04", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Gradient Boosting", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Hạ Gradient trong Không Gian Hàm Số", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt(x, y):
            # x in [0.5, 3.5] -> [-2.0, 2.0], y in [8, 22] -> [-1.4, 2.3]
            px = -2.0 + (x - 0.5) / 3.0 * 4.0
            py = -1.4 + (y - 8.0) / 14.0 * 3.7
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt(0.4, 8), pt(3.55, 8), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax_y = Arrow(pt(0.5, 7.8), pt(0.5, 22.3), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        data_dots = VGroup(*[Dot(pt(x, y), radius=0.11, color=GOLD) for x, y in zip(xs_data, ys_data)])
        data_lbls = VGroup(*[
            Text(f"({int(x)},{int(y)})", font=SANS, font_size=16, color=GOLD).next_to(pt(x, y), UP, buff=0.10)
            for x, y in zip(xs_data, ys_data)
        ])
        base_plot = VGroup(ax_x, ax_y, data_dots, data_lbls)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Khởi tạo F₀ = 14 & Phần dư giả (Pseudo-residuals)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Khởi tạo F₀ = 14 · Âm gradient chính là phần dư yᵢ − F₀(xᵢ)", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · 3 mẫu (1, 10), (2, 12), (3, 20),  η = 0.5:", GOLD, 20),
            ("• Khởi tạo hằng số tối ưu:  F₀(x) = (10 + 12 + 20) / 3 = 14.", WHITE, 20),
            ("• Pseudo-residual (âm gradient MSE):  r⁽¹⁾ = (−4, −2, +6).", CYAN, 20),
            ("• Tổng sai số bình phương ban đầu:  Loss₀ = 28.0.", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_plot), FadeIn(card1), run_time=2.2,
        )

        f0_tr = ValueTracker(9.0)

        def make_f0_sweep():
            fv = f0_tr.get_value()
            line = Line(pt(0.6, fv), pt(3.4, fv), color=CYAN, stroke_width=3.6)
            res1 = Arrow(pt(1.0, fv), pt(1.0, 10.0), buff=0, color=CORAL, stroke_width=3.2)
            res2 = Arrow(pt(2.0, fv), pt(2.0, 12.0), buff=0, color=CORAL, stroke_width=3.2)
            res3 = Arrow(pt(3.0, fv), pt(3.0, 20.0), buff=0, color=MINT, stroke_width=3.2)
            loss_v = 0.5 * ((10 - fv) ** 2 + (12 - fv) ** 2 + (20 - fv) ** 2)
            at_mean = abs(fv - 14.0) < 0.15
            col = GOLD if at_mean else CYAN
            read = fit_readout(f"F₀ = {fv:.2f}  ·  r = ({10-fv:+.1f}, {12-fv:+.1f}, {20-fv:+.1f})  ·  Loss = {loss_v:.2f}", col)
            return VGroup(line, res1, res2, res3, read)

        f0_obj = always_redraw(make_f0_sweep)
        self.add(f0_obj)
        self.play(f0_tr.animate.set_value(19.0), run_time=14.0, rate_func=smooth)
        self.play(f0_tr.animate.set_value(14.0), run_time=14.0, rate_func=smooth)
        self.wait(4.6)
        self.remove(f0_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Vòng lặp m = 1 — Khớp cây gốc & Tốc độ học η = 0.5
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Vòng m = 1 · Cây gốc x ≤ 2.5 khớp phần dư ⇒ F₁ = F₀ + ηh₁", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Huấn luyện cây gốc (stump) h₁(x) chia tại ngưỡng x ≤ 2.5:", GOLD, 20),
            ("• Nhánh trái (x ≤ 2.5): TB(−4, −2) = −3;  Phải (x > 2.5): +6.", CYAN, 20),
            ("• Cộng bước học η = 0.5:  F₁ = (12.5, 12.5, 17.0).", MINT, 20),
            ("• Sai số giảm mạnh từ 28.0 xuống còn 7.75 chỉ sau 1 cây!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        split_line = DashedLine(pt(2.5, 8.2), pt(2.5, 21.8), color=LAVENDER, stroke_width=2.4)
        split_lbl = Text("x ≤ 2.5", font=SANS, font_size=16, color=LAVENDER).next_to(split_line, UP, buff=0.06)
        self.play(FadeIn(split_line), FadeIn(split_lbl), run_time=1.0)

        eta_tr = ValueTracker(0.0)

        def make_m1_step():
            ev = eta_tr.get_value()
            f_left = 14.0 + ev * (-3.0)
            f_right = 14.0 + ev * 6.0
            seg_l = Line(pt(0.6, f_left), pt(2.5, f_left), color=MINT, stroke_width=4.0)
            seg_v = DashedLine(pt(2.5, f_left), pt(2.5, f_right), color=MINT, stroke_width=2.4)
            seg_r = Line(pt(2.5, f_right), pt(3.4, f_right), color=MINT, stroke_width=4.0)
            r_1 = Line(pt(1.0, f_left), pt(1.0, 10.0), color=CORAL, stroke_width=3.0)
            r_2 = Line(pt(2.0, f_left), pt(2.0, 12.0), color=CORAL, stroke_width=3.0)
            r_3 = Line(pt(3.0, f_right), pt(3.0, 20.0), color=CORAL, stroke_width=3.0)
            lv = 0.5 * ((10 - f_left) ** 2 + (12 - f_left) ** 2 + (20 - f_right) ** 2)
            col = GOLD if abs(ev - 0.5) < 0.03 else CYAN
            read = fit_readout(f"η = {ev:.2f}  ·  F₁ = ({f_left:.2f}, {f_left:.2f}, {f_right:.2f})  ·  Loss = {lv:.2f}", col)
            return VGroup(seg_l, seg_v, seg_r, r_1, r_2, r_3, read)

        m1_obj = always_redraw(make_m1_step)
        self.add(m1_obj)
        self.play(eta_tr.animate.set_value(0.5), run_time=15.0, rate_func=smooth)
        self.wait(4.5)
        self.play(eta_tr.animate.set_value(0.95), run_time=8.5, rate_func=smooth)
        self.play(eta_tr.animate.set_value(0.5), run_time=8.5, rate_func=smooth)
        self.wait(2.1)
        self.remove(m1_obj)
        self.play(FadeOut(Group(cap2, card2, split_line, split_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Chuỗi m = 1..8 — Cây nối tiếp gọt sạch phần dư
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Vòng m = 2..8 · Mỗi cây mới học tiếp phần dư còn sót lại", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Tổng có trọng số các cây yếu:  F_M(x) = F₀ + ∑ η h_m(x):", GOLD, 20),
            ("• Vòng m = 2:  r⁽²⁾ = (−2.5, −0.5, +3.0)  ⇒  Loss = 2.6875.", CYAN, 20),
            ("• Thêm cây (ngưỡng x ≤ 1.5 và x ≤ 2.5) gọt dần từng bậc.", MINT, 20),
            ("• Boosting = tuần tự sửa sai;  Bagging = song song giảm phương sai.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Precompute 8 boosting steps alternating split 2.5 and 1.5
        F_hist = [F0.copy()]
        loss_hist = [loss0]
        F_cur = F0.copy()
        for m in range(1, 9):
            res = ys_data - F_cur
            if m % 2 == 1:
                # split x <= 2.5
                v_l = 0.5 * (res[0] + res[1])
                v_r = res[2]
                h_m = np.array([v_l, v_l, v_r])
            else:
                # split x <= 1.5
                v_l = res[0]
                v_r = 0.5 * (res[1] + res[2])
                h_m = np.array([v_l, v_r, v_r])
            F_cur = F_cur + eta * h_m
            F_hist.append(F_cur.copy())
            loss_hist.append(0.5 * float(np.sum((ys_data - F_cur) ** 2)))

        m_tr = ValueTracker(0.0)

        def make_multi_boost():
            mv = m_tr.get_value()
            mi = min(7, int(mv))
            frac = mv - mi
            Fv = F_hist[mi] * (1.0 - frac) + F_hist[mi + 1] * frac
            lv = 0.5 * float(np.sum((ys_data - Fv) ** 2))
            s1 = Line(pt(0.6, Fv[0]), pt(1.5, Fv[0]), color=MINT, stroke_width=4.0)
            s2 = Line(pt(1.5, Fv[1]), pt(2.5, Fv[1]), color=CYAN, stroke_width=4.0)
            s3 = Line(pt(2.5, Fv[2]), pt(3.4, Fv[2]), color=LAVENDER, stroke_width=4.0)
            c12 = DashedLine(pt(1.5, Fv[0]), pt(1.5, Fv[1]), color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
            c23 = DashedLine(pt(2.5, Fv[1]), pt(2.5, Fv[2]), color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
            d1 = Dot(pt(1.0, Fv[0]), radius=0.08, color=MINT)
            d2 = Dot(pt(2.0, Fv[1]), radius=0.08, color=CYAN)
            d3 = Dot(pt(3.0, Fv[2]), radius=0.08, color=LAVENDER)
            read = fit_readout(f"m = {mv:.1f}  ·  F = ({Fv[0]:.2f}, {Fv[1]:.2f}, {Fv[2]:.2f})  ·  Loss = {lv:.3f}", GOLD)
            return VGroup(s1, s2, s3, c12, c23, d1, d2, d3, read)

        mb_obj = always_redraw(make_multi_boost)
        self.add(mb_obj)
        self.play(m_tr.animate.set_value(8.0), run_time=20.0, rate_func=linear)
        self.wait(4.0)
        self.play(m_tr.animate.set_value(2.0), run_time=6.5, rate_func=smooth)
        self.play(m_tr.animate.set_value(8.0), run_time=8.1, rate_func=smooth)
        self.wait(1.0)
        self.remove(mb_obj)
        self.play(FadeOut(Group(cap3, card3, base_plot)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Quỹ đạo (u₁, u₂, u₃) trong không gian hàm
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Quỹ đạo u⁽ᵐ⁾ = (F(x₁), F(x₂), F(x₃)) hội tụ về y", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Góc nhìn Functional Gradient Descent trong ℝⁿ:", GOLD, 20),
            ("• Mỗi mô hình F là một điểm u = (F(x₁), F(x₂), F(x₃)) ∈ ℝ³.", CYAN, 20),
            ("• Gradient âm d = y − u kéo u thẳng về mục tiêu y = (10, 12, 20).", MINT, 20),
            ("• Cây T_k xấp xỉ hướng d giúp dự đoán tổng quát hóa dữ liệu mới.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.35)
        # Normalize F_hist around y_data
        pts_norm = [(F - ys_data) / 5.0 for F in F_hist]
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        rings_3d = [
            np.column_stack([r * np.cos(th_c), r * np.sin(th_c), np.full_like(th_c, 0.35 * r * r - 0.65)])
            for r in (0.6, 1.25)
        ]

        def make_3d_func_space():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.02, azim=az)
            g = VGroup()
            for pts3, col in zip(rings_3d, (MINT, CYAN)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=2.6, stroke_opacity=0.60).set_points_smoothly(pts2))
            traj_2d = []
            for p3 in pts_norm:
                p3_lift = np.array([p3[0], p3[1], 0.35 * (p3[0] ** 2 + p3[1] ** 2) - 0.65])
                rp = p3_lift @ R.T
                traj_2d.append(np.array([rp[0] * 0.95, 0.35 + rp[1] * 0.95, 0.0]))
            g.add(VMobject(color=GOLD, stroke_width=4.0).set_points_as_corners(traj_2d))
            target_rp = np.array([0.0, 0.0, -0.65]) @ R.T
            g.add(Dot([target_rp[0] * 0.95, 0.35 + target_rp[1] * 0.95, 0.0], radius=0.11, color=MINT))
            g.add(Dot(traj_2d[0], radius=0.095, color=CORAL))
            return g

        fs_obj = always_redraw(make_3d_func_space)
        self.add(fs_obj)
        self.play(az_tr.animate.set_value(0.35 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(fs_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Công thức chốt bài
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Thuật toán Gradient Boosting", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Âm gradient:  dᵢ = −∂L(yᵢ, uᵢ)/∂uᵢ  (MSE ⇒ yᵢ − uᵢ, MAE ⇒ sign).", GOLD, 20),
            ("• Khớp cây yếu:  T_k = argmin_T ∑ (dᵢ − T(xᵢ))².", CYAN, 20),
            ("• Cập nhật:  F_k(x) = F_{k−1}(x) + η · T_k(x)  với shrinkage η ∈ (0, 1).", MINT, 20),
            ("• Nền tảng của XGBoost, LightGBM, CatBoost trên dữ liệu bảng.", LAVENDER, 20),
            ("• Bài học 06-04 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
