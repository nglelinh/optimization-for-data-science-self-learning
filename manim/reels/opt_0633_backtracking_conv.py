"""Manim 3D-neon reel (>= 3 min): Lesson 06-03-03 — Convergence Analysis for Backtracking.
Lesson: 06-03-03 (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 06-03-03 ────────────────────────────────
# Unknown true L = 20, ||x^(0) - x*||_2 = 2, Backtracking t0 = 1, alpha = 0.5, beta = 0.5
L_TRUE = 20.0
ALPHA = 0.5
BETA = 0.5
T0 = 1.0
T_MIN = min(T0, BETA / L_TRUE)
assert abs(T_MIN - 0.025) < 1e-12
# Halving sequence: 1 -> 0.5 -> 0.25 -> 0.125 -> 0.0625 -> 0.03125 <= 1/L = 0.05
HALVINGS = [1.0, 0.5, 0.25, 0.125, 0.0625, 0.03125]
assert HALVINGS[-1] <= 1.0 / L_TRUE < HALVINGS[-2]
# Error bound at k = 100: fixed t=0.05 -> 0.4; backtracking t_min=0.025 -> 0.8
ERR_FIXED_100 = 4.0 / (2.0 * 0.05 * 100.0)
ERR_BT_100 = 4.0 / (2.0 * T_MIN * 100.0)
assert abs(ERR_FIXED_100 - 0.4) < 1e-12
assert abs(ERR_BT_100 - 0.8) < 1e-12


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


class OptBacktrackingConv(Scene):
    def construct(self):
        stars = make_starfield(90, seed=633)
        self.add(stars)

        tag = Text("CHƯƠNG 06 · 06-03-03 · HỘI TỤ BACKTRACKING", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hội Tụ Không Cần Biết Trước L", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Backtracking vẫn giữ tốc độ O(1/k)", size=27, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Thang co bước & cận dưới t_min = min(t0, β/L)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Cơ chế Backtracking · Thu nhỏ t ← βt tới khi đạt Armijo", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Bài toán ẩn L = 20 · Backtracking t₀ = 1, α = 0.5, β = 0.5:", GOLD, 20),
            ("• Thử: 1 → 0.5 → 0.25 → 0.125 → 0.0625 → 0.03125 (dừng!).", CYAN, 19),
            ("• Vì 0.03125 ≤ 1/L = 0.05 nên chắc chắn thỏa điều kiện Armijo.", MINT, 19),
            ("• Cận dưới bảo đảm: t_min = min(1, 0.5/20) = 0.025 > 0.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        # Log2-mapped horizontal bar for t in [0.02, 1.0]
        def t_to_x(tv):
            u = (math.log2(max(0.02, tv)) - math.log2(0.02)) / (math.log2(1.0) - math.log2(0.02))
            return -2.35 + u * 4.70

        bar_bg = Line([t_to_x(0.02), 0.35, 0], [t_to_x(1.0), 0.35, 0], color=WHITE, stroke_opacity=0.28, stroke_width=6.0)
        zone_ok = Line([t_to_x(0.02), 0.35, 0], [t_to_x(0.05), 0.35, 0], color=MINT, stroke_width=8.0, stroke_opacity=0.65)
        mark_1L = DashedLine([t_to_x(0.05), -0.65, 0], [t_to_x(0.05), 1.45, 0], color=MINT, stroke_width=2.4)
        lbl_1L = Text("1/L = 0.05", font=SANS, font_size=17, color=MINT).next_to(mark_1L, UP, buff=0.08)
        mark_tmin = DashedLine([t_to_x(0.025), -0.85, 0], [t_to_x(0.025), 1.10, 0], color=GOLD, stroke_width=2.4)
        lbl_tmin = Text("t_min = 0.025", font=SANS, font_size=17, color=GOLD).next_to(mark_tmin, DOWN, buff=0.08)
        ticks = VGroup()
        for tv, col in [(1.0, CORAL), (0.5, CORAL), (0.25, CORAL), (0.125, CORAL), (0.0625, CORAL), (0.03125, CYAN)]:
            px = t_to_x(tv)
            ticks.add(Dot([px, 0.35, 0], radius=0.06, color=col))
        bar_base = VGroup(bar_bg, zone_ok, mark_1L, lbl_1L, mark_tmin, lbl_tmin, ticks)
        self.play(FadeIn(bar_base), run_time=1.4)

        logt_tr = ValueTracker(math.log2(1.0))

        def make_t_probe():
            tv = 2.0 ** logt_tr.get_value()
            px = t_to_x(tv)
            ok = tv <= 0.0505
            col = MINT if ok else CORAL
            status = "CHẤP NHẬN (≤ 1/L) ✓" if ok else "TỪ CHỐI → CO βt"
            ptr = Dot([px, 0.35, 0], radius=0.12, color=col)
            glow = Circle(radius=0.22, color=col, stroke_width=2.2, stroke_opacity=0.65).move_to([px, 0.35, 0])
            read = fit_readout(f"t = {tv:.5f}  ·  [{status}]", col)
            return VGroup(glow, ptr, read)

        tp_obj = always_redraw(make_t_probe)
        self.add(tp_obj)
        for target_t, rt in [(0.5, 5.5), (0.25, 5.5), (0.125, 5.5), (0.0625, 5.5), (0.03125, 7.5), (0.025, 5.5)]:
            self.play(logt_tr.animate.set_value(math.log2(target_t)), run_time=rt, rate_func=smooth)
            self.wait(0.5)
        self.remove(tp_obj)
        self.play(FadeOut(Group(cap1, card1, bar_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Kiểm tra Armijo & Bổ đề giảm trên f(x) = 10x²
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bổ đề Giảm Backtracking · f(x⁺) ≤ f(x) − α·t_min·‖∇f(x)‖²", color=MINT, size=20, y=4.08)
        card2 = badge_box([
            ("Vì sao bất đẳng thức Armijo luôn giữ được độ giảm?", GOLD, 20),
            ("• Bước chấp nhận luôn thỏa f(x − tg) ≤ f(x) − αt‖g‖².", CYAN, 19),
            ("• Hoặc dừng ngay ở t₀, hoặc dừng với t_k ≥ β/L = t_min.", MINT, 19),
            ("• Suy ra mọi bước đều giảm ít nhất α·t_min·‖∇f(x)‖²!", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt_p(x, y):
            return np.array([x * 2.05, -1.25 + y * 0.25, 0.0])

        ax_x = Arrow(pt_p(-1.2, 0), pt_p(1.25, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_y = Arrow(pt_p(0, -1.0), pt_p(0, 12.0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs_p = np.linspace(-1.08, 1.08, 45)
        parab = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([pt_p(x, 10.0 * x * x) for x in xs_p])
        lbl_f = Text("f(x) = 10x² (L = 20)", font=SANS, font_size=17, color=CYAN).move_to(pt_p(-0.45, 11.4))
        p_base = VGroup(ax_x, ax_y, parab, lbl_f)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(p_base), run_time=1.4)

        t_arm = ValueTracker(0.11)

        def make_armijo():
            tv = t_arm.get_value()
            x0 = 1.0
            f0 = 10.0
            g0 = 20.0
            x_new = x0 - tv * g0
            f_new = 10.0 * x_new * x_new
            arm_rhs = f0 - ALPHA * tv * g0 * g0
            ok = f_new <= arm_rhs + 1e-9
            col = MINT if ok else CORAL
            # Tangent/Armijo chord from (x0, f0)
            x_end = -1.05
            t_end = (x0 - x_end) / g0
            arm_line = DashedLine(pt_p(x0, f0), pt_p(x_end, f0 - ALPHA * t_end * g0 * g0), color=GOLD, stroke_width=2.2)
            dot0 = Dot(pt_p(x0, f0), radius=0.09, color=WHITE)
            dot_new = Dot(pt_p(x_new, f_new), radius=0.105, color=col)
            dot_rhs = Dot(pt_p(x_new, arm_rhs), radius=0.07, color=GOLD)
            vseg = Line(pt_p(x_new, arm_rhs), pt_p(x_new, f_new), color=col, stroke_width=3.0)
            read = fit_readout(f"t={tv:.4f} · f(x⁺)={f_new:.2f} vs Ngưỡng={arm_rhs:.2f} [{'ĐẠT ✓' if ok else 'LOẠI ✗'}]", col)
            return VGroup(arm_line, vseg, dot0, dot_rhs, dot_new, read)

        arm_obj = always_redraw(make_armijo)
        self.add(arm_obj)
        for target, rt in [(0.05, 11.0), (0.03125, 10.0), (0.08, 7.0), (0.03125, 10.0)]:
            self.play(t_arm.animate.set_value(target), run_time=rt, rate_func=smooth)
            self.wait(0.4)
        self.remove(arm_obj)
        self.play(FadeOut(Group(cap2, card2, p_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Sai số tại k = 100 & Lợi thế vùng phẳng L_loc ≪ L
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("So sánh sai số tại k = 100 · Cố định 1/L vs Backtracking", color=GOLD, size=20, y=4.08)
        card3 = badge_box([
            ("Với ‖x⁽⁰⁾ − x*‖₂ = 2, L = 20 tại bước k = 100:", GOLD, 20),
            ("• Bước cố định t = 1/L = 0.05: cận sai số = 0.400.", CYAN, 20),
            ("• Backtracking (t_min = 0.025): cận xấu nhất = 0.800 (2×).", CORAL, 19),
            ("• Vùng phẳng L_loc = 2: Backtracking lấy t = 0.5 (10× lớn hơn)!", MINT, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        k_tr = ValueTracker(12.0)

        def make_cmp():
            kv = k_tr.get_value()
            ef = 4.0 / (2.0 * 0.05 * kv)
            eb = 4.0 / (2.0 * 0.025 * kv)
            eloc = 4.0 / (2.0 * 0.20 * kv)
            hf = min(3.4, ef * 0.85)
            hb = min(3.4, eb * 0.85)
            hl = min(3.4, eloc * 0.85)
            b1 = Rectangle(width=1.15, height=max(0.08, hb), fill_color=CORAL, fill_opacity=0.80, stroke_color=CORAL, stroke_width=2.2)
            b1.move_to([-1.65, -1.50 + max(0.08, hb) / 2.0, 0])
            b2 = Rectangle(width=1.15, height=max(0.08, hf), fill_color=CYAN, fill_opacity=0.85, stroke_color=CYAN, stroke_width=2.2)
            b2.move_to([0.0, -1.50 + max(0.08, hf) / 2.0, 0])
            b3 = Rectangle(width=1.15, height=max(0.08, hl), fill_color=MINT, fill_opacity=0.85, stroke_color=MINT, stroke_width=2.2)
            b3.move_to([1.65, -1.50 + max(0.08, hl) / 2.0, 0])
            t1 = Text(f"BT xấu nhất\n{eb:.2f}", font=SANS, font_size=15, color=CORAL).next_to(b1, UP, buff=0.08)
            t2 = Text(f"Cố định 1/L\n{ef:.2f}", font=SANS, font_size=15, color=CYAN).next_to(b2, UP, buff=0.08)
            t3 = Text(f"BT vùng phẳng\n{eloc:.2f}", font=SANS, font_size=15, color=MINT).next_to(b3, UP, buff=0.08)
            read = fit_readout(f"Bước k = {kv:.0f}  ·  BT xấu nhất {eb:.3f} vs Cố định {ef:.3f} (chỉ 2×)", GOLD)
            return VGroup(b1, b2, b3, t1, t2, t3, read)

        cmp_obj = always_redraw(make_cmp)
        self.add(cmp_obj)
        self.play(k_tr.animate.set_value(100.0), run_time=16.0, rate_func=smooth)
        self.wait(4.0)
        self.play(k_tr.animate.set_value(25.0), run_time=9.0, rate_func=smooth)
        self.play(k_tr.animate.set_value(100.0), run_time=9.5, rate_func=smooth)
        self.remove(cmp_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~35s): 3D Neon — Thung lũng độ cong biến thiên (dốc → phẳng)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Hình học 3D · Bước nhỏ ở vùng dốc (L cao), sải bước ở vùng phẳng", color=LAVENDER, size=20, y=4.08)
        card4 = badge_box([
            ("Vì sao Backtracking là lựa chọn mặc định trong thực tế?", GOLD, 20),
            ("• Không bao giờ phải tính hằng số Lipschitz toàn cục L.", CYAN, 20),
            ("• Vẫn bảo toàn tốc độ hội tụ lý thuyết O(1/k) như bước cố định.", MINT, 20),
            ("• Tự động tăng bước t_k ở vùng bằng phẳng để về đích nhanh!", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.25)
        u_grid = np.linspace(-1.8, 1.8, 13)
        v_grid = np.linspace(-1.8, 1.8, 13)

        def surf_z(x, y):
            # Steep in x (L_x = 1.6), flatter in y (L_y = 0.25)
            return 0.48 * x * x + 0.10 * y * y - 0.85

        mesh_u = [np.column_stack([np.full_like(v_grid, u), v_grid, surf_z(u, v_grid)]) for u in u_grid[::2]]
        mesh_v = [np.column_stack([u_grid, np.full_like(u_grid, v), surf_z(u_grid, v)]) for v in v_grid[::2]]
        traj_xy = [(1.65, 1.65), (0.95, 1.30), (0.35, 0.90), (0.08, 0.45), (0.0, 0.12), (0.0, 0.0)]
        traj_3d = np.array([[px, py, surf_z(px, py) + 0.05] for px, py in traj_xy])

        def make_3d_valley():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3 in mesh_u:
                rot = pts3 @ R.T
                g.add(VMobject(color=CYAN, stroke_width=1.8, stroke_opacity=0.42).set_points_smoothly(
                    [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                ))
            for pts3 in mesh_v:
                rot = pts3 @ R.T
                g.add(VMobject(color=LAVENDER, stroke_width=1.8, stroke_opacity=0.42).set_points_smoothly(
                    [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                ))
            trot = traj_3d @ R.T
            t2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in trot]
            g.add(VMobject(color=GOLD, stroke_width=4.0).set_points_as_corners(t2))
            for pt in t2:
                g.add(Dot(pt, radius=0.075, color=MINT))
            return g

        v3d = always_redraw(make_3d_valley)
        self.add(v3d)
        self.play(az_tr.animate.set_value(0.25 + 4.0 * math.pi), run_time=29.5, rate_func=linear)
        self.wait(2.2)
        self.remove(v3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Định lý Hội tụ Backtracking · Bài học 06-03-03", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Bước tối thiểu:  t_min = min(t₀, β/L) = 0.025 (L = 20).", GOLD, 20),
            ("• Định lý:  f(x⁽ᵏ⁾) − f* ≤ ‖x⁽⁰⁾ − x*‖₂² / (2 · t_min · k).", CYAN, 20),
            ("• Tại k = 100: Cố định 0.400 vs Backtracking 0.800 (chỉ 2×).", MINT, 19),
            ("• Vùng phẳng: Backtracking lấy t_k ≫ 1/L, nhanh hơn thực tế!", LAVENDER, 19),
            ("• Bài học 06-03-03 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
