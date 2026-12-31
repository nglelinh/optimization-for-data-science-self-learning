"""Manim 3D-neon reel (>= 3 min): Chapter 06-09 Quiz & Key Distinctions.
Lesson: 06-09 Quiz Gradient Descent (Step-size zones, Linear convergence, Exact LS vs SGD).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-09 ──────────────────────────────
# Worked quiz diagnostic: m = 2, L = 20, t = 1/L = 0.05
m_q, L_q = 2.0, 20.0
t_q = 1.0 / L_q                 # 0.05
contraction = 1.0 - m_q * t_q   # 0.90 -> at least 10% reduction per step
assert abs(t_q - 0.05) < 1e-12
assert abs(contraction - 0.9) < 1e-12
assert abs((1.0 - m_q / L_q) - 0.9) < 1e-12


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


class OptCh06Quiz(Scene):
    def construct(self):
        stars = make_starfield(90, seed=690)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · BÀI 06-09", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tổng Kết & Bẫy Trắc Nghiệm", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Ngưỡng 1/L vs 2/L · Co 1 − m/L · SGD & Exact LS", size=26, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): 3 vùng kích thước bước t trên parabol L-trơn (L = 1)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bẫy số 1 · Bước an toàn t ≤ 1/L vs Ngưỡng phân kỳ t ≥ 2/L", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Trên f(x) = ½Lx² (L = 1), cập nhật xₖ = (1 − tL)ᵏ x₀:", GOLD, 20),
            ("• t ≤ 1/L = 1.0:  giảm đơn điệu một phía theo Bổ đề Giảm.", MINT, 20),
            ("• 1/L < t < 2/L:  vẫn hội tụ nhưng dao động đổi dấu qua lại!", GOLD, 20),
            ("• t ≥ 2/L = 2.0:  dao động bật ra ngoài — PHÂN KỲ!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt1(x, y):
            return np.array([x * 1.15, -1.05 + y * 0.72, 0.0])

        xs = np.linspace(-2.2, 2.2, 70)
        parab = VMobject(color=TEAL, stroke_width=3.2).set_points_smoothly([pt1(x, 0.5 * x * x) for x in xs])
        ax1_x = Arrow(pt1(-2.3, 0), pt1(2.3, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        base1 = VGroup(ax1_x, parab)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        t_tr = ValueTracker(0.45)

        def make_step_zones():
            tv = t_tr.get_value()
            x = 1.5
            pts = [pt1(x, 0.5 * x * x)]
            for _ in range(7):
                x = x * (1.0 - tv)
                x_c = max(-2.2, min(2.2, x))
                pts.append(pt1(x_c, 0.5 * x_c * x_c))
            if tv <= 1.0:
                col, zone = MINT, "GIẢM ĐƠN ĐIỆU (t ≤ 1/L)"
            elif tv < 2.0:
                col, zone = GOLD, "DAO ĐỘNG HỘI TỤ (1/L < t < 2/L)"
            else:
                col, zone = CORAL, "PHÂN KỲ (t ≥ 2/L) ✗"
            poly = VMobject(color=col, stroke_width=3.4).set_points_as_corners(pts)
            d_end = Dot(pts[-1], radius=0.095, color=col)
            read = fit_readout(f"t·L = {tv:.2f}  ·  Hệ số (1−tL) = {1-tv:+.2f}  ·  [{zone}]", col)
            return VGroup(poly, d_end, read)

        sz_obj = always_redraw(make_step_zones)
        self.add(sz_obj)
        self.play(t_tr.animate.set_value(1.55), run_time=12.0, rate_func=smooth)
        self.wait(3.0)
        self.play(t_tr.animate.set_value(2.15), run_time=9.0, rate_func=smooth)
        self.wait(3.5)
        self.play(t_tr.animate.set_value(0.85), run_time=6.3, rate_func=smooth)
        self.wait(1.0)
        self.remove(sz_obj)
        self.play(FadeOut(Group(cap1, card1, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Chẩn đoán câu hỏi trắc nghiệm mẫu (m=2, L=20, t=1/L)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Câu mẫu · m = 2, L = 20, t = 1/L ⇒ Sai số giảm ≥ 10%/bước", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Câu hỏi mẫu: f lồi mạnh m = 2, L = 20, bước t = 1/L = 0.05:", GOLD, 20),
            ("• Hệ số co:  1 − mt = 1 − 2(0.05) = 1 − m/L = 0.90.", CYAN, 20),
            ("• Sau mỗi bước:  f(x⁽ᵏ⁺¹⁾) − f* ≤ 0.90 · (f(x⁽ᵏ⁾) − f*).", MINT, 20),
            ("• Kết luận: Sai số giảm ít nhất 10% mỗi vòng lặp (mẹo: 1/κ = m/L)!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        k_tr = ValueTracker(0.0)
        bar_bg = RoundedRectangle(width=4.8, height=0.55, corner_radius=0.12, fill_color="#0b242c", fill_opacity=0.9, stroke_color=CYAN, stroke_width=1.8).move_to([0, 0.85, 0])
        lbl_top = Text("Tỷ lệ sai số còn lại:  0.90ᵏ", font=SANS, font_size=21, color=CYAN).move_to([0, 1.65, 0])
        lbl_bot = Text("Phần sai số đã giảm được:  1 − 0.90ᵏ", font=SANS, font_size=20, color=MINT).move_to([0, -0.15, 0])
        bar_bg2 = RoundedRectangle(width=4.8, height=0.55, corner_radius=0.12, fill_color="#0b242c", fill_opacity=0.9, stroke_color=MINT, stroke_width=1.8).move_to([0, -0.75, 0])
        self.play(FadeIn(Group(bar_bg, bar_bg2, lbl_top, lbl_bot)), run_time=1.2)

        def make_quiz_bars():
            kv = k_tr.get_value()
            rem = 0.9 ** kv
            red = 1.0 - rem
            f1 = RoundedRectangle(width=max(0.08, 4.6 * rem), height=0.40, corner_radius=0.09, fill_color=CORAL, fill_opacity=0.88, stroke_width=0)
            f1.move_to(bar_bg.get_center()).align_to(bar_bg, LEFT).shift(RIGHT * 0.1)
            f2 = RoundedRectangle(width=max(0.08, 4.6 * red), height=0.40, corner_radius=0.09, fill_color=MINT, fill_opacity=0.88, stroke_width=0)
            f2.move_to(bar_bg2.get_center()).align_to(bar_bg2, LEFT).shift(RIGHT * 0.1)
            read = fit_readout(f"k = {kv:.1f}  ·  Còn lại = {rem*100:.1f}%  ·  Giảm = {red*100:.1f}%", GOLD)
            return VGroup(f1, f2, read)

        qb_obj = always_redraw(make_quiz_bars)
        self.add(qb_obj)
        self.play(k_tr.animate.set_value(12.0), run_time=18.0, rate_func=linear)
        self.wait(4.0)
        self.play(k_tr.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.play(k_tr.animate.set_value(10.0), run_time=8.4, rate_func=smooth)
        self.wait(1.0)
        self.remove(qb_obj)
        self.play(FadeOut(Group(cap2, card2, bar_bg, bar_bg2, lbl_top, lbl_bot)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Exact Line Search zíc-zắc trực giao vs SGD nhiễu O(p)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bẫy 3 & 4 · Exact Line Search trực giao vs SGD bước cố định", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Hai bẫy kinh điển khi chọn thuật toán:", GOLD, 20),
            ("• Exact LS: ∇f(x_{k+1})ᵀ ∇f(x_k) = 0 (góc 90°), vẫn zíc-zắc khi κ lớn!", CORAL, 20),
            ("• SGD chi phí O(p): bước cố định chỉ vào vùng lân cận nghiệm.", CYAN, 20),
            ("• Muốn SGD về đúng x*: cần ∑t_k = ∞ và ∑t_k² < ∞ (Robbins–Monro).", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        th_e = np.linspace(0, 2 * math.pi, 64)
        ell = VGroup()
        for c in (0.6, 1.3, 2.0):
            pts = [np.array([c * 1.15 * math.cos(t), 0.35 + c * 0.42 * math.sin(t), 0.0]) for t in th_e]
            ell.add(VMobject(color=TEAL, stroke_width=2.0, stroke_opacity=0.45).set_points_smoothly(pts))
        ball = Circle(radius=0.38, color=CYAN, fill_color=CYAN, fill_opacity=0.16, stroke_width=2.4).move_to([0, 0.35, 0])
        self.play(FadeIn(ell), FadeIn(ball), run_time=1.0)

        # Precompute Exact LS zig-zag on x^2 + 6*y^2
        els_pts = []
        px, py = -2.0, 0.72
        for _ in range(10):
            els_pts.append(np.array([px, 0.35 + py, 0.0]))
            gx, gy = 2 * px, 12 * py
            t_ex = (gx * gx + gy * gy) / (2 * gx * gx + 12 * gy * gy)
            px -= t_ex * gx
            py -= t_ex * gy
        els_pts.append(np.array([px, 0.35 + py, 0.0]))

        rng = np.random.default_rng(690)
        sgd_pts = [np.array([2.0, 0.35 - 0.72, 0.0])]
        sx, sy = 2.0, -0.72
        for _ in range(20):
            sx = sx * 0.80 + rng.normal(0, 0.14)
            sy = sy * 0.80 + rng.normal(0, 0.14)
            sgd_pts.append(np.array([sx, 0.35 + sy, 0.0]))

        s_tr = ValueTracker(0.0)

        def make_els_sgd():
            sv = s_tr.get_value()
            ie = min(len(els_pts) - 1, int(sv * (len(els_pts) - 1)))
            isg = min(len(sgd_pts) - 1, int(sv * (len(sgd_pts) - 1)))
            pe = els_pts[:ie + 1] if ie >= 1 else [els_pts[0], els_pts[0]]
            ps = sgd_pts[:isg + 1] if isg >= 1 else [sgd_pts[0], sgd_pts[0]]
            le = VMobject(color=GOLD, stroke_width=3.4).set_points_as_corners(pe)
            ls = VMobject(color=CYAN, stroke_width=2.8).set_points_as_corners(ps)
            de = Dot(pe[-1], radius=0.09, color=GOLD)
            ds = Dot(ps[-1], radius=0.09, color=CYAN)
            read = fit_readout(f"Exact LS (góc 90°): bước {ie}   |   SGD (nhiễu): bước {isg}", GOLD)
            return VGroup(le, ls, de, ds, read)

        es_obj = always_redraw(make_els_sgd)
        self.add(es_obj)
        self.play(s_tr.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(4.0)
        self.play(s_tr.animate.set_value(0.35), run_time=6.0, rate_func=smooth)
        self.play(s_tr.animate.set_value(1.0), run_time=7.6, rate_func=smooth)
        self.wait(1.0)
        self.remove(es_obj)
        self.play(FadeOut(Group(cap3, card3, ell, ball)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Hình học 3D — 3 đường tốc độ hội tụ O(1/k), O(1/k²), O(0.9ᵏ)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · So sánh O(1/k) vs O(1/k²) vs Tuyến tính O(ρᵏ)", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Ba tốc độ hội tụ cốt lõi trong Chương 06:", GOLD, 20),
            ("• Lồi + L-trơn:  O(1/k) — chậm, dưới tuyến tính.", CORAL, 20),
            ("• Tăng tốc Nesterov:  O(1/k²) — tối ưu cho hàm bậc nhất.", CYAN, 20),
            ("• Lồi mạnh m + L-trơn:  O((1 − m/L)ᵏ) — hội tụ tuyến tính cực nhanh!", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        ks = np.linspace(1.0, 20.0, 32)
        c1_3d = np.column_stack([(ks - 10.5) * 0.16, np.full_like(ks, -0.7), 1.8 / ks - 0.6])
        c2_3d = np.column_stack([(ks - 10.5) * 0.16, np.zeros_like(ks), 1.8 / (ks ** 2) - 0.6])
        c3_3d = np.column_stack([(ks - 10.5) * 0.16, np.full_like(ks, 0.7), 1.8 * (0.78 ** ks) - 0.6])

        def make_3d_rates():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.0, azim=az)
            g = VGroup()
            for arr, col in ((c1_3d, CORAL), (c2_3d, CYAN), (c3_3d, MINT)):
                rot = arr @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                g.add(VMobject(color=col, stroke_width=3.8).set_points_smoothly(pts2))
                g.add(Dot(pts2[-1], radius=0.085, color=col))
            return g

        rt_obj = always_redraw(make_3d_rates)
        self.add(rt_obj)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(rt_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~25s): Bảng tra nhanh 4 điểm chốt bài
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bảng tra nhanh Chương 06", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Tốc độ:  Lồi O(1/k)  |  Nesterov O(1/k²)  |  Lồi mạnh O((1−m/L)ᵏ).", GOLD, 20),
            ("• Kích thước bước:  t ≤ 1/L (đơn điệu),  t < 2/L (ổn định),  t ≥ 2/L (nổ).", CYAN, 20),
            ("• SGD:  chi phí O(p), cần ∑t_k = ∞ & ∑t_k² < ∞ để hội tụ chính xác.", MINT, 20),
            ("• Exact LS:  ∇f(x_{k+1})ᵀ∇f(x_k) = 0 nên vẫn đi zíc-zắc khi κ lớn.", LAVENDER, 20),
            ("• Bài học 06-09 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
