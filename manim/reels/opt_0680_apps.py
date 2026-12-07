"""Manim 3D-neon reel (>= 3 min): Chapter 06-08 Applications & Recent Developments.
Lesson: 06-08 Edge of Stability, Lion (Sign Momentum), and Schedule-Free Optimization.
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-08 ──────────────────────────────
# u = (0.01, -10.0)^T, eta = 0.1
u_vec = np.array([0.01, -10.0])
eta = 0.1
dx_gd = -eta * u_vec                 # [-0.001, +1.000]
dx_lion = -eta * np.sign(u_vec)      # [-0.1, +0.1]
assert np.allclose(dx_gd, [-0.001, 1.0])
assert np.allclose(dx_lion, [-0.1, 0.1])
assert np.max(np.abs(np.sign(u_vec))) == 1.0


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


class OptCh06Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=680)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-08", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Phát Triển Gần Đây (2021–2026)", size=41, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Edge of Stability · Lion · Schedule-Free", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Edge of Stability — λ_max tiến tới & dao động quanh 2/η
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Mép ổn định (EoS) · Độ sắc nét λ_max tăng chạm ngưỡng 2/η", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Cohen et al. (ICLR 2021) — Mạng nơ-ron sâu thật:", GOLD, 20),
            ("• Định lý cổ điển: bước cố định η < 2/L mới giảm đơn điệu.", WHITE, 20),
            ("• Thực tế: λ_max(∇²L) tự tăng lên chạm đúng mép 2/η và dao động!", CORAL, 20),
            ("• Mất mát dao động ngắn hạn nhưng vẫn giảm về dài hạn.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(t_norm, val):
            px = -2.3 + t_norm * 4.6
            py = -1.35 + val * 3.55
            return np.array([px, py, 0.0])

        ax1_x = Arrow(pt1(0, 0), pt1(1.04, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, 0), pt1(0, 1.05), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ceil_line = DashedLine(pt1(0, 0.72), pt1(1.0, 0.72), color=GOLD, stroke_width=2.6)
        ceil_lbl = Text("Ngưỡng 2/η", font=SANS, font_size=16, color=GOLD).next_to(ceil_line, UP, buff=0.06).align_to(ceil_line, RIGHT)
        base1 = VGroup(ax1_x, ax1_y, ceil_line, ceil_lbl)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        p_tr = ValueTracker(0.03)

        def eos_sharpness(s):
            if s < 0.35:
                return 0.18 + (0.72 - 0.18) * (s / 0.35) ** 0.8
            return 0.72 + 0.055 * math.sin(38.0 * (s - 0.35))

        def eos_loss(s):
            base = 0.85 * math.exp(-1.9 * s) + 0.08
            if s < 0.35:
                return base
            return base + 0.045 * abs(math.sin(38.0 * (s - 0.35)))

        def make_eos_plot():
            pv = p_tr.get_value()
            ts = np.linspace(0.0, pv, 48)
            pts_s = [pt1(s, eos_sharpness(s)) for s in ts]
            pts_l = [pt1(s, eos_loss(s)) for s in ts]
            cs = VMobject(color=CORAL, stroke_width=3.6).set_points_smoothly(pts_s)
            cl = VMobject(color=MINT, stroke_width=3.2).set_points_smoothly(pts_l)
            ds = Dot(pts_s[-1], radius=0.085, color=CORAL)
            dl = Dot(pts_l[-1], radius=0.085, color=MINT)
            mode = "MÉP ỔN ĐỊNH (λ_max ≈ 2/η)" if pv >= 0.35 else "PHA TĂNG SẮC NÉT"
            read = fit_readout(f"Bước {int(pv*1000):4d}  ·  [{mode}]", GOLD if pv >= 0.35 else CYAN)
            return VGroup(cs, cl, ds, dl, read)

        eos_obj = always_redraw(make_eos_plot)
        self.add(eos_obj)
        self.play(p_tr.animate.set_value(1.0), run_time=19.0, rate_func=linear)
        self.wait(3.5)
        self.play(p_tr.animate.set_value(0.35), run_time=5.0, rate_func=smooth)
        self.play(p_tr.animate.set_value(1.0), run_time=6.3, rate_func=smooth)
        self.wait(1.0)
        self.remove(eos_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Lion (Sign Momentum) vs GD chuẩn trên u = (0.01, -10.0)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Lion (NeurIPS 2023) · Cập nhật theo dấu sign(u) ∈ {−1, +1}ⁿ", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Ví dụ bài học · u = (0.01, −10.0)ᵀ,  tốc độ học η = 0.1:", GOLD, 20),
            ("• GD chuẩn (ℓ₂):  Δx_GD = (−0.001, +1.000)ᵀ — lệch nhau 1.000 lần!", CORAL, 20),
            ("• Lion (ℓ∞):  Δx_Lion = −0.1·sign(u) = (−0.1, +0.1)ᵀ — đều đặn!", MINT, 20),
            ("• Tiết kiệm 50% bộ nhớ trạng thái so với AdamW (chỉ 1 buffer m).", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x1, x2):
            return np.array([x1 * 2.0, -0.45 + x2 * 2.1, 0.0])

        ax2_x = Arrow(pt2(-1.15, 0), pt2(1.15, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax2_y = Arrow(pt2(0, -0.4), pt2(0, 1.25), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        box_linf = Square(side_length=0.2 * 2.05, color=MINT, fill_color=MINT, fill_opacity=0.14, stroke_width=2.4).move_to(pt2(0, 0))
        self.play(FadeIn(Group(ax2_x, ax2_y, box_linf)), run_time=1.0)

        t_tr = ValueTracker(0.0)

        def make_lion_vs_gd():
            tv = t_tr.get_value()
            g_end = pt2(-0.001 * tv, 1.0 * tv)
            l_end = pt2(-0.1 * 4.0 * tv, 0.1 * 4.0 * tv)  # scaled 4x for clarity of direction, readout shows exact
            arr_gd = Arrow(pt2(0, 0), g_end, buff=0, color=CORAL, stroke_width=4.0)
            arr_li = Arrow(pt2(0, 0), l_end, buff=0, color=MINT, stroke_width=4.0)
            d_gd = Dot(g_end, radius=0.085, color=CORAL)
            d_li = Dot(l_end, radius=0.085, color=MINT)
            read = fit_readout(f"t={tv:.2f}  ·  GD=({-0.001*tv:+.3f}, {1.0*tv:+.3f})  |  Lion=({-0.1*tv:+.2f}, {0.1*tv:+.2f})", GOLD)
            return VGroup(arr_gd, arr_li, d_gd, d_li, read)

        lg_obj = always_redraw(make_lion_vs_gd)
        self.add(lg_obj)
        self.play(t_tr.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(4.5)
        self.play(t_tr.animate.set_value(0.25), run_time=7.0, rate_func=smooth)
        self.play(t_tr.animate.set_value(1.0), run_time=10.1, rate_func=smooth)
        self.wait(3.0)
        self.remove(lg_obj)
        self.play(FadeOut(Group(cap2, card2, ax2_x, ax2_y, box_linf)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Schedule-Free Optimization (NeurIPS 2024)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Schedule-Free (NeurIPS 2024) · Bám biên Pareto không cần biết trước T", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Defazio et al. — Bỏ hoàn toàn lịch Cosine Decay:", GOLD, 20),
            ("• Cosine decay phải đoán trước tổng số bước T; dừng sớm sẽ kém.", CORAL, 20),
            ("• Schedule-Free nội suy hai chuỗi (cập nhật z_t, trung bình x_t).", CYAN, 20),
            ("• Tự động bám sát đường biên Pareto tại mọi thời điểm dừng!", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(t_norm, loss):
            px = -2.3 + t_norm * 4.6
            py = -1.4 + loss * 3.6
            return np.array([px, py, 0.0])

        ax3_x = Arrow(pt3(0, 0), pt3(1.04, 0), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, 0), pt3(0, 1.04), buff=0, color=WHITE, stroke_opacity=0.4, stroke_width=2.0)
        self.play(FadeIn(Group(ax3_x, ax3_y)), run_time=1.0)

        s_tr = ValueTracker(0.05)

        def make_sched_free():
            sv = s_tr.get_value()
            ts = np.linspace(0.0, sv, 45)
            pts_cos1 = [pt3(s, 0.85 * math.exp(-1.5 * s) + 0.12 * (1 - s)) for s in ts]
            pts_sf = [pt3(s, 0.82 * math.exp(-3.1 * s) + 0.05) for s in ts]
            c_cos = VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly(pts_cos1)
            c_sf = VMobject(color=MINT, stroke_width=4.0).set_points_smoothly(pts_sf)
            d_cos = Dot(pts_cos1[-1], radius=0.085, color=CORAL)
            d_sf = Dot(pts_sf[-1], radius=0.095, color=MINT)
            read = fit_readout(f"Thời gian t={sv*100:.0f}%  ·  Cosine={0.85*math.exp(-1.5*sv)+0.12*(1-sv):.3f}  |  Schedule-Free={0.82*math.exp(-3.1*sv)+0.05:.3f}", GOLD)
            return VGroup(c_cos, c_sf, d_cos, d_sf, read)

        sf_obj = always_redraw(make_sched_free)
        self.add(sf_obj)
        self.play(s_tr.animate.set_value(1.0), run_time=19.0, rate_func=smooth)
        self.wait(4.0)
        self.play(s_tr.animate.set_value(0.35), run_time=7.0, rate_func=smooth)
        self.play(s_tr.animate.set_value(1.0), run_time=7.6, rate_func=smooth)
        self.wait(1.0)
        self.remove(sf_obj)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_y)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — Thung lũng Edge of Stability & Dòng đa tạp
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Quỹ đạo nảy qua vách hẻm núi dọc đa tạp cực tiểu", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Cơ chế Arora, Li & Panigrahi (ICML 2022):", GOLD, 20),
            ("• Sau khi chạm mép 2/η, quỹ đạo dao động ngang qua vách hẻm núi.", CYAN, 20),
            ("• Đồng thời trượt dọc theo đa tạp cực tiểu để giảm độ sắc nét!", MINT, 20),
            ("• Lý thuyết Chương 06 là nền phóng để hiểu các bộ tối ưu hiện đại.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        xs_v = np.linspace(-1.4, 1.4, 28)

        def make_3d_valley():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.0, azim=az)
            g = VGroup()
            for y_off, col in ((-0.7, CYAN), (0.0, MINT), (0.7, LAVENDER)):
                pts3 = np.column_stack([xs_v, np.full_like(xs_v, y_off), 0.7 * xs_v ** 2 - 0.65 + 0.12 * y_off])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                g.add(VMobject(color=col, stroke_width=2.8, stroke_opacity=0.75).set_points_smoothly(pts2))
            # Bouncing EoS trajectory along valley
            b_pts3 = np.array([
                [((-1) ** k) * (0.95 - 0.06 * k), -1.0 + 0.2 * k, 0.7 * (0.95 - 0.06 * k) ** 2 - 0.65]
                for k in range(11)
            ])
            b_rot = b_pts3 @ R.T
            b_pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in b_rot]
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(b_pts2))
            g.add(Dot(b_pts2[-1], radius=0.095, color=GOLD))
            return g

        val_obj = always_redraw(make_3d_valley)
        self.add(val_obj)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(val_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Công thức chốt bài
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Xu hướng Tối ưu hóa Hiện đại", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Edge of Stability:  λ_max(∇²L) dao động ổn định quanh ngưỡng 2/η.", GOLD, 20),
            ("• Lion:  θ_t = θ_{t−1} − η · sign(β₁m_{t−1} + (1−β₁)g_t)  (chuẩn ℓ∞).", CYAN, 20),
            ("• Schedule-Free:  nội suy trung bình thay thế hoàn toàn lịch cosine.", MINT, 20),
            ("• Thực hành:  đo λ_max bằng power iteration; ưu tiên AdamW / Lion.", LAVENDER, 20),
            ("• Bài học 06-08 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
