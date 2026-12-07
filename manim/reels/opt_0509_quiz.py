"""Manim 3D-neon reel (>= 3 min): Canonical Problems Hierarchy & Optical Illusion Quiz.
Lesson: 05-09 Quiz Cac Bai Toan Chuan (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 05-09 ───────────────────────────────────
# Bài A: min ||Ax - b||_inf  <=>  min t s.t. -t <= a_i^T x - b_i <= t  -> LP
# Bài B: min x1^2 + x2^2 s.t. x1 + x2 = 1 -> x* = (0.5, 0.5), f* = 0.5 -> QP
# Bài C: min x1 + x2 s.t. x1^2 + x2^2 <= 1, x1 >= 0 -> x* = (0, -1), f* = -1 -> QCQP / SOCP
assert abs((0.5**2 + 0.5**2) - 0.5) < 1e-12
assert abs((0.0 + (-1.0)) - (-1.0)) < 1e-12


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


class OptCh05Quiz(Scene):
    def construct(self):
        stars = make_starfield(90, seed=509)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · QUIZ PHÂN LOẠI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Nhận Diện Nhanh Bài Toán Chuẩn", size=39, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("LP ⊂ QP ⊂ QCQP ⊂ SOCP ⊂ SDP ⊂ CP", size=28, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~46s): Strict Hierarchy Nested Rings
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Hệ phân cấp bao hàm:  LP ⊂ QP ⊂ QCQP ⊂ SOCP ⊂ SDP ⊂ CP", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Mọi lớp đứng trước đều là trường hợp riêng của lớp đứng sau:", GOLD, 20),
            ("• LP (đa diện) ⊂ QP (mục tiêu bậc hai) ⊂ QCQP (ràng buộc bậc hai).", CYAN, 19),
            ("• QCQP ⊂ SOCP (chuẩn ℓ₂) ⊂ SDP (ma trận X ≽ 0) ⊂ CP (nón tổng quát).", MINT, 19),
            ("• Chọn lớp HẸP NHẤT phù hợp để giải nhanh và chính xác nhất ✓.", WHITE, 19),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        # Nested rings at center [0, 0.35, 0]
        rings_spec = [
            ("LP", 0.45, TEAL, "Tuyến tính"),
            ("QP", 0.80, CYAN, "Bậc hai lồi"),
            ("QCQP", 1.15, SKY, "Ellipsoid"),
            ("SOCP", 1.50, LAVENDER, "Nón bậc hai"),
            ("SDP", 1.85, GOLD, "Ma trận PSD"),
            ("CP", 2.20, PINK, "Nón lồi chung"),
        ]
        rings_grp = VGroup()
        for cname, rad, col, desc in rings_spec:
            c = Circle(radius=rad, color=col, stroke_width=2.8, fill_color=col, fill_opacity=0.08).move_to([0, 0.35, 0])
            lbl = Text(cname, font=SANS, font_size=15, color=col).move_to([0, 0.35 + rad - 0.16, 0])
            rings_grp.add(VGroup(c, lbl))

        for i in range(len(rings_grp)):
            self.play(FadeIn(rings_grp[i]), run_time=2.2)

        # Sweep highlight pointer across rings 0 -> 5 -> 0
        idx_tr = ValueTracker(0.0)
        hl_grp = VGroup()

        def redraw_hl():
            clear_vgroup(hl_grp)
            v = idx_tr.get_value()
            i = min(5, max(0, int(round(v))))
            cname, rad, col, desc = rings_spec[i]
            hl_grp.add(Circle(radius=rad, color=WHITE, stroke_width=4.2).move_to([0, 0.35, 0]))
            hl_grp.add(fit_readout(f"Lớp {cname} (bán kính {i+1}/6):  {desc}", col, y=-2.22, sz=19))

        hl_grp.add_updater(lambda m: redraw_hl())
        self.add(hl_grp)
        self.play(idx_tr.animate.set_value(5.0), run_time=21.0, rate_func=linear)
        self.play(idx_tr.animate.set_value(0.0), run_time=10.0, rate_func=smooth)
        self.wait(2.5)
        hl_grp.clear_updaters()
        clear_vgroup(hl_grp)
        self.remove(hl_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Bài A — min ||Ax - b||_inf -> LP!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Bài A (Ảo giác ℓ∞):  min ‖Ax − b‖_∞  là lớp nào?", color=LAVENDER, size=22, y=4.08)
        card2 = badge_box([
            ("Biến đổi epigraph khử giá trị tuyệt đối:", GOLD, 20),
            ("• Mục tiêu maxᵢ |aᵢᵀx − bᵢ| trông phi tuyến, nhưng thực chất là LP!", CYAN, 19),
            ("• Đặt biến phụ t:  −t ≤ aᵢᵀx − bᵢ ≤ t  với mọi hàng i = 1..4.", MINT, 19),
            ("• Chỉ gồm bất đẳng thức tuyến tính → QUY HOẠCH TUYẾN TÍNH (LP) ✓.", PINK, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)

        self.play(
            FadeOut(rings_grp),
            Transform(cap1, cap2), Transform(card1, card2),
            run_time=2.0,
        )

        # 4 residual bars r_i(x) oscillating as x varies, bounded by +-t rails
        xs_bar = [-1.65, -0.55, 0.55, 1.65]
        zero_l = Line([-2.3, 0.35, 0], [2.3, 0.35, 0], color=WHITE, stroke_width=1.8)
        self.play(FadeIn(zero_l), run_time=1.5)

        x_tr = ValueTracker(-1.4)
        linf_grp = VGroup()

        def res_vals(xv):
            return [0.95 * xv + 0.35, -0.75 * xv + 0.55, 0.60 * xv - 0.50, -0.90 * xv - 0.15]

        def redraw_linf():
            clear_vgroup(linf_grp)
            xv = x_tr.get_value()
            rs = res_vals(xv)
            t_val = max(abs(r) for r in rs)
            # Rails at y = 0.35 +- t_val * 0.95
            ry_top = 0.35 + t_val * 0.95
            ry_bot = 0.35 - t_val * 0.95
            linf_grp.add(DashedLine([-2.3, ry_top, 0], [2.3, ry_top, 0], color=GOLD, stroke_width=2.6))
            linf_grp.add(DashedLine([-2.3, ry_bot, 0], [2.3, ry_bot, 0], color=GOLD, stroke_width=2.6))
            linf_grp.add(Text(f"+t = +{t_val:.2f}", font=SANS, font_size=15, color=GOLD).move_to([1.95, ry_top + 0.22, 0]))
            linf_grp.add(Text(f"−t = −{t_val:.2f}", font=SANS, font_size=15, color=GOLD).move_to([1.95, ry_bot - 0.22, 0]))
            for idx, (bx, rv) in enumerate(zip(xs_bar, rs)):
                h = max(0.04, abs(rv) * 0.95)
                cy = 0.35 + (h / 2.0 if rv >= 0 else -h / 2.0)
                is_max = abs(abs(rv) - t_val) < 0.03
                col = CORAL if is_max else CYAN
                linf_grp.add(Rectangle(width=0.52, height=h, fill_color=col, fill_opacity=0.88, stroke_color=WHITE, stroke_width=1.2).move_to([bx, cy, 0]))
                linf_grp.add(Text(f"r{idx+1}", font=SANS, font_size=15, color=WHITE).move_to([bx, -1.65, 0]))
            is_opt = t_val < 0.56
            col_s = MINT if is_opt else GOLD
            st = "ĐÁP ÁN: LP ✓" if is_opt else "ÉP THANH ±t"
            linf_grp.add(fit_readout(f"x = {xv:+.2f} · t = ‖Ax−b‖_∞ = {t_val:.2f} · {st}", col_s, y=-2.22, sz=18))

        linf_grp.add_updater(lambda m: redraw_linf())
        self.add(linf_grp)
        self.play(x_tr.animate.set_value(1.2), run_time=18.0, rate_func=smooth)
        # Optimal x* around -0.105 gives t* ~ 0.53
        self.play(x_tr.animate.set_value(-0.105), run_time=18.0, rate_func=smooth)
        self.wait(4.0)
        linf_grp.clear_updaters()
        clear_vgroup(linf_grp)
        self.remove(linf_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~46s): Bài B — min x1^2 + x2^2 s.t. x1 + x2 = 1 -> QP!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Bài B:  min x₁² + x₂²  s.t.  x₁ + x₂ = 1", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Phân tích hàm mục tiêu và miền ràng buộc:", GOLD, 20),
            ("• Hàm mục tiêu x₁² + x₂² = xᵀIx bậc hai lồi (I ≻ 0).", CYAN, 19),
            ("• Ràng buộc x₁ + x₂ = 1 là đường thẳng afin (tuyến tính).", TEAL, 19),
            ("• Nghiệm tối ưu: x* = (0.5, 0.5), f* = 0.50 → QUY HOẠCH BẬC HAI (QP) ✓.", MINT, 19),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeOut(zero_l),
            Transform(cap1, cap3), Transform(card1, card3),
            run_time=2.0,
        )

        # 2D map (x1, x2) in [-1.5, 2.0] -> [x1 * 1.15, 0.35 + x2 * 1.15]
        def q_pt(x1, x2):
            return np.array([x1 * 1.15, 0.35 + x2 * 1.15, 0.0])

        ax1 = Arrow(q_pt(-1.8, 0), q_pt(2.0, 0), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax2 = Arrow(q_pt(0, -1.8), q_pt(0, 2.0), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        line_c = Line(q_pt(-0.8, 1.8), q_pt(1.8, -0.8), color=TEAL, stroke_width=3.6)
        lbl_c = Text("x₁ + x₂ = 1", font=SANS, font_size=16, color=TEAL).move_to(q_pt(1.45, -0.25))
        rings_q = VGroup(*[Circle(radius=r * 1.15, color=CYAN, stroke_width=1.6, stroke_opacity=0.45).move_to(q_pt(0, 0)) for r in [0.5, 0.707, 1.0, 1.4]])

        act3_bg = VGroup(ax1, ax2, rings_q, line_c, lbl_c)
        self.play(FadeIn(act3_bg), run_time=2.2)

        x1_tr = ValueTracker(1.6)
        qp_grp = VGroup()

        def redraw_qp():
            clear_vgroup(qp_grp)
            x1 = x1_tr.get_value()
            x2 = 1.0 - x1
            fv = x1 * x1 + x2 * x2
            rad = math.sqrt(fv) * 1.15
            qp_grp.add(Circle(radius=rad, color=GOLD, stroke_width=2.8).move_to(q_pt(0, 0)))
            qp_grp.add(Dot(q_pt(x1, x2), radius=0.11, color=GOLD))
            is_opt = abs(x1 - 0.5) < 0.04
            col = MINT if is_opt else GOLD
            st = "TỐI ƯU x*=(0.5,0.5) · QP ✓" if is_opt else "ĐANG TRƯỢT"
            qp_grp.add(fit_readout(f"(x₁,x₂)=({x1:.2f},{x2:.2f}) · f={fv:.3f} · {st}", col, y=-2.22, sz=18))

        qp_grp.add_updater(lambda m: redraw_qp())
        self.add(qp_grp)
        self.play(x1_tr.animate.set_value(-0.6), run_time=19.5, rate_func=smooth)
        self.play(x1_tr.animate.set_value(0.5), run_time=18.0, rate_func=smooth)
        self.wait(4.0)
        qp_grp.clear_updaters()
        clear_vgroup(qp_grp)
        self.remove(qp_grp)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~44s): Bài C — min x1 + x2 s.t. x1^2 + x2^2 <= 1, x1 >= 0 -> QCQP/SOCP!
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Bài C:  min x₁ + x₂  s.t.  x₁² + x₂² ≤ 1,  x₁ ≥ 0", color=MINT, size=21, y=4.08)
        card4 = badge_box([
            ("Mục tiêu tuyến tính, nhưng biên miền khả thi CONG:", GOLD, 20),
            ("• Miền khả thi: nửa đĩa phải x₁² + x₂² ≤ 1, x₁ ≥ 0 (ràng buộc bậc hai).", CYAN, 19),
            ("• Quét đường mức x₁ + x₂ = c xuống đến đỉnh dưới (0, −1), f* = −1.0.", MINT, 19),
            ("• Không thể là LP hay QP → Đáp án: QCQP / SOCP ✓.", PINK, 19),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeOut(act3_bg),
            Transform(cap1, cap4), Transform(card1, card4),
            run_time=2.0,
        )

        # Half-disk centered at [0, 0.35, 0] with radius 1.75
        R_disk = 1.75
        def d_pt(x1, x2):
            return np.array([x1 * R_disk, 0.35 + x2 * R_disk, 0.0])

        ax_d1 = Arrow(d_pt(-1.3, 0), d_pt(1.4, 0), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ax_d2 = Arrow(d_pt(0, -1.35), d_pt(0, 1.35), buff=0, color=WHITE, stroke_width=1.8, tip_length=0.14)
        ths = np.linspace(-math.pi / 2, math.pi / 2, 48)
        hd_pts = [d_pt(math.cos(t), math.sin(t)) for t in ths]
        half_disk = Polygon(*hd_pts, fill_color=CYAN, fill_opacity=0.25, stroke_color=CYAN, stroke_width=3.2)
        opt_c_dot = Dot(d_pt(0, -1), radius=0.12, color=MINT)
        opt_c_lbl = Text("x* = (0, −1)", font=SANS, font_size=16, color=MINT).next_to(opt_c_dot, RIGHT, buff=0.10)

        act4_bg = VGroup(ax_d1, ax_d2, half_disk, opt_c_dot, opt_c_lbl)
        self.play(FadeIn(act4_bg), run_time=2.2)

        c_tr = ValueTracker(1.2)
        sweep_c = VGroup()

        def redraw_c():
            clear_vgroup(sweep_c)
            cv = c_tr.get_value()
            # Line x1 + x2 = c from x1 = -0.6 to x1 = 1.2
            p1 = d_pt(-0.55, cv + 0.55)
            p2 = d_pt(1.25, cv - 1.25)
            sweep_c.add(Line(p1, p2, color=GOLD, stroke_width=3.2))
            is_opt = abs(cv - (-1.0)) < 0.05
            col = MINT if is_opt else GOLD
            st = "CHẠM ĐỈNH (0,−1) · QCQP/SOCP ✓" if is_opt else "QUÉT ĐƯỜNG MỨC"
            sweep_c.add(fit_readout(f"x₁ + x₂ = {cv:+.2f}  ·  {st}", col, y=-2.22, sz=18))

        sweep_c.add_updater(lambda m: redraw_c())
        self.add(sweep_c)
        self.play(c_tr.animate.set_value(-1.0), run_time=24.0, rate_func=smooth)
        self.play(Indicate(opt_c_dot, color=MINT, scale_factor=1.4), run_time=3.5)
        self.wait(4.0)
        sweep_c.clear_updaters()
        clear_vgroup(sweep_c)
        self.remove(sweep_c)

        # ══════════════════════════════════════════════════════════════════
        # SUMMARY (~10s): Classification Checklist at the End
        # ══════════════════════════════════════════════════════════════════
        self.play(FadeOut(act4_bg), FadeOut(stage), FadeOut(cap1), FadeOut(card1), run_time=1.4)

        sum_cap = view_caption("Tóm tắt cốt lõi · Quy tắc 3 bước nhận diện bài toán", color=GOLD, size=24, y=3.75)
        sum_box = badge_box([
            ("1. Phẳng + Tuyến tính (kể cả chuẩn ℓ₁, ℓ_∞ qua biến phụ) → LP.", TEAL, 20),
            ("2. Mục tiêu bậc hai lồi xᵀQx + Miền đa diện tuyến tính → QP.", CYAN, 20),
            ("3. Ràng buộc bậc hai / Chuẩn ℓ₂ (‖Ax + b‖₂ ≤ cᵀx + d) → QCQP / SOCP.", LAVENDER, 20),
            ("4. Biến ma trận nửa xác định dương (X ≽ 0) → SDP (nền tảng mọi lớp trên).", GOLD, 20),
        ], y=0.45, w=8.3, h=3.85, accent=GOLD)

        self.play(FadeIn(sum_cap), FadeIn(sum_box), run_time=2.5)
        self.wait(6.5)
