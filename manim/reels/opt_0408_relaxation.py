"""Manim 3D-neon reel (>= 3 min): Relaxation — IP vs LP Gap, Exact Circle Relaxation & 3D Geometry.
Lesson: 04-08 Relaxation (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-08 ───────────────────────────────────
# Example 1: min -5x1 - 4x2 s.t. 2x1 + 2x2 <= 3, x1, x2 in {0, 1}
f_ip_star = min(-5 * x1 - 4 * x2 for x1 in (0, 1) for x2 in (0, 1) if 2 * x1 + 2 * x2 <= 3)
assert f_ip_star == -5
# LP relaxation: x1, x2 in [0, 1], 2x1 + 2x2 <= 3 -> x_relax = (1, 0.5), f_relax = -7
f_lp_star = -5 * 1.0 - 4 * 0.5
assert f_lp_star == -7.0 and f_lp_star <= f_ip_star and (f_ip_star - f_lp_star) == 2.0
# Example 2: min -x1 - x2 s.t. x1^2 + x2^2 = 2 -> relaxed to <= 2 -> x* = (1, 1), f* = -2
assert 1.0**2 + 1.0**2 == 2.0 and (-1.0 - 1.0) == -2.0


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


class OptRelaxation(Scene):
    def construct(self):
        stars = make_starfield(90, seed=408)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-08 · LÀM GIẢN (NỚI LỎNG)", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Kỹ Thuật Nới Lỏng Lồi", size=45, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Cận Dưới LP · Khoảng Cách Nguyên · Nới Lỏng Chặt", size=29, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~43s): Example 1 — IP vs LP Relaxation (Integrality Gap = 2)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Nới lỏng LP cho bài toán nguyên {0, 1} → [0, 1]", color=MINT, size=23, y=4.08)
        card1 = badge_box([
            ("Ví dụ 1 · min f(x) = −5x₁ − 4x₂   s.t. 2x₁ + 2x₂ ≤ 3:", GOLD, 21),
            ("• Gốc x ∈ {0, 1}²: điểm khả thi (0,0), (0,1), (1,0) → f* = −5.", WHITE, 20),
            ("• Nới lỏng x ∈ [0, 1]²: đạt đỉnh x̃* = (1, 0.5) → f_relax* = −7.", CYAN, 20),
            ("• Cận dưới: f_relax* = −7 ≤ −5 = f*  (khoảng cách nguyên = 2)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt_ip(x1, x2):
            px = -1.85 + x1 * 2.55
            py = -1.35 + x2 * 2.55
            return np.array([px, py, 0.0])

        ax1 = Arrow(pt_ip(-0.2, 0), pt_ip(1.65, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax2 = Arrow(pt_ip(0, -0.2), pt_ip(0, 1.65), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=18, color=WHITE).next_to(ax1.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂", font=SANS, font_size=18, color=WHITE).next_to(ax2.get_end(), RIGHT, buff=0.08)

        # LP relaxed polytope: (0,0), (1,0), (1,0.5), (0.5,1), (0,1)
        poly_lp = Polygon(
            pt_ip(0, 0), pt_ip(1, 0), pt_ip(1, 0.5), pt_ip(0.5, 1), pt_ip(0, 1),
            fill_color=CYAN, fill_opacity=0.22, stroke_color=CYAN, stroke_width=3.2,
        )
        cut_line = Line(pt_ip(0.2, 1.3), pt_ip(1.3, 0.2), color=CORAL, stroke_width=3.0)
        cut_lbl = Text("2x₁+2x₂=3", font=SANS, font_size=17, color=CORAL).move_to(pt_ip(1.18, 0.88))

        # Integer dots
        d00 = Dot(pt_ip(0, 0), radius=0.11, color=GOLD)
        d10 = Dot(pt_ip(1, 0), radius=0.12, color=GOLD)
        d01 = Dot(pt_ip(0, 1), radius=0.11, color=GOLD)
        d11 = Dot(pt_ip(1, 1), radius=0.10, color=CORAL)
        t10 = Text("(1,0)\nf*=-5", font=SANS, font_size=16, color=GOLD).next_to(d10, DOWN + RIGHT, buff=0.08)
        t11 = Text("(1,1) ✗", font=SANS, font_size=16, color=CORAL).next_to(d11, UP + RIGHT, buff=0.08)
        ip_base = VGroup(ax1, ax2, lx1, lx2, poly_lp, cut_line, cut_lbl, d00, d10, d01, d11, t10, t11)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(ip_base), FadeIn(card1), run_time=2.2,
        )

        # Sweep objective -5x1 - 4x2 = c from c = 0 down to c = -7
        c_tr = ValueTracker(0.0)

        def make_ip_sweep():
            c = c_tr.get_value()
            # -5x1 - 4x2 = c -> x2 = (-c - 5x1)/4
            xa = max(-0.15, (-c - 4.0 * 1.45) / 5.0)
            xb = min(1.50, (-c + 4.0 * 0.15) / 5.0)
            ya = (-c - 5.0 * xa) / 4.0
            yb = (-c - 5.0 * xb) / 4.0
            ln = Line(pt_ip(xa, ya), pt_ip(xb, yb), color=GOLD if c >= -5.05 else MINT, stroke_width=4.0)
            # Moving probe: from (0,0) -> (1,0) for c in [0,-5], then (1,0) -> (1,0.5) for c in [-5,-7]
            if c >= -5.0:
                u = np.clip(-c / 5.0, 0.0, 1.0)
                px1, px2 = u, 0.0
            else:
                u = np.clip((-c - 5.0) / 2.0, 0.0, 1.0)
                px1, px2 = 1.0, 0.5 * u
            pt = pt_ip(px1, px2)
            col = MINT if c < -5.1 else GOLD
            dot = Dot(pt, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.4).move_to(pt)
            tag_s = "ĐỈNH LP x̃*=(1, 0.5)!" if c <= -6.85 else ("Đỉnh nguyên x*=(1,0)" if abs(c + 5.0) < 0.25 else "Đang hạ mục tiêu...")
            read = Text(
                f"f = {c:.2f}   ·   x=({px1:.2f}, {px2:.2f})   ·   {tag_s}",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(ln, dot, ring, read)

        ip_sweep = always_redraw(make_ip_sweep)
        self.add(ip_sweep)
        self.play(c_tr.animate.set_value(-5.0), run_time=10.5, rate_func=smooth)
        self.wait(2.5)
        self.play(c_tr.animate.set_value(-7.0), run_time=10.5, rate_func=smooth)
        rl_lbl = Text("x̃*=(1, 0.5)\nf_relax*=-7", font=SANS, font_size=16, color=MINT).next_to(
            pt_ip(1.0, 0.5), RIGHT, buff=0.12
        )
        self.play(FadeIn(rl_lbl), run_time=0.8)
        self.wait(3.5)
        self.play(c_tr.animate.set_value(-5.0), run_time=5.5, rate_func=smooth)
        self.play(c_tr.animate.set_value(-7.0), run_time=5.5, rate_func=smooth)
        self.wait(1.0)

        self.remove(ip_sweep)
        self.play(FadeOut(Group(cap1, card1, ip_base, rl_lbl)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~43s): Example 2 — Exact Relaxation of Non-Affine Circle
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Nới lỏng chặt: Đường tròn x₁² + x₂² = 2 → Hình tròn ≤ 2", color=CYAN, size=22, y=4.08)
        card2 = badge_box([
            ("Ví dụ 2 · min (−x₁ − x₂)   s.t. x₁² + x₂² = 2 (phi lồi!):", GOLD, 21),
            ("• Nới lỏng thành hình tròn LỒI:  x₁² + x₂² ≤ 2  (tâm O, R = √2).", CYAN, 20),
            ("• Hàm mục tiêu đẩy nghiệm sát ra biên tại x̃* = (1, 1) với f* = −2.", MINT, 20),
            ("• Vì 1² + 1² = 2 (thỏa gốc) → NỚI LỎNG CHẶT TUYỆT ĐỐI ✓", GOLD, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt_c(x1, x2):
            return np.array([x1 * 1.18, 0.35 + x2 * 1.18, 0.0])

        ax_cx = Arrow(pt_c(-2.0, 0), pt_c(2.1, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_cy = Arrow(pt_c(0, -2.0), pt_c(0, 2.1), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        R_pix = math.sqrt(2.0) * 1.18
        disk = Circle(radius=R_pix, fill_color=CYAN, fill_opacity=0.0, stroke_color=CORAL, stroke_width=4.4).move_to(pt_c(0, 0))
        glow_d = Circle(radius=R_pix, stroke_color=CYAN, stroke_width=10.0, stroke_opacity=0.16).move_to(pt_c(0, 0))
        lbl_eq = Text("x₁² + x₂² = 2 (rỗng, phi lồi)", font=SANS, font_size=18, color=CORAL).move_to(pt_c(0.0, 1.72))
        c_base = VGroup(ax_cx, ax_cy, glow_d, disk, lbl_eq)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(c_base), run_time=1.6)
        # Morph hollow circle into filled convex disk
        lbl_in = Text("x₁² + x₂² ≤ 2 (hình tròn LỒI!)", font=SANS, font_size=18, color=CYAN).move_to(pt_c(0.0, 1.72))
        self.play(
            disk.animate.set_fill(CYAN, opacity=0.22).set_stroke(CYAN, width=4.2),
            Transform(lbl_eq, lbl_in),
            run_time=2.8,
        )

        # Sweep objective -x1 - x2 = c from c = +1.8 down to c = -2.0
        oc_tr = ValueTracker(1.6)

        def make_circle_sweep():
            c = oc_tr.get_value()
            # Line x1 + x2 = -c, centered at (-c/2, -c/2) with direction (1, -1)
            mx, my = -c / 2.0, -c / 2.0
            p1 = pt_c(mx - 1.35, my + 1.35)
            p2 = pt_c(mx + 1.35, my - 1.35)
            ln = Line(p1, p2, color=GOLD, stroke_width=4.0)
            # Best point inside disk along (1, 1) direction
            t = np.clip(-c / 2.0, -1.0, 1.0)
            pt = pt_c(t, t)
            hit = abs(c + 2.0) < 0.08
            col = GOLD if hit else MINT
            dot = Dot(pt, radius=0.12, color=col)
            ring = Circle(radius=0.24, color=col, stroke_width=2.5).move_to(pt)
            r2 = 2.0 * t * t
            st = "NỚI LỎNG CHẶT (x₁²+x₂²=2) ✓" if hit else f"x₁²+x₂² = {r2:.2f} ≤ 2"
            read = Text(
                f"−x₁−x₂ = {c:+.2f}   ·   {st}",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(ln, dot, ring, read)

        c_sweep = always_redraw(make_circle_sweep)
        self.add(c_sweep)
        self.play(oc_tr.animate.set_value(-2.0), run_time=14.0, rate_func=smooth)
        ex_lbl = Text("x̃*=(1,1) ∈ C gốc!\nf* = −2 ✓", font=SANS, font_size=17, color=GOLD).next_to(
            pt_c(1.0, 1.0), RIGHT, buff=0.14
        )
        self.play(FadeIn(ex_lbl), run_time=0.9)
        self.wait(4.5)
        self.play(oc_tr.animate.set_value(0.4), run_time=8.0, rate_func=smooth)
        self.play(oc_tr.animate.set_value(-2.0), run_time=8.5, rate_func=smooth)
        self.wait(1.5)

        self.remove(c_sweep)
        self.play(FadeOut(Group(cap2, card2, c_base, ex_lbl)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~39s): Monotonicity — Expanding C -> C_hull -> C_outer
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Tính đơn điệu: C ⊆ C̃ ⇒ f_relax* ≤ f* luôn đúng", color=GOLD, size=22, y=4.08)
        card3 = badge_box([
            ("Nguyên lý mở rộng tập khả thi (Feasible Set Enlargement):", GOLD, 21),
            ("• Càng nới lỏng C ⊆ C̃₁ ⊆ C̃₂, tập tìm kiếm càng rộng ra.", WHITE, 20),
            ("• Giá trị cực tiểu chỉ có thể GIẢM hoặc GIỮ NGUYÊN: f̃₂* ≤ f̃₁* ≤ f*.", MINT, 20),
            ("• Ứng dụng lớn: ℓ₀ → ℓ₁ (Lasso), rank(X) → ‖X‖* (Nuclear Norm).", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        rad_tr = ValueTracker(0.75)

        def make_enlarge():
            r = rad_tr.get_value()
            # Inner original non-convex star/set represented by 4 corner dots at +-0.75
            # Outer expanding convex square/circle of radius r
            c0 = Circle(radius=0.75, color=CORAL, stroke_width=3.2, fill_color=CORAL, fill_opacity=0.14).move_to([0, 0.55, 0])
            c_exp = Circle(radius=r, color=CYAN, stroke_width=4.0, fill_color=CYAN, fill_opacity=0.16).move_to([0, 0.55, 0])
            # Linear objective minimizes y (lowest point on circle)
            p_orig = np.array([0.0, 0.55 - 0.75, 0.0])
            p_rel = np.array([0.0, 0.55 - r, 0.0])
            d_o = Dot(p_orig, radius=0.10, color=CORAL)
            d_r = Dot(p_rel, radius=0.11, color=MINT)
            gap = Line(p_orig, p_rel, color=GOLD, stroke_width=4.0)
            f_orig = -2.0
            f_rel = -2.0 - 2.5 * (r - 0.75)
            read = Text(
                f"Bán kính C̃ = {r:.2f}  ·  f_relax* = {f_rel:.2f}  ≤  f* = {f_orig:.2f}",
                font=SANS, font_size=19, color=MINT,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(c_exp, c0, gap, d_o, d_r, read)

        enl_obj = always_redraw(make_enlarge)
        self.add(enl_obj)
        self.play(rad_tr.animate.set_value(2.15), run_time=13.0, rate_func=smooth)
        self.wait(3.0)
        self.play(rad_tr.animate.set_value(1.25), run_time=9.5, rate_func=smooth)
        self.play(rad_tr.animate.set_value(2.15), run_time=9.5, rate_func=smooth)
        self.wait(1.6)

        self.remove(enl_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon Tilted Plane Over Convex Disk x1^2 + x2^2 <= 2
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Hình học 3D: Mặt phẳng f(x) = −x₁ − x₂ trên đĩa lồi", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Trực quan 3D cho Ví dụ 2 (Nới lỏng chặt):", GOLD, 21),
            ("• Vành đỏ dưới đáy: đường tròn gốc x₁² + x₂² = 2 (phi lồi).", CORAL, 20),
            ("• Mặt nghiêng neon phía trên: z = −x₁ − x₂ trên cả đĩa ≤ 2.", CYAN, 20),
            ("• Điểm thấp nhất rơi đúng lên vành biên tại (1, 1, −2)!", GOLD, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        th_ring = np.linspace(0, 2 * math.pi, 52, endpoint=False)
        R_val = math.sqrt(2.0)
        base_ring = np.column_stack([R_val * np.cos(th_ring), R_val * np.sin(th_ring), np.full_like(th_ring, -1.2)])
        tilt_ring = np.column_stack([
            R_val * np.cos(th_ring),
            R_val * np.sin(th_ring),
            0.55 * (-R_val * np.cos(th_ring) - R_val * np.sin(th_ring)),
        ])
        inner_ring = np.column_stack([
            0.5 * R_val * np.cos(th_ring),
            0.5 * R_val * np.sin(th_ring),
            0.55 * (-0.5 * R_val * np.cos(th_ring) - 0.5 * R_val * np.sin(th_ring)),
        ])
        opt_3d = np.array([1.0, 1.0, -1.1])

        az_tr = ValueTracker(0.4)

        def make_3d_relax():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.06, azim=az)
            g = VGroup()

            def proj_arr(arr):
                rot = arr @ R.T
                pts = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in rot]
                pts.append(pts[0])
                return pts

            g.add(VMobject(color=CORAL, stroke_width=4.0).set_points_smoothly(proj_arr(base_ring)))
            g.add(VMobject(color=CYAN, stroke_width=4.4).set_points_smoothly(proj_arr(tilt_ring)))
            g.add(VMobject(color=LAVENDER, stroke_width=3.2, stroke_opacity=0.80).set_points_smoothly(proj_arr(inner_ring)))
            # Vertical struts connecting rim to tilted plane
            for idx in (0, 13, 26, 39):
                p0 = base_ring[idx] @ R.T
                p1 = tilt_ring[idx] @ R.T
                g.add(Line(
                    np.array([p0[0] * 1.15, 0.35 + p0[1] * 1.15, 0.0]),
                    np.array([p1[0] * 1.15, 0.35 + p1[1] * 1.15, 0.0]),
                    color=TEAL, stroke_width=2.0, stroke_opacity=0.6,
                ))
            op = opt_3d @ R.T
            op2 = np.array([op[0] * 1.15, 0.35 + op[1] * 1.15, 0.0])
            g.add(Dot(op2, radius=0.13, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.6).move_to(op2))
            return g

        r3d_obj = always_redraw(make_3d_relax)
        self.add(r3d_obj)
        self.play(az_tr.animate.set_value(0.4 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.2)
        self.remove(r3d_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Sức mạnh của Nới lỏng Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Định nghĩa:     Thay C bởi tập lồi C̃ ⊇ C  ⇒  f_relax* ≤ f*", CYAN, 21),
            ("• Nới lỏng chặt:  Nếu x̃* ∈ C gốc  ⇒  x̃* chính là nghiệm tối ưu gốc!", GOLD, 20),
            ("• Đẳng thức lồi:  h(x) = 0 (phi affine)  →  nới lỏng thành h(x) ≤ 0.", MINT, 20),
            ("• Kinh điển:      {0,1} → [0,1] (LP),  ℓ₀ → ℓ₁ (Lasso),  rank → ‖·‖*.", LAVENDER, 20),
            ("• Bài học 04-08 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
