"""Manim 3D-neon reel (>= 3 min): Lesson 06-01-06 — Hessian & Curvature Exercises.
Lesson: 06-01-06 (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-01-06 ────────────────────────────────
# Example: f(x1, x2) = 0.5*(x1^2 + 9*x2^2), Q = diag(1, 9)
# m = 1, L = 9, kappa = 9 -> t* = 2/(L+m) = 0.2, rho* = (kappa-1)/(kappa+1) = 0.8
assert abs(2.0 / (9.0 + 1.0) - 0.2) < 1e-12
assert abs((9.0 - 1.0) / (9.0 + 1.0) - 0.8) < 1e-12
assert abs((1.0 - 0.2 * 1.0) - 0.8) < 1e-12
assert abs((1.0 - 0.2 * 9.0) - (-0.8)) < 1e-12

# Exercise 6: A = [[10, 2], [2, 1]]
A6 = np.array([[10.0, 2.0], [2.0, 1.0]])
evals = np.linalg.eigvalsh(A6)
lam_min, lam_max = float(evals[0]), float(evals[1])
t_opt6 = 2.0 / (lam_max + lam_min)
assert abs(t_opt6 - 2.0 / 11.0) < 1e-12
assert lam_max > 10.42 and lam_min < 0.58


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


class OptHessianEx(Scene):
    def construct(self):
        stars = make_starfield(90, seed=616)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-01-06 · BÀI TẬP ĐỘ CONG & κ", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Chỉ Số Điều Kiện & Tiền Điều Kiện", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Từ 31 bước zíc-zắc xuống còn đúng 1 bước!", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt2(x1, x2):
            return np.array([x1 * 0.72, 0.35 + x2 * 0.72, 0.0])

        # Contours of f(x1, x2) = 0.5*(x1^2 + 9*x2^2)
        contours = VGroup()
        for c, col in zip([1.0, 4.0, 9.0, 18.0], [MINT, TEAL, CYAN, LAVENDER]):
            rx = math.sqrt(2.0 * c) * 0.72
            ry = math.sqrt(2.0 * c / 9.0) * 0.72
            contours.add(Ellipse(width=2 * rx, height=2 * ry, color=col, stroke_width=2.0, stroke_opacity=0.60).move_to(pt2(0, 0)))
        d0 = Dot(pt2(0, 0), radius=0.085, color=GOLD)
        base_el = VGroup(contours, d0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): f(x1,x2) = ½(x1² + 9x2²), m=1, L=9, κ=9, t*=0.2
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · κ = 9 ⇒ t* = 2/(9+1) = 0.2, hệ số co ρ* = 0.8", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Hàm f(x₁, x₂) = ½(x₁² + 9x₂²) với m = 1, L = 9, κ = L/m = 9:", GOLD, 20),
            ("• Bước tối ưu: t* = 2/(L + m) = 0.20  ⇒  ρ* = (κ−1)/(κ+1) = 0.80.", CYAN, 20),
            ("• Theo x₁: nhân +0.8; theo x₂: nhân −0.8 (đổi dấu zíc-zắc!).", CORAL, 20),
            ("• Cần ≈ 31 bước để 0.8ᵏ < 10⁻³ về gần nghiệm (0, 0).", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_el), FadeIn(card1), run_time=2.2,
        )

        prog1 = ValueTracker(0.0)
        t1_tr = ValueTracker(0.20)

        def make_ex1_traj():
            tv = t1_tr.get_value()
            pr = prog1.get_value()
            pts = [np.array([2.8, 1.4])]
            for _ in range(10):
                p = pts[-1]
                pts.append(np.array([p[0] * (1.0 - tv * 1.0), p[1] * (1.0 - tv * 9.0)]))
            k_show = max(1, min(10, int(round(pr * 10))))
            spts = [pt2(max(-3.6, min(3.6, p[0])), max(-3.6, min(3.6, p[1]))) for p in pts[:k_show + 1]]
            if len(spts) < 2:
                spts = [spts[0], spts[0] + np.array([0.001, 0, 0])]
            div_f = tv >= 2.0 / 9.0
            col = CORAL if div_f else GOLD
            path = VMobject(color=col, stroke_width=3.6).set_points_as_corners(spts)
            dp = Dot(spts[-1], radius=0.10, color=PINK)
            rho = max(abs(1.0 - tv), abs(1.0 - 9.0 * tv))
            st = "PHÂN KỲ ✗" if div_f else f"ρ = {rho:.2f}"
            read = fit_readout(f"t = {tv:.3f}  ·  Bước {k_show:02d}/10  ·  [{st}]", col)
            return VGroup(path, dp, read)

        tr1 = always_redraw(make_ex1_traj)
        self.add(tr1)
        self.play(prog1.animate.set_value(1.0), run_time=14.0, rate_func=linear)
        self.wait(3.5)
        self.play(t1_tr.animate.set_value(0.10), run_time=9.0, rate_func=smooth)
        self.play(t1_tr.animate.set_value(0.23), run_time=9.0, rate_func=smooth)
        self.play(t1_tr.animate.set_value(0.20), run_time=4.5, rate_func=smooth)
        self.remove(tr1)
        self.play(FadeOut(Group(cap1, card1, base_el)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Tiền điều kiện đường chéo (t1=1, t2=1/9) & Feature Scaling
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Tiền điều kiện · t₁=1, t₂=1/9 biến elip thành tròn → 1 bước tới đích!", color=MINT, size=22, y=4.08)
        card2 = badge_box([
            ("Đổi tỷ lệ trục / Bước riêng theo đường chéo Hessian:", GOLD, 21),
            ("• Dùng D = diag(1/H₁₁, 1/H₂₂) = diag(1, 9) ⇒ t₁ = 1, t₂ = 1/9.", CYAN, 20),
            ("• x₁⁺ = x₁ − 1·x₁ = 0;   x₂⁺ = x₂ − (1/9)(9x₂) = 0.", MINT, 20),
            ("• Đúng 1 bước duy nhất (so với 31 bước)! Tiền đề của AdaGrad/Adam.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        scale_tr = ValueTracker(3.0)  # morphs aspect ratio from 3.0 (kappa=9) down to 1.0 (kappa=1)

        def make_precond():
            asp = scale_tr.get_value()
            g = VGroup()
            for c, col in zip([1.0, 4.0, 9.0], [MINT, TEAL, CYAN]):
                rx = math.sqrt(2.0 * c) * 0.62
                ry = rx / asp
                g.add(Ellipse(width=2 * rx, height=2 * ry, color=col, stroke_width=2.2, stroke_opacity=0.65).move_to(pt2(0, 0)))
            # Show 1-step preconditioned arrow vs standard arrow
            p_start = pt2(2.4, 2.4 / asp)
            p_end = pt2(0, 0)
            arr = Arrow(p_start, p_end, buff=0.05, color=GOLD, stroke_width=4.0)
            dp_s = Dot(p_start, radius=0.09, color=PINK)
            dp_0 = Dot(p_end, radius=0.09, color=GOLD)
            kap = asp * asp
            read = fit_readout(f"Tỷ lệ trục = {asp:.2f}  ·  κ_hiệu dụng = {kap:.1f}  ·  1 bước tới (0,0)!", MINT)
            g.add(arr, dp_s, dp_0, read)
            return g

        pre_obj = always_redraw(make_precond)
        self.add(pre_obj)
        self.play(scale_tr.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.wait(4.5)
        self.play(scale_tr.animate.set_value(3.0), run_time=9.0, rate_func=smooth)
        self.play(scale_tr.animate.set_value(1.0), run_time=9.0, rate_func=smooth)
        self.wait(2.1)
        self.remove(pre_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Bài tập 6 — Ma trận A = [[10, 2], [2, 1]]
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bài tập 6 · A = [[10, 2], [2, 1]] (λ_max≈10.42, λ_min≈0.58)", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("So sánh 3 chiến lược từ (5, 5) với t* = 2/(λ_max+λ_min) = 2/11:", GOLD, 20),
            ("• t = 0.10: hội tụ an toàn nhưng chậm theo phương phẳng.", CYAN, 20),
            ("• t = 2/11 ≈ 0.182: nhanh nhất trong các bước cố định!", MINT, 20),
            ("• t = 0.50 > 2/10.42 ≈ 0.192: PHÂN KỲ bùng nổ ngay!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Draw rotated ellipse for A6 = [[10, 2], [2, 1]]
        # Eigenvector angle ~ atan2(2, 10 - 0.5756) ~ 0.209 rad
        ang_e = 0.5 * math.atan2(4.0, 9.0)
        ex6 = VGroup()
        for c, col in zip([4.0, 16.0, 40.0], [MINT, TEAL, CYAN]):
            rx = math.sqrt(2.0 * c / lam_min) * 0.25
            ry = math.sqrt(2.0 * c / lam_max) * 0.25
            el = Ellipse(width=2 * rx, height=2 * ry, color=col, stroke_width=2.0, stroke_opacity=0.55)
            el.rotate(ang_e + PI / 2).move_to(pt2(0, 0))
            ex6.add(el)
        self.play(FadeIn(ex6), run_time=1.0)

        t6_tr = ValueTracker(0.10)
        k6_tr = ValueTracker(0.0)

        def make_ex6_traj():
            tv = t6_tr.get_value()
            pr = k6_tr.get_value()
            pts = [np.array([5.0, 5.0])]
            for _ in range(12):
                g = A6 @ pts[-1]
                pts.append(pts[-1] - tv * g)
            k_show = max(1, min(12, int(round(pr * 12))))
            spts = [pt2(max(-3.6, min(3.6, p[0] * 0.45)), max(-3.6, min(3.6, p[1] * 0.45))) for p in pts[:k_show + 1]]
            if len(spts) < 2:
                spts = [spts[0], spts[0] + np.array([0.001, 0, 0])]
            div_f = tv > 2.0 / lam_max
            col = CORAL if div_f else (MINT if abs(tv - t_opt6) < 0.015 else CYAN)
            path = VMobject(color=col, stroke_width=3.6).set_points_as_corners(spts)
            dp = Dot(spts[-1], radius=0.095, color=GOLD)
            st = "PHÂN KỲ ✗" if div_f else ("TỐI ƯU 2/11 ✓" if abs(tv - t_opt6) < 0.015 else "CHẬM")
            read = fit_readout(f"t = {tv:.3f}  ·  Bước {k_show:02d}/12  ·  [{st}]", col)
            return VGroup(path, dp, read)

        tr6 = always_redraw(make_ex6_traj)
        self.add(tr6)
        self.play(k6_tr.animate.set_value(1.0), run_time=12.0, rate_func=linear)
        self.play(t6_tr.animate.set_value(t_opt6), run_time=10.0, rate_func=smooth)
        self.wait(3.0)
        self.play(t6_tr.animate.set_value(0.22), run_time=8.0, rate_func=smooth)
        self.play(t6_tr.animate.set_value(t_opt6), run_time=5.5, rate_func=smooth)
        self.remove(tr6)
        self.play(FadeOut(Group(cap3, card3, ex6)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~35s): 3D Neon — Hình học κ tăng từ 1 → 16
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Khi κ tăng, mặt bát tròn dẹt thành hẻm núi sâu", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Liên hệ thực chiến với Học máy:", GOLD, 21),
            ("• κ = 1: tròn đều, ρ* = 0 (1 bước). κ = 100: ρ* = 99/101 ≈ 0.98!", CYAN, 20),
            ("• Feature Scaling (chuẩn hóa đặc trưng) kéo κ(XᵀX) từ 10⁶ về gần 1.", MINT, 20),
            ("• Giảm κ là chìa khóa tăng tốc mọi thuật toán bậc nhất.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)

        def make_3d_kappa():
            az = az_tr.get_value()
            # Oscillate aspect ratio with az so viewer sees bowl morphing as it spins
            asp = 1.0 + 1.4 * (0.5 - 0.5 * math.cos(az * 0.5))
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for r, col in zip((0.65, 1.25, 1.85), (MINT, CYAN, LAVENDER)):
                pts3 = np.column_stack([
                    r * np.cos(th_c),
                    (r / asp) * np.sin(th_c),
                    np.full_like(th_c, 0.42 * r * r - 1.0),
                ])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.0, stroke_opacity=0.82).set_points_smoothly(pts2))
            return g

        k3d = always_redraw(make_3d_kappa)
        self.add(k3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(2.5)
        self.remove(k3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Bốn công cụ trụ cột · Bài tập 06-01-06", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Bước cố định tối ưu:  t* = 2 / (L + m),   ρ* = (κ − 1) / (κ + 1).", GOLD, 20),
            ("• Ví dụ ½(x₁² + 9x₂²): κ=9, t*=0.2, ρ*=0.8 (~31 bước).", CYAN, 20),
            ("• Tiền điều kiện đường chéo: tᵢ = 1/Hᵢᵢ → hội tụ trong 1 bước!", MINT, 20),
            ("• Feature Scaling giảm κ(XᵀX) giúp GD đi thẳng vào tâm.", LAVENDER, 20),
            ("• Bài học 06-01-06 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
