"""Manim 3D-neon reel (>= 3 min): Convex Functions Overview — Chord, Tangent Underestimator & 4 Pillars.
Lesson: 03-00 Convex Functions (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix, depth_sorted_glow_tube,
)

# ── Verified mathematics from lesson 03-00 ───────────────────────────────────
# Convex f(x) = x^2 at x=1: T(y) = 2y - 1
assert 3**2 == 9 and 2 * 3 - 1 == 5 and 9 >= 5
# Non-convex g(x) = x^3 at x=1: T_g(y) = 3y - 2
assert (-3)**3 == -27 and 3 * (-3) - 2 == -11 and -27 < -11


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


class OptCh03Overview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=300)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · TỔNG QUAN HÀM LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Địa Hình Của Hàm Lồi", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Dây Cung · Tiếp Tuyến · Bốn Trụ Cột", size=34, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Stage coordinate helper for f(x) = x^2: x in [-2.6, 3.2], y in [-2, 9.5]
        def pt_sq(x, y):
            px = -0.35 + x * 0.86
            py = -1.75 + y * 0.44
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt_sq(-2.6, 0), pt_sq(3.3, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt_sq(0, -1.5), pt_sq(0, 9.8), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        lx = Text("x", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.10)
        ly = Text("y", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.10)

        xs_sq = np.linspace(-2.5, 3.1, 140)
        pts_sq = [pt_sq(x, x * x) for x in xs_sq]
        curve_sq = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts_sq)
        glow_sq = VMobject(color=CYAN, stroke_width=11.0, stroke_opacity=0.16).set_points_smoothly(pts_sq)
        lbl_sq = Text("f(x) = x²", font=SANS, font_size=21, color=CYAN).move_to(pt_sq(-1.75, 7.6))
        sq_base = VGroup(ax_x, ax_y, lx, ly, glow_sq, curve_sq, lbl_sq)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Chord Always Above Graph (Jensen) on f(x) = x^2
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phép màu 1 · Mọi dây cung luôn nằm phía trên đồ thị", color=MINT, size=24, y=4.08)
        card1 = badge_box([
            ("Bất đẳng thức Jensen (Bậc 0 — không cần đạo hàm):", GOLD, 22),
            ("• Lấy hai điểm x₁, x₂ trên parabol f(x) = x².", WHITE, 21),
            ("• Điểm trung gian z = θx₁ + (1−θ)x₂ luôn nằm DƯỚI dây cung!", MINT, 21),
            ("• f(z) ≤ θf(x₁) + (1−θ)f(x₂) với mọi θ ∈ [0, 1].", CYAN, 21),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(sq_base), FadeIn(card1), run_time=2.2,
        )

        th_tr = ValueTracker(0.15)
        x2_tr = ValueTracker(2.6)

        def make_chord():
            x1 = -1.8
            x2 = x2_tr.get_value()
            th = th_tr.get_value()
            z = th * x1 + (1.0 - th) * x2
            fz = z * z
            cz = th * (x1 * x1) + (1.0 - th) * (x2 * x2)
            p1, p2 = pt_sq(x1, x1 * x1), pt_sq(x2, x2 * x2)
            pf, pc = pt_sq(z, fz), pt_sq(z, cz)
            chord = Line(p1, p2, color=GOLD, stroke_width=3.6)
            gap = Line(pf, pc, color=MINT, stroke_width=4.0)
            d1 = Dot(p1, radius=0.085, color=GOLD)
            d2 = Dot(p2, radius=0.085, color=GOLD)
            df = Dot(pf, radius=0.095, color=CYAN)
            dc = Dot(pc, radius=0.095, color=GOLD)
            read = Text(
                f"θ={th:.2f}  ·  f(z)={fz:.2f}  ≤  dây cung={cz:.2f}  (chênh +{cz - fz:.2f})",
                font=SANS, font_size=19, color=MINT,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(chord, gap, d1, d2, df, dc, read)

        chord_obj = always_redraw(make_chord)
        self.add(chord_obj)
        self.play(th_tr.animate.set_value(0.85), run_time=10.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.50), x2_tr.animate.set_value(3.0), run_time=9.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.22), x2_tr.animate.set_value(2.0), run_time=9.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.50), x2_tr.animate.set_value(2.6), run_time=6.0, rate_func=smooth)
        self.wait(2.3)
        self.remove(chord_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Global Tangent Underestimator on f(x) = x^2 at x = 1
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phép màu 2 · Tiếp tuyến f(x)=x² tại x=1 là chặn dưới toàn cục", color=CYAN, size=22, y=4.08)
        card2 = badge_box([
            ("Ví dụ bài học · f(x) = x² tại x = 1:", GOLD, 22),
            ("• Tiếp tuyến:  T(y) = f(1) + f'(1)(y − 1) = 2y − 1.", CYAN, 21),
            ("• Tại y = 3:  f(3) = 9  ≥  T(3) = 2(3) − 1 = 5  (hở +4).", WHITE, 21),
            ("• Tổng quát:  f(y) − T(y) = (y − 1)² ≥ 0 với mọi y ∈ ℝ ✓", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        tang_line = Line(pt_sq(-0.6, -2.2), pt_sq(3.2, 5.4), color=GOLD, stroke_width=3.8)
        d_x1 = Dot(pt_sq(1.0, 1.0), radius=0.095, color=GOLD)
        l_x1 = Text("x=1", font=SANS, font_size=18, color=GOLD).next_to(d_x1, DOWN + RIGHT, buff=0.10)
        l_tang = Text("T(y)=2y−1", font=SANS, font_size=18, color=GOLD).move_to(pt_sq(2.45, 2.9))
        self.play(Create(tang_line), FadeIn(d_x1), FadeIn(l_x1), FadeIn(l_tang), run_time=1.6)

        y_tr = ValueTracker(-1.2)

        def make_tang_probe():
            y = y_tr.get_value()
            fy = y * y
            ty = 2.0 * y - 1.0
            pf = pt_sq(y, fy)
            pt_t = pt_sq(y, max(-2.2, ty))
            hit3 = abs(y - 3.0) < 0.08
            col = GOLD if hit3 else MINT
            gap = Line(pt_t, pf, color=col, stroke_width=4.2)
            df = Dot(pf, radius=0.095, color=CYAN)
            dt = Dot(pt_t, radius=0.095, color=col)
            read = Text(
                f"y={y:+.2f}  ·  f(y)={fy:.2f}  ≥  T(y)={ty:+.2f}  (chênh = (y−1)² = {(y-1)**2:.2f})",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(gap, df, dt, read)

        probe_sq = always_redraw(make_tang_probe)
        self.add(probe_sq)
        self.play(y_tr.animate.set_value(3.0), run_time=12.0, rate_func=smooth)
        hit_lbl = Text("y=3: 9 ≥ 5 ✓", font=SANS, font_size=18, color=GOLD).next_to(pt_sq(3.0, 9.0), LEFT, buff=0.15)
        self.play(FadeIn(hit_lbl), run_time=0.8)
        self.wait(4.5)
        self.play(y_tr.animate.set_value(-1.5), run_time=8.5, rate_func=smooth)
        self.play(y_tr.animate.set_value(3.0), run_time=8.0, rate_func=smooth)
        self.wait(3.5)

        self.remove(probe_sq)
        self.play(FadeOut(Group(cap2, card2, tang_line, d_x1, l_x1, l_tang, hit_lbl, sq_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~44s): Counter-example g(x) = x^3 Piercing Tangent at y = -3
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phản ví dụ · g(x) = x³ đâm xuyên xuống dưới tiếp tuyến!", color=CORAL, size=23, y=4.08)
        card3 = badge_box([
            ("Ví dụ bài học · Hàm không lồi g(x) = x³ tại x = 1:", GOLD, 22),
            ("• Tiếp tuyến tại x = 1:  T_g(y) = 1 + 3(y − 1) = 3y − 2.", WHITE, 21),
            ("• Tại y = −3:  g(−3) = −27  <  T_g(−3) = −11  (đâm xuyên!).", CORAL, 21),
            ("• Đồ thị tụt xuống dưới tiếp tuyến → g(x) = x³ KHÔNG LỒI ✗", PINK, 21),
        ], y=-4.85, h=2.65, accent=CORAL)

        # Stage coordinate helper for g(x) = x^3: x in [-3.3, 2.4], y in [-30, 14]
        def pt_cb(x, y):
            px = 0.45 + x * 0.80
            py = 1.15 + y * 0.095
            return np.array([px, py, 0.0])

        ax_x3 = Arrow(pt_cb(-3.3, 0), pt_cb(2.5, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y3 = Arrow(pt_cb(0, -30), pt_cb(0, 15), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        xs_cb = np.linspace(-3.1, 2.35, 160)
        pts_cb = [pt_cb(x, x**3) for x in xs_cb]
        curve_cb = VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly(pts_cb)
        glow_cb = VMobject(color=CORAL, stroke_width=11.0, stroke_opacity=0.16).set_points_smoothly(pts_cb)
        tang_cb = Line(pt_cb(-3.2, 3 * (-3.2) - 2), pt_cb(2.4, 3 * 2.4 - 2), color=GOLD, stroke_width=3.6)
        d_c1 = Dot(pt_cb(1.0, 1.0), radius=0.09, color=GOLD)
        l_cb = Text("g(x) = x³", font=SANS, font_size=21, color=CORAL).move_to(pt_cb(1.5, 11.5))
        l_tc = Text("T_g(y)=3y−2", font=SANS, font_size=18, color=GOLD).move_to(pt_cb(-1.6, -1.5))
        cb_base = VGroup(ax_x3, ax_y3, glow_cb, curve_cb, tang_cb, d_c1, l_cb, l_tc)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(cb_base), run_time=1.6)

        yc_tr = ValueTracker(2.0)

        def make_cb_probe():
            y = yc_tr.get_value()
            gy = y**3
            ty = 3.0 * y - 2.0
            pg = pt_cb(y, gy)
            pt_t = pt_cb(y, ty)
            viol = gy < ty - 0.05
            col = CORAL if viol else MINT
            gap = Line(pg, pt_t, color=col, stroke_width=4.5)
            dg = Dot(pg, radius=0.095, color=CORAL)
            dt = Dot(pt_t, radius=0.095, color=GOLD)
            sign = "<" if viol else "≥"
            status = "VI PHẠM ✗" if viol else "OK ✓"
            read = Text(
                f"y={y:+.2f}  ·  g(y)={gy:+.1f}  {sign}  T_g(y)={ty:+.1f}   [{status}]",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(gap, dg, dt, read)

        probe_cb = always_redraw(make_cb_probe)
        self.add(probe_cb)
        self.play(yc_tr.animate.set_value(-3.0), run_time=14.0, rate_func=smooth)
        pierce_lbl = Text("y=−3: −27 < −11 ✗", font=SANS, font_size=18, color=CORAL).next_to(pt_cb(-3.0, -27.0), RIGHT, buff=0.14)
        self.play(FadeIn(pierce_lbl), run_time=0.9)
        self.wait(5.0)
        self.play(yc_tr.animate.set_value(1.8), run_time=9.0, rate_func=smooth)
        self.play(yc_tr.animate.set_value(-3.0), run_time=8.5, rate_func=smooth)
        self.wait(3.8)

        self.remove(probe_cb)
        self.play(FadeOut(Group(cap3, card3, cb_base, pierce_lbl)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): 3D Neon Convex Bowl — 4 Pillars of Chapter 03
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · 4 nhánh trụ cột xây dựng Lý thuyết Hàm lồi", color=LAVENDER, size=23, y=4.08)
        card4 = badge_box([
            ("Bốn nhánh trụ cột xuyên suốt Chương 03:", GOLD, 22),
            ("• (1) 3 Đặc trưng: Jensen (B0), Tiếp tuyến (B1), Hessian ⪰ 0 (B2).", CYAN, 20),
            ("• (2) Quy tắc bảo toàn tính lồi (DCP): tổng dương, max, phối cảnh.", MINT, 20),
            ("• (3) Liên hợp Fenchel f*(y)  &  (4) Mở rộng: Giả lồi, Log-lõm.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.0)
        # Precompute 3D paraboloid meridian & level ring curves
        theta_ring = np.linspace(0, 2 * math.pi, 48, endpoint=False)
        rings_3d = [
            np.column_stack([r * np.cos(theta_ring), r * np.sin(theta_ring), np.full_like(theta_ring, 0.48 * r * r - 1.1)])
            for r in (0.7, 1.35, 2.0)
        ]
        u_mer = np.linspace(-2.0, 2.0, 36)
        mers_3d = [
            np.column_stack([u_mer * math.cos(a), u_mer * math.sin(a), 0.48 * u_mer * u_mer - 1.1])
            for a in (0.0, math.pi / 2.0)
        ]

        def make_3d_bowl():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            cols = [MINT, CYAN, LAVENDER]
            for pts3, col in zip(rings_3d, cols):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 1.05, 0.35 + p[1] * 1.05, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=4.0).set_points_smoothly(pts2))
            for pts3, col in zip(mers_3d, (GOLD, PINK)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 1.05, 0.35 + p[1] * 1.05, 0.0]) for p in rot]
                g.add(VMobject(color=col, stroke_width=3.6, stroke_opacity=0.85).set_points_smoothly(pts2))
            # Glowing minimum dot at bottom (0, 0, -1.1)
            bot = np.array([0.0, 0.0, -1.1]) @ R.T
            bp = np.array([bot[0] * 1.05, 0.35 + bot[1] * 1.05, 0.0])
            g.add(Dot(bp, radius=0.13, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.5).move_to(bp))
            return g

        bowl_obj = always_redraw(make_3d_bowl)
        self.add(bowl_obj)
        self.play(az_tr.animate.set_value(4.0 * math.pi), run_time=28.0, rate_func=linear)
        self.wait(3.2)
        self.remove(bowl_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ba đặc trưng vàng của Hàm lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Bậc 0 (Jensen):       f(θx + (1−θ)y) ≤ θf(x) + (1−θ)f(y)", MINT, 21),
            ("• Bậc 1 (Tiếp tuyến):   f(y) ≥ f(x) + ∇f(x)ᵀ(y − x)", CYAN, 21),
            ("• Bậc 2 (Hessian):      ∇²f(x) ⪰ 0  trên miền lồi dom f", GOLD, 21),
            ("• Ý nghĩa vàng: Mọi cực tiểu địa phương đều là CỰC TIỂU TOÀN CỤC!", LAVENDER, 20),
            ("• Bài học 03-00 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
