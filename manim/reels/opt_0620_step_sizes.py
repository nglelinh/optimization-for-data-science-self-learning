"""Manim 3D-neon reel (>= 3 min): Lesson 06-02 — How to Choose Step Sizes.
Lesson: 06-02 How to Choose Step Sizes (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-02 ───────────────────────────────────
# f(x) = 0.5*x^2 at x0 = 4: f(4) = 8, f'(4) = 4, x* = 0
# 1. Fixed t = 0.25 -> x1 = 3, f(3) = 4.5
assert 4.0 - 0.25 * 4.0 == 3.0
assert 0.5 * 3.0 ** 2 == 4.5
# 2. Backtracking t0 = 2, alpha = 0.5, beta = 0.5:
#    t = 2 -> x_try = -4, f(-4) = 8 > 8 - 0.5*2*16 = -8 (reject)
#    t = 1 -> x_try = 0,  f(0) = 0 <= 8 - 0.5*1*16 = 0 (accept)
assert 0.5 * (-4.0) ** 2 > 8.0 - 0.5 * 2.0 * 16.0
assert 0.5 * 0.0 ** 2 <= 8.0 - 0.5 * 1.0 * 16.0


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


class OptStepSizes(Scene):
    def construct(self):
        stars = make_starfield(90, seed=620)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-02 · CHỌN KÍCH THƯỚC BƯỚC", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ba Chiến Lược Chọn Bước Nhảy", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Fixed  ·  Backtracking (Armijo)  ·  Exact Line Search", size=24, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # 1D coord: x in [-4.8, 4.8], val in [-1.5, 9.5]
        def pt1(x, val):
            px = x * 0.54
            py = -1.35 + val * 0.36
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt1(-4.9, 0), pt1(4.9, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt1(0, -0.5), pt1(0, 9.2), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx = Text("x", font=SANS, font_size=18, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        lf = Text("f(x)=½x²", font=SANS, font_size=17, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)

        xs = np.linspace(-4.2, 4.2, 55)
        f_pts = [pt1(x, 0.5 * x * x) for x in xs]
        f_glow = VMobject(color=CYAN, stroke_width=9.0, stroke_opacity=0.18).set_points_smoothly(f_pts)
        f_main = VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(f_pts)
        d_start = Dot(pt1(4.0, 8.0), radius=0.095, color=GOLD)
        l_start = Text("x₀=4", font=SANS, font_size=16, color=GOLD).next_to(d_start, LEFT, buff=0.08)
        base_1d = VGroup(ax_x, ax_y, lx, lf, f_glow, f_main, d_start, l_start)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Bước cố định t = 0.25 & quét t trên f(x) = ½x²
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Chiến lược 1 · Bước cố định t = 0.25 (đơn giản nhưng cần biết L)", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · f(x) = ½x² tại x₀ = 4 (f=8, f'=4, x*=0):", GOLD, 20),
            ("• Bước cố định t = 0.25: x₁ = 4 − 0.25(4) = 3,  f(3) = 4.5.", CYAN, 20),
            ("• Nếu chọn t ≤ 1/L = 1: hội tụ an toàn nhưng có thể chậm.", MINT, 20),
            ("• Nếu đoán sai t > 2/L = 2: nhảy vọt qua đáy và phân kỳ!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_1d), FadeIn(card1), run_time=2.2,
        )

        t_fix = ValueTracker(0.10)

        def make_fixed_probe():
            tv = t_fix.get_value()
            x1 = 4.0 - 4.0 * tv
            xc = max(-4.6, min(4.6, x1))
            f1 = 0.5 * x1 * x1
            div_f = tv >= 2.0
            col = CORAL if div_f else (GOLD if abs(tv - 1.0) < 0.05 else MINT)
            seg = Arrow(pt1(4.0, 8.0), pt1(xc, min(9.0, f1)), buff=0.08, color=col, stroke_width=3.2, max_tip_length_to_length_ratio=0.14)
            dp = Dot(pt1(xc, min(9.0, f1)), radius=0.10, color=col)
            st = "PHÂN KỲ ✗" if div_f else ("ĐẠT ĐÍCH x*=0 ✓" if abs(tv - 1.0) < 0.05 else "AN TOÀN")
            read = fit_readout(f"t = {tv:.2f}  ·  x₁ = {x1:.2f}  ·  f(x₁) = {f1:.2f}  [{st}]", col)
            return VGroup(seg, dp, read)

        fix_obj = always_redraw(make_fixed_probe)
        self.add(fix_obj)
        self.play(t_fix.animate.set_value(0.25), run_time=6.0, rate_func=smooth)
        self.wait(3.0)
        self.play(t_fix.animate.set_value(1.00), run_time=10.0, rate_func=smooth)
        self.wait(2.5)
        self.play(t_fix.animate.set_value(2.15), run_time=10.0, rate_func=smooth)
        self.wait(2.5)
        self.play(t_fix.animate.set_value(0.25), run_time=5.8, rate_func=smooth)
        self.remove(fix_obj)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Backtracking Line Search (Armijo) t0=2, alpha=0.5, beta=0.5
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Chiến lược 2 · Backtracking Armijo (t₀=2 → thử & thu nhỏ t ← βt)", color=MINT, size=21, y=4.08)
        card2 = badge_box([
            ("Không cần biết L! Kiểm tra: f(x − tg) ≤ f(x) − αt‖g‖² (α=β=0.5):", GOLD, 19),
            ("• Thử t = 2: x_try = −4, f(−4) = 8 > 8 − 0.5(2)(16) = −8 → LOẠI!", CORAL, 19),
            ("• Co t ← 0.5·2 = 1: x_try = 0, f(0) = 0 ≤ 8 − 8 = 0 → CHẤP NHẬN!", MINT, 19),
            ("• Tự cứu khỏi bước phân kỳ chỉ sau 1 lần co bước!", CYAN, 19),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeOut(cap1), FadeOut(card1), FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Armijo line y = 8 - 0.5 * 4 * (4 - x) = 2*x (since t = (4-x)/4 -> 8 - 8*(4-x)/4 = 2*x)
        arm_pts = [pt1(-4.2, max(-1.2, 2.0 * (-4.2))), pt1(4.2, 2.0 * 4.2)]
        arm_line = DashedLine(arm_pts[0], arm_pts[1], color=GOLD, stroke_width=2.8)
        arm_lbl = Text("Ngưỡng Armijo", font=SANS, font_size=15, color=GOLD).move_to(pt1(-1.6, -1.0))
        self.play(Create(arm_line), FadeIn(arm_lbl), run_time=1.2)

        t_bt = ValueTracker(2.0)

        def make_bt_probe():
            tv = t_bt.get_value()
            x_try = 4.0 - 4.0 * tv
            f_try = 0.5 * x_try * x_try
            arm_rhs = 8.0 - 0.5 * tv * 16.0
            ok = f_try <= arm_rhs + 1e-6
            col = MINT if ok else CORAL
            xc = max(-4.4, min(4.4, x_try))
            p_f = pt1(xc, min(9.0, f_try))
            p_a = pt1(xc, max(-1.3, min(9.0, arm_rhs)))
            vbar = Line(p_a, p_f, color=col, stroke_width=3.6)
            dp_f = Dot(p_f, radius=0.10, color=col)
            dp_a = Dot(p_a, radius=0.075, color=GOLD)
            st = "ĐẠT ARMIJO ✓" if ok else "LOẠI (f > Armijo) ✗"
            read = fit_readout(f"t={tv:.2f} · f({x_try:.1f})={f_try:.2f} vs Armijo={arm_rhs:.1f} [{st}]", col)
            return VGroup(vbar, dp_f, dp_a, read)

        bt_obj = always_redraw(make_bt_probe)
        self.add(bt_obj)
        self.wait(4.5)
        self.play(t_bt.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(t_bt.animate.set_value(0.45), run_time=9.0, rate_func=smooth)
        self.play(t_bt.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(2.9)
        self.remove(bt_obj)
        self.play(FadeOut(Group(cap2, card2, base_1d, arm_line, arm_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Chiến lược 3 — Exact Line Search (trực giao ∇f(x⁺) ⊥ ∇f(x))
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Chiến lược 3 · Exact Line Search — Tia tìm kiếm tiếp xúc đường mức", color=GOLD, size=21, y=4.08)
        card3 = badge_box([
            ("Giải bài toán 1D chính xác:  s* = argmin_{s>0} f(x − s∇f(x)):", GOLD, 20),
            ("• Tại s*, tia tìm kiếm tiếp xúc đường đồng mức của f!", CYAN, 20),
            ("• Điều kiện tối ưu: ∇f(x⁺)ᵀ ∇f(x) = 0 (hai bước liên tiếp vuông góc).", MINT, 20),
            ("• Dùng tốt cho hàm bậc hai; hàm tổng quát thường đắt hơn Backtracking.", CORAL, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt2(x1, x2):
            return np.array([x1 * 0.72, 0.35 + x2 * 0.72, 0.0])

        # f(x1, x2) = 0.5*(x1^2 + 3*x2^2), start at x = (2.8, 1.4) -> grad = (2.8, 4.2)
        # Exact s* = (2.8^2 + 4.2^2) / (2.8^2 + 3*4.2^2) = (7.84 + 17.64) / (7.84 + 52.92) = 25.48 / 60.76 ≈ 0.41935
        g0 = np.array([2.8, 4.2])
        s_star = float(np.dot(g0, g0) / (g0[0] ** 2 + 3.0 * g0[1] ** 2))

        contours = VGroup()
        for c, col in zip([1.5, 3.5, 6.86, 11.0], [MINT, TEAL, CYAN, LAVENDER]):
            rx = math.sqrt(2.0 * c) * 0.72
            ry = math.sqrt(2.0 * c / 3.0) * 0.72
            contours.add(Ellipse(width=2 * rx, height=2 * ry, color=col, stroke_width=2.0, stroke_opacity=0.60).move_to(pt2(0, 0)))
        ray = DashedLine(pt2(2.8, 1.4), pt2(2.8 - 0.85 * 2.8, 1.4 - 0.85 * 4.2), color=WHITE, stroke_width=2.2, stroke_opacity=0.5)
        d_x0 = Dot(pt2(2.8, 1.4), radius=0.09, color=CORAL)
        self.play(FadeIn(contours), FadeIn(ray), FadeIn(d_x0), run_time=1.4)

        s_tr = ValueTracker(0.05)

        def make_exact_probe():
            sv = s_tr.get_value()
            x_cur = np.array([2.8, 1.4]) - sv * g0
            f_val = 0.5 * (x_cur[0] ** 2 + 3.0 * x_cur[1] ** 2)
            g_cur = np.array([x_cur[0], 3.0 * x_cur[1]])
            dot_p = float(np.dot(g_cur, g0))
            at_opt = abs(sv - s_star) < 0.025
            col = GOLD if at_opt else CYAN
            seg = Line(pt2(2.8, 1.4), pt2(x_cur[0], x_cur[1]), color=col, stroke_width=3.8)
            dp = Dot(pt2(x_cur[0], x_cur[1]), radius=0.105, color=col)
            # Small gradient arrow at current point
            gn = g_cur / max(1e-6, np.linalg.norm(g_cur)) * 0.85
            g_arr = Arrow(pt2(x_cur[0], x_cur[1]), pt2(x_cur[0] - gn[0], x_cur[1] - gn[1]), buff=0, color=PINK, stroke_width=3.0)
            st = "TIẾP XÚC (∇f⊥g₀) ✓" if at_opt else "QUÉT DỌC TIA"
            read = fit_readout(f"s={sv:.2f} · f={f_val:.2f} · ∇fᵀg₀={dot_p:.1f} [{st}]", col)
            return VGroup(seg, g_arr, dp, read)

        ex_obj = always_redraw(make_exact_probe)
        self.add(ex_obj)
        self.play(s_tr.animate.set_value(0.75), run_time=13.0, rate_func=smooth)
        self.play(s_tr.animate.set_value(s_star), run_time=10.0, rate_func=smooth)
        self.wait(4.5)
        self.play(s_tr.animate.set_value(0.20), run_time=5.5, rate_func=smooth)
        self.play(s_tr.animate.set_value(s_star), run_time=5.2, rate_func=smooth)
        self.remove(ex_obj)
        self.play(FadeOut(Group(cap3, card3, contours, ray, d_x0)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~35s): 3D Neon — Lát cắt 1D trên mặt paraboloid
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Mặt cắt dọc tia −∇f(x) tạo hàm 1D φ(s)", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Tổng kết thực chiến khi chọn kích thước bước:", GOLD, 21),
            ("• Bước cố định: chi phí O(1), nhưng dễ nổ nếu ước lượng sai L.", CYAN, 20),
            ("• Backtracking (Armijo): lựa chọn mặc định tốt nhất trong thực tế.", MINT, 20),
            ("• Exact Line Search: tối ưu từng bước nhưng tốn kém cho hàm phi tuyến.", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.2)
        th_c = np.linspace(0, 2 * math.pi, 36, endpoint=False)
        rings_3d = [
            np.column_stack([r * np.cos(th_c), 0.65 * r * np.sin(th_c), np.full_like(th_c, 0.42 * r * r - 1.0)])
            for r in (0.65, 1.25, 1.85)
        ]
        s_vals = np.linspace(-1.4, 1.4, 30)
        slice_3d = np.column_stack([s_vals * 0.9, s_vals * 0.55, 0.42 * (s_vals ** 2 * 1.15) - 1.0])

        def make_3d_slice():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(rings_3d, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=2.8, stroke_opacity=0.72).set_points_smoothly(pts2))
            srot = slice_3d @ R.T
            sp2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in srot]
            g.add(VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly(sp2))
            g.add(Dot(sp2[len(sp2) // 2], radius=0.10, color=PINK))
            return g

        sl_3d = always_redraw(make_3d_slice)
        self.add(sl_3d)
        self.play(az_tr.animate.set_value(0.2 + 4.0 * math.pi), run_time=29.0, rate_func=linear)
        self.wait(2.6)
        self.remove(sl_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tổng hợp 3 chiến lược · Bài học 06-02", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Cố định:  t ≤ 1/L (nhanh nhưng đòi hỏi biết trước L).", CYAN, 20),
            ("• Backtracking:  f(x − tg) ≤ f(x) − αt‖g‖₂²,  co t ← βt.", GOLD, 20),
            ("• Ví dụ ½x² (x₀=4): Backtracking từ t=2 co 1 lần về t=1 (đạt x*=0).", MINT, 19),
            ("• Exact Line Search:  s* = argmin f(x − sg)  ⇒  ∇f(x⁺) ⊥ ∇f(x).", LAVENDER, 19),
            ("• Bài học 06-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
