"""Manim 3D-neon reel (>= 3 min): Chapter 00 Synthesis & 4-Pillar Diagnostic Review for Quiz.
Lesson: 00-06 Quiz Basic Concepts (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-06 Quiz diagnostic problem ───────────
# min f(x1, x2) = 0.5*(x1^2 + 4*x2^2) - 2*x1 - 8*x2  s.t. x1+x2 <= 4, x1>=0, x2>=0
def f_diag(x1, x2):
    return 0.5 * (x1 ** 2 + 4.0 * x2 ** 2) - 2.0 * x1 - 8.0 * x2


def grad_diag(x1, x2):
    return np.array([x1 - 2.0, 4.0 * x2 - 8.0])


H_DIAG = np.array([[1.0, 0.0], [0.0, 4.0]])
EIGS = np.linalg.eigvalsh(H_DIAG)
X_STAR = np.array([2.0, 2.0])
F_STAR = f_diag(2.0, 2.0)
assert np.allclose(grad_diag(2.0, 2.0), [0.0, 0.0])
assert np.allclose(EIGS, [1.0, 4.0])
assert abs(F_STAR - (-10.0)) < 1e-12
assert X_STAR[0] >= 0 and X_STAR[1] >= 0 and abs(X_STAR[0] + X_STAR[1] - 4.0) < 1e-12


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


class OptCh00QuizReview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=106)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~37s): 4-Pillar Diagnostic Problem Setup (Contours + Triangle)
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · 00-06 TỔNG HỢP & ÔN TẬP TRẮC NGHIỆM", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tổng Hợp Chương 00", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Bài Toán Chẩn Đoán 4 Trụ Cột", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("min ½(x₁² + 4x₂²) − 2x₁ − 8x₂  với  x₁ + x₂ ≤ 4, x₁, x₂ ≥ 0", color=SKY, size=23, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        card1 = badge_box([
            ("Trước khi làm 25 câu trắc nghiệm, kiểm tra cả 4 trụ cột:", GOLD, 22),
            ("• Hàm mục tiêu bậc hai có đường mức hình elip tâm x* = (2, 2)ᵀ.", CYAN, 21),
            ("• Miền ràng buộc D: tam giác đóng đỉnh (0,0), (4,0), (0,4).", MINT, 21),
            ("• Câu hỏi: đáy elip nằm TRONG, TRÊN BIÊN hay NGOÀI tam giác D?", PINK, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=1.8)

        def pt(x1, x2):
            # x1, x2 in [-0.4, 4.6] -> [-2.25, 2.25]
            px = -2.25 + (x1 + 0.4) / 5.0 * 4.5
            py = -2.05 + (x2 + 0.4) / 5.0 * 4.5
            return np.array([px, py, 0.0])

        ax_h = Line(pt(-0.3, 0), pt(4.5, 0), color=WHITE, stroke_opacity=0.30, stroke_width=1.6)
        ax_v = Line(pt(0, -0.3), pt(0, 4.5), color=WHITE, stroke_opacity=0.30, stroke_width=1.6)
        tri = Polygon(pt(0, 0), pt(4, 0), pt(0, 4), color=MINT, fill_color=MINT, fill_opacity=0.14, stroke_width=3.2)
        tri_lbl = Text("Miền compact D", font=SANS, font_size=19, color=MINT).move_to(pt(1.15, 0.65))
        hyp_lbl = Text("Biên x₁ + x₂ = 4", font=SANS, font_size=18, color=GOLD).move_to(pt(1.30, 3.88))

        # Elliptical contours centered at (2, 2): 0.5*(dx^2 + 4*dy^2) = c -> dx^2/(2c) + dy^2/(c/2) = 1
        sc_xy = 4.5 / 5.0  # 0.9 per unit
        contours = VGroup()
        for c_val in (0.4, 1.2, 2.5, 4.5):
            rx = math.sqrt(2.0 * c_val) * sc_xy
            ry = math.sqrt(0.5 * c_val) * sc_xy
            contours.add(Ellipse(width=2 * rx, height=2 * ry, color=CYAN, stroke_width=2.2, stroke_opacity=0.60).move_to(pt(2, 2)))

        self.play(Create(ax_h), Create(ax_v), Create(tri), FadeIn(tri_lbl), FadeIn(hyp_lbl), run_time=2.5)
        self.play(LaggedStart(*[Create(e) for e in contours], lag_ratio=0.25), run_time=3.5)

        # Sweep level-set ring pulse inward toward (2, 2)
        c_tr = ValueTracker(4.5)

        def make_level_scan():
            cv = c_tr.get_value()
            rx = math.sqrt(2.0 * cv) * sc_xy
            ry = math.sqrt(0.5 * cv) * sc_xy
            el = Ellipse(width=2 * rx, height=2 * ry, color=PINK, stroke_width=4.0).move_to(pt(2, 2))
            f_v = -10.0 + cv
            st = Text(f"Đường mức f(x₁, x₂) = {f_v:.2f}  (đang thu về tâm elip...)", font=SANS, font_size=20, color=PINK).move_to([0, 3.00, 0])
            if st.width > 5.5:
                st.scale_to_fit_width(5.5)
            return VGroup(el, st)

        scan_dyn = always_redraw(make_level_scan)
        self.add(scan_dyn)
        self.play(c_tr.animate.set_value(0.08), run_time=12.0, rate_func=smooth)
        self.wait(5.0)
        self.play(c_tr.animate.set_value(3.0), run_time=5.0, rate_func=smooth)
        self.play(c_tr.animate.set_value(0.08), run_time=5.5, rate_func=smooth)

        self.remove(scan_dyn)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Steps 1 & 2 — Gradient = 0 & Hessian Eigenvalues (1, 4)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 1 & 2 · Giải tích (∇f = 0) + ĐSTT (Hessian H ≻ 0)", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Kiểm tra điều kiện bậc 1 và bậc 2:", GOLD, 23),
            ("• Bước 1 (Giải tích): ∇f = (x₁ − 2, 4x₂ − 8)ᵀ = 0 ⇒ x* = (2, 2)ᵀ.", CYAN, 21),
            ("• Bước 2 (ĐSTT): H = diag(1, 4) ⇒ λ₁ = 1 > 0, λ₂ = 4 > 0.", MINT, 21),
            ("• H xác định dương (H ≻ 0) ⇒ lồi mạnh, cực tiểu toàn cục duy nhất!", PINK, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Draw negative gradient vectors around (2, 2) pointing inward
        sample_pts = [(0.5, 0.8), (3.5, 1.0), (0.6, 3.2), (3.2, 3.0), (1.0, 2.0), (2.0, 0.7)]
        g_arrows = VGroup()
        for sx, sy in sample_pts:
            g_v = -grad_diag(sx, sy)
            g_v = g_v / np.linalg.norm(g_v) * 0.65
            p0 = pt(sx, sy)
            p1 = pt(sx + g_v[0], sy + g_v[1])
            g_arrows.add(Arrow(p0, p1, buff=0, color=GOLD, stroke_width=3.6))

        star_dot = Dot(pt(2, 2), radius=0.13, color=GOLD)
        star_lbl = Text("x* = (2, 2)ᵀ", font=SANS, font_size=21, color=GOLD).next_to(star_dot, UP + RIGHT, buff=0.14)
        self.play(LaggedStart(*[GrowArrow(a) for a in g_arrows], lag_ratio=0.15), run_time=3.5)
        self.play(FadeIn(star_dot, scale=1.5), FadeIn(star_lbl), run_time=1.8)

        # Highlight principal curvature axes (λ1=1 horizontal, λ2=4 vertical)
        ax_l1 = Arrow(pt(2, 2), pt(3.2, 2), buff=0, color=CYAN, stroke_width=5.2)
        ax_l2 = Arrow(pt(2, 2), pt(2, 3.2), buff=0, color=PINK, stroke_width=5.2)
        l1_t = Text("λ₁ = 1", font=SANS, font_size=19, color=CYAN).next_to(pt(3.2, 2), DOWN, buff=0.10)
        l2_t = Text("λ₂ = 4", font=SANS, font_size=19, color=PINK).next_to(pt(2, 3.2), LEFT, buff=0.10)
        st2 = Text("H = diag(1, 4) ≻ 0  ·  κ = λ₂/λ₁ = 4  ⇒  Lồi mạnh ✓", font=SANS, font_size=21, color=MINT).move_to([0, 3.00, 0])
        self.play(GrowArrow(ax_l1), FadeIn(l1_t), GrowArrow(ax_l2), FadeIn(l2_t), FadeIn(st2), run_time=2.8)
        self.wait(32.5)

        self.play(FadeOut(Group(cap2, card2, g_arrows, ax_l1, ax_l2, l1_t, l2_t, st2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Steps 3 & 4 — Compact Feasibility & GD Descent to Boundary
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 & 4 · Kiểm tra miền compact D & Hạ dốc về x* = (2, 2)ᵀ", color=MINT, size=23, y=4.05)
        card3 = badge_box([
            ("Kiểm tra điểm dừng x* = (2, 2)ᵀ trên miền compact D:", GOLD, 22),
            ("• x₁ = 2 ≥ 0 ✓,   x₂ = 2 ≥ 0 ✓,   x₁ + x₂ = 4 ≤ 4 ✓.", MINT, 21),
            ("• x* rơi ĐÚNG NGAY TRÊN CẠNH HUYỀN (biên khả thi)!", CYAN, 21),
            ("• Kết luận: nghiệm tối ưu là x* = (2, 2)ᵀ với f* = −10!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Precompute smooth GD trajectory from (0.35, 0.35) inside D to (2, 2)
        traj = [np.array([0.35, 0.35])]
        cur = traj[0].copy()
        for _ in range(28):
            cur = cur - 0.16 * grad_diag(cur[0], cur[1])
            traj.append(cur.copy())
        traj.append(np.array([2.0, 2.0]))

        t_tr = ValueTracker(0.0)  # 0 .. len(traj)-1

        def make_gd_traj():
            u = t_tr.get_value()
            idx = min(len(traj) - 2, int(u))
            frac = u - idx
            p_xy = (1 - frac) * traj[idx] + frac * traj[idx + 1]
            pts_draw = [pt(p[0], p[1]) for p in traj[:idx + 1]] + [pt(p_xy[0], p_xy[1])]
            path = VMobject(color=PINK, stroke_width=4.2).set_points_as_corners(pts_draw)
            dot = Dot(pts_draw[-1], radius=0.12, color=GOLD)
            fv = f_diag(p_xy[0], p_xy[1])
            st = Text(f"x = ({p_xy[0]:.2f}, {p_xy[1]:.2f})  ·  x₁+x₂ = {p_xy[0]+p_xy[1]:.2f} ≤ 4  ·  f = {fv:.2f}", font=SANS, font_size=19, color=MINT).move_to([0, 3.00, 0])
            if st.width > 5.5:
                st.scale_to_fit_width(5.5)
            return VGroup(path, dot, st)

        gd_dyn = always_redraw(make_gd_traj)
        self.add(gd_dyn)
        self.play(t_tr.animate.set_value(len(traj) - 1), run_time=14.0, rate_func=smooth)

        hit_r = Circle(radius=0.25, color=GOLD, stroke_width=3.8).move_to(pt(2, 2))
        f_ans = Text("f(2, 2) = −10 ✓", font=SANS, font_size=21, color=GOLD).next_to(pt(2, 2), DOWN + RIGHT, buff=0.16)
        self.play(Create(hit_r), FadeIn(f_ans), run_time=1.8)
        self.wait(10.0)
        self.play(t_tr.animate.set_value(0.0), run_time=4.5, rate_func=smooth)
        self.play(t_tr.animate.set_value(len(traj) - 1), run_time=7.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(gd_dyn)
        self.play(FadeOut(Group(cap3, card3, ax_h, ax_v, tri, tri_lbl, hyp_lbl, contours, star_dot, star_lbl, hit_r, f_ans)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): 4 Classic Quiz Pitfalls Radar (25-Question Prep)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · 4 bẫy kinh điển cần tránh trong 25 câu Trắc nghiệm", color=LAVENDER, size=23, y=4.05)
        card4 = badge_box([
            ("Quét nhanh 4 điểm mù dễ mất điểm nhất Chương 00:", GOLD, 22),
            ("• Câu 5, 19, 20: ∇f ⊥ đường mức; GD đi ngược −∇f.", CYAN, 21),
            ("• Câu 8, 13, 15: ‖(−2,3,−1)‖₁ = 6; det([[3,1],[2,4]]) = 10.", MINT, 21),
            ("• Câu 22, 24: Ma trận tam giác trên có trị riêng ngay trên đường chéo!", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        traps = [
            ("Bẫy 1 · Giải tích", "D_u f = ∇f·u  |  ∇f ⊥ đường mức  |  GD đi theo −∇f", CYAN, 2.05),
            ("Bẫy 2 · Chuẩn & Định thức", "‖v‖₁ = Σ|v_i|  vs  ‖v‖₂ = √Σv_i²  |  det = ad − bc", GOLD, 0.90),
            ("Bẫy 3 · Trị riêng & Hessian", "Tam giác trên: λ trên đường chéo  |  H ≻ 0 ⇒ cực tiểu", MINT, -0.25),
            ("Bẫy 4 · Đóng vs Compact", "Compact (ℝⁿ) = Đóng + Bị chặn ⇒ Weierstrass đạt min", PINK, -1.40),
        ]

        trap_tr = ValueTracker(0.0)

        def make_trap_cards():
            u = trap_tr.get_value()
            active = min(3, int(round(u)))
            g = VGroup()
            for i, (head, body, col, yy) in enumerate(traps):
                is_cur = (i == active)
                op = 1.0 if i <= active else 0.32
                sw = 3.4 if is_cur else 1.5
                box = RoundedRectangle(width=5.25, height=0.92, corner_radius=0.14, fill_color="#071821", fill_opacity=0.94 * op, stroke_color=col, stroke_width=sw, stroke_opacity=op).move_to([0, yy, 0])
                t1 = Text(head, font=SANS, font_size=20, color=col).set_opacity(op)
                t2 = Text(body, font=SANS, font_size=16, color=WHITE).set_opacity(op)
                vg = VGroup(t1, t2).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
                if vg.width > 4.85:
                    vg.scale_to_fit_width(4.85)
                vg.move_to(box.get_center())
                g.add(box, vg)
            st = Text(f"Đang kiểm tra điểm mù {active + 1}/4...", font=SANS, font_size=21, color=traps[active][2]).move_to([0, 3.00, 0])
            g.add(st)
            return g

        trap_dyn = always_redraw(make_trap_cards)
        self.add(trap_dyn)
        for k in (0.0, 1.0, 2.0, 3.0):
            if k > 0:
                self.play(trap_tr.animate.set_value(k), run_time=5.0, rate_func=smooth)
            self.wait(5.5)

        self.remove(trap_dyn)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~23s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Sẵn sàng chinh phục 25 câu Trắc nghiệm Chương 00!", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Bước 1: Tìm điểm dừng ∇f(x) = 0 bằng đạo hàm đa biến.", CYAN, 22),
            ("2. Bước 2: Kiểm tra độ cong qua trị riêng Hessian (H ≻ 0 ⇒ lồi mạnh).", GOLD, 22),
            ("3. Bước 3: Đối chiếu miền compact D (điểm trong hay trên biên?).", MINT, 22),
            ("4. Nắm chắc 4 trụ cột này, bạn đã sẵn sàng bước vào Chương 01!", PINK, 22),
            ("• Bài học 00-06 Tổng hợp & Trắc nghiệm · Tối ưu hóa cho KHDL.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
