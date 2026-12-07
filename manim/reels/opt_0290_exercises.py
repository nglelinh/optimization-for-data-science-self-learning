"""Manim 3D-neon reel (>= 3 min): Chapter 02 Practical Exercises — Dual Polyhedral Cone, Separation, Hull & Projection.
Lesson: 02-09 Practical Exercises Convex Sets (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-09 ──────────────────────────────────
# Worked example: K = cone{v1=(1,0), v2=(1,2)} => K* = cone{w1=(0,1), w2=(2,-1)}
V1 = np.array([1.0, 0.0])
V2 = np.array([1.0, 2.0])
W1 = np.array([0.0, 1.0])
W2 = np.array([2.0, -1.0])
assert abs(float(W1 @ V1)) < 1e-9 and float(W1 @ V2) == 2.0 > 0
assert abs(float(W2 @ V2)) < 1e-9 and float(W2 @ V1) == 2.0 > 0
ANG_K = math.degrees(math.atan2(2.0, 1.0))  # 63.43 deg
ANG_KS = 180.0 - ANG_K                      # 116.57 deg
assert abs(ANG_K - 63.4349488) < 1e-4

# Ex 3: Simplex C = {x1+x2 <= 1, x1,x2 >= 0}, D = {(2,2)} -> proj = (0.5, 0.5), dist = 3/sqrt(2)
PROJ_D = np.array([0.5, 0.5])
DIST_EX3 = float(np.linalg.norm(np.array([2.0, 2.0]) - PROJ_D))
assert abs(DIST_EX3 - 3.0 / math.sqrt(2.0)) < 1e-9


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


class OptCh02Exercises(Scene):
    def construct(self):
        stars = make_starfield(90, seed=290)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · BÀI TẬP THỰC HÀNH TẬP LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Thực hành Hình học Lồi", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nón đối ngẫu · Phân tách · Bao lồi · Chiếu", size=32, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Exact Worked Example — Polyhedral Dual Cone K* in R^2
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bài mẫu · Tính tay nón đối ngẫu K = cone{(1,0), (1,2)}", color=CYAN, size=23, y=4.05)
        card1 = badge_box([
            ("y ∈ K* ⇔ v₁ᵀy ≥ 0 và v₂ᵀy ≥ 0  (chỉ cần kiểm tra 2 tia sinh!):", GOLD, 20),
            ("• y₁ ≥ 0 (chặt ⇒ w₁ = (0, 1)ᵀ ⊥ v₁)  |  y₁ + 2y₂ ≥ 0 (chặt ⇒ w₂ = (2, −1)ᵀ ⊥ v₂).", CYAN, 19),
            ("• Kết quả: K* = cone{(0, 1)ᵀ, (2, −1)ᵀ}!", MINT, 21),
            ("• Góc(K) ≈ 63.4° (nhọn)  ⇒  Góc(K*) ≈ 116.6° (tù, tổng đúng 180°!).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Draw K (0 deg to 63.43 deg) and K* (-26.57 deg to 90 deg)
        a_v1 = 0.0
        a_v2 = math.atan2(2.0, 1.0)
        a_w2 = math.atan2(-1.0, 2.0)
        a_w1 = math.pi / 2.0
        r_c = 2.15

        def sec(a1, a2, r, col, op):
            pts = [orig] + [orig + np.array([r * math.cos(t), r * math.sin(t), 0]) for t in np.linspace(a1, a2, 32)]
            return Polygon(*pts, color=col, fill_color=col, fill_opacity=op, stroke_width=3.0)

        cone_k = sec(a_v1, a_v2, r_c, CYAN, 0.34)
        arr_v1 = Arrow(orig, orig + np.array([1.7, 0.0, 0]), buff=0, color=CYAN, stroke_width=4.8)
        arr_v2 = Arrow(orig, orig + np.array([0.85, 1.7, 0]), buff=0, color=CYAN, stroke_width=4.8)
        lv1 = Text("v₁=(1,0)", font=SANS, font_size=18, color=CYAN).next_to(arr_v1.get_end(), RIGHT, buff=0.08)
        lv2 = Text("v₂=(1,2)", font=SANS, font_size=18, color=CYAN).next_to(arr_v2.get_end(), UR, buff=0.06)

        self.play(FadeIn(cone_k), Create(arr_v1), Create(arr_v2), FadeIn(lv1), FadeIn(lv2), run_time=2.5)

        # Reveal halfspace 1 (y1 >= 0) and halfspace 2 (y1 + 2y2 >= 0), then K*!
        cone_ks = sec(a_w2, a_w1, r_c * 0.96, GOLD, 0.16)
        arr_w1 = Arrow(orig, orig + np.array([0.0, 1.85, 0]), buff=0, color=GOLD, stroke_width=4.8)
        arr_w2 = Arrow(orig, orig + np.array([1.7, -0.85, 0]), buff=0, color=GOLD, stroke_width=4.8)
        lw1 = Text("w₁=(0,1) ⊥ v₁", font=SANS, font_size=18, color=GOLD).next_to(arr_w1.get_end(), UL, buff=0.08)
        lw2 = Text("w₂=(2,−1) ⊥ v₂", font=SANS, font_size=17, color=GOLD).next_to(arr_w2.get_end(), DOWN, buff=0.10).shift(LEFT * 0.28)

        self.play(FadeIn(cone_ks), Create(arr_w1), Create(arr_w2), FadeIn(lw1), FadeIn(lw2), run_time=3.0)

        # Sweep vector y inside K* showing live dot products v1^T y >= 0 and v2^T y >= 0!
        y_tr = ValueTracker(a_w2)

        def make_dual_verify():
            a = y_tr.get_value()
            yv = np.array([math.cos(a), math.sin(a)])
            d1 = float(V1 @ yv)
            d2 = float(V2 @ yv)
            ok = (d1 >= -1e-4 and d2 >= -1e-4)
            col = MINT if ok else CORAL
            py = orig + np.array([yv[0] * 1.95, yv[1] * 1.95, 0])
            arr = Arrow(orig, py, buff=0, color=col, stroke_width=5.0)
            txt = Text(
                f"v₁ᵀy = {d1:+.2f},  v₂ᵀy = {d2:+.2f}  ⇒  {'y ∈ K* ✓' if ok else 'y ∉ K* ✗'}",
                font=SANS, font_size=19, color=col,
            ).move_to([0, 2.85, 0])
            return VGroup(arr, Dot(py, radius=0.08, color=col), txt)

        dv_dyn = always_redraw(make_dual_verify)
        self.add(dv_dyn)
        self.play(y_tr.animate.set_value(a_w1), run_time=12.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(a_w1 + 0.9), run_time=7.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(a_w2 - 0.6), run_time=9.0, rate_func=smooth)
        self.play(y_tr.animate.set_value(0.35), run_time=5.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(dv_dyn)
        self.play(FadeOut(Group(cap1, card1, cone_k, arr_v1, arr_v2, lv1, lv2, cone_ks, arr_w1, arr_w2, lw1, lw2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Exercise 3 — Separating Hyperplane (Simplex C & Point D=(2,2))
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bài tập 3 · Dựng siêu phẳng tách đơn hình C và điểm D = (2, 2)", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("C = {x₁ + x₂ ≤ 1, x₁, x₂ ≥ 0}  và  D = {(2, 2)}:", GOLD, 21),
            ("• Hình chiếu gần nhất của (2, 2) lên C là x* = (0.5, 0.5) (cách 3/√2).", CYAN, 20),
            ("• Pháp tuyến a = (2,2) − (0.5,0.5) ∥ (1, 1) ⇒ x₁ + x₂ = b.", MINT, 20),
            ("• Mọi b ∈ (1, 4) đều tách chặt; trung trực là x₁ + x₂ = 2.5!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt_e3(x1, x2):
            return np.array([-1.95 + x1 * 1.45, -1.65 + x2 * 1.45, 0.0])

        ax1 = Arrow(pt_e3(-0.2, 0), pt_e3(2.8, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax2 = Arrow(pt_e3(0, -0.2), pt_e3(0, 2.8), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        simp = Polygon(pt_e3(0, 0), pt_e3(1, 0), pt_e3(0, 1),
                       color=CYAN, fill_color=CYAN, fill_opacity=0.32, stroke_width=3.6)
        d_pt = Dot(pt_e3(2, 2), radius=0.11, color=PINK)
        l_d = Text("D = (2, 2)", font=SANS, font_size=19, color=PINK).next_to(d_pt, UR, buff=0.08)
        p_proj = Dot(pt_e3(0.5, 0.5), radius=0.10, color=GOLD)
        l_pr = Text("x* = (0.5, 0.5)", font=SANS, font_size=18, color=GOLD).next_to(p_proj, DL, buff=0.08)
        seg_pr = DashedLine(pt_e3(0.5, 0.5), pt_e3(2, 2), color=GOLD, stroke_width=3.2)

        self.play(Create(ax1), Create(ax2), FadeIn(simp), FadeIn(d_pt), FadeIn(l_d), run_time=2.2)
        self.play(Create(seg_pr), FadeIn(p_proj), FadeIn(l_pr), run_time=2.0)

        # Sweep b in (1, 4) for hyperplane x1 + x2 = b, pausing at midpoint b = 2.5!
        b_tr = ValueTracker(1.25)

        def make_b_sweep():
            bv = b_tr.get_value()
            # Line x1 + x2 = bv clipped nicely
            p_a = pt_e3(bv - 2.6, 2.6)
            p_b = pt_e3(2.6, bv - 2.6)
            ln = Line(p_a, p_b, color=MINT, stroke_width=4.5)
            tag_b = " (Trung trực · Lề cực đại)" if abs(bv - 2.5) < 0.08 else ""
            txt = Text(f"x₁ + x₂ = {bv:.2f} ∈ (1, 4){tag_b}", font=SANS, font_size=18, color=MINT if tag_b else GOLD).move_to([0, 2.85, 0])
            return VGroup(ln, txt)

        b_dyn = always_redraw(make_b_sweep)
        self.add(b_dyn)
        self.play(b_tr.animate.set_value(3.75), run_time=12.0, rate_func=smooth)
        self.play(b_tr.animate.set_value(2.5), run_time=8.5, rate_func=smooth)
        self.wait(4.5)
        self.play(b_tr.animate.set_value(1.5), run_time=5.0, rate_func=smooth)
        self.play(b_tr.animate.set_value(2.5), run_time=3.5, rate_func=smooth)

        self.remove(b_dyn)
        self.play(FadeOut(Group(cap2, card2, ax1, ax2, simp, d_pt, l_d, p_proj, l_pr, seg_pr)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Exercise 4 (Parabola Convex Hull) & Exercise 9 (Carathéodory)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bài tập 4 & 9 · Bao lồi cung Parabol & Định lý Carathéodory", color=PINK, size=22, y=4.05)
        card3 = badge_box([
            ("Bài 4c: Bao lồi của S₃ = {(t, t²) : t ∈ [−1, 1]}:", GOLD, 20),
            ("• conv(S₃) = {(x₁, x₂) : x₁² ≤ x₂ ≤ 1} (mọi điểm trên cung đều cực biên!).", CYAN, 20),
            ("Bài 9 (Carathéodory trong ℝ²): Tối đa n + 1 = 3 điểm đủ tạo mọi điểm!", PINK, 20),
            ("• (0,0) = ¼(1,0)+¼(0,1)+¼(−1,0)+¼(0,−1) rút gọn thành ½(1,0)+½(−1,0)!", MINT, 19),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        lc = np.array([-1.55, 0.25, 0.0])
        rc = np.array([1.55, 0.25, 0.0])

        # Left: Parabola arc S3 and filled convex hull x1^2 <= x2 <= 1
        ts_p = np.linspace(-1.0, 1.0, 48)
        par_pts = [lc + np.array([t * 1.15, (t * t - 0.5) * 2.1, 0]) for t in ts_p]
        par_crv = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(par_pts)
        hull_p = Polygon(*par_pts, color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=0)
        top_ch = Line(par_pts[0], par_pts[-1], color=GOLD, stroke_width=3.6)
        l_p_hdr = Text("conv{(t, t²)}", font=SANS, font_size=20, color=CYAN).move_to(lc + UP * 2.15)

        # Right: Diamond S = {(±1,0), (0,±1)} — Carathéodory reduction from 4 weights -> 2 weights!
        r_p_hdr = Text("Carathéodory (4 → 2 điểm)", font=SANS, font_size=19, color=PINK).move_to(rc + UP * 2.15)
        dm_v = [
            rc + np.array([1.15, 0, 0]),
            rc + np.array([0, 1.15, 0]),
            rc + np.array([-1.15, 0, 0]),
            rc + np.array([0, -1.15, 0]),
        ]
        dm_poly = Polygon(*dm_v, color=PINK, fill_color=PINK, fill_opacity=0.16, stroke_width=3.0)
        dm_dots = VGroup(*[Dot(v, radius=0.09, color=WHITE) for v in dm_v])
        self.play(FadeIn(l_p_hdr), Create(par_crv), FadeIn(r_p_hdr), Create(dm_poly), FadeIn(dm_dots), run_time=2.2)

        # Animate sweeping chords filling parabola hull + Carathéodory weights (0.25,0.25,0.25,0.25) -> (0.5, 0, 0.5, 0)!
        hull_tr = ValueTracker(0.0)

        def make_hull_cara():
            s = hull_tr.get_value()  # 0..1
            # Left: moving chord sweeping upward on parabola
            t_cur = 0.25 + 0.75 * s
            pa = lc + np.array([-t_cur * 1.15, (t_cur * t_cur - 0.5) * 2.1, 0])
            pb = lc + np.array([t_cur * 1.15, (t_cur * t_cur - 0.5) * 2.1, 0])
            ch_l = Line(pa, pb, color=GOLD, stroke_width=3.8)
            # Right: Carathéodory weight transfer: w_horiz = 0.25 + 0.25*s, w_vert = 0.25 - 0.25*s
            wh = 0.25 + 0.25 * s
            wv = 0.25 - 0.25 * s
            # Highlight active segments with thickness proportional to weight
            seg_h = Line(dm_v[0], dm_v[2], color=MINT, stroke_width=2.0 + 8.0 * wh)
            seg_v = Line(dm_v[1], dm_v[3], color=CORAL, stroke_width=max(0.2, 8.0 * wv), stroke_opacity=max(0.05, 4.0 * wv))
            ctr_d = Dot(rc, radius=0.10, color=GOLD)
            w_txt = Text(f"Trọng số: ({wh:.2f}, {wv:.2f}, {wh:.2f}, {wv:.2f})", font=SANS, font_size=17, color=GOLD).move_to(rc + DOWN * 1.85)
            return VGroup(ch_l, seg_h, seg_v, ctr_d, w_txt)

        hc_dyn = always_redraw(make_hull_cara)
        self.add(hc_dyn)
        self.play(FadeIn(hull_p), Create(top_ch), hull_tr.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.wait(4.5)
        self.play(hull_tr.animate.set_value(0.0), run_time=7.0, rate_func=smooth)
        self.play(hull_tr.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(hc_dyn)
        self.play(FadeOut(Group(cap3, card3, par_crv, hull_p, top_ch, l_p_hdr, r_p_hdr, dm_poly, dm_dots)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Exercise 6 — Euclidean Projection onto ℓ₂ Ball vs ℓ∞ Box (clip)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bài tập 6 · Phép chiếu Euclidean lên quả cầu ℓ₂ & hộp ℓ∞", color=MINT, size=22, y=4.05)
        card4 = badge_box([
            ("proj_C(x₀) = argmin_{x∈C} ‖x − x₀‖₂ (duy nhất với mọi tập lồi đóng!):", GOLD, 20),
            ("• Trái (Cầu ℓ₂ bán kính r): kéo dọc bán kính r · x₀ / ‖x₀‖₂.", CYAN, 20),
            ("• Phải (Hộp ℓ∞ [−r, r]²): cắt từng tọa độ clip(x₀, −r, r) cực nhanh!", MINT, 20),
            ("• Phép chiếu là viên gạch nền tảng của Projected Gradient Descent!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        r_b = 0.85
        l_b_hdr = Text("Chiếu cầu ℓ₂ (r·x₀/‖x₀‖₂)", font=SANS, font_size=18, color=CYAN).move_to(lc + UP * 2.15)
        r_b_hdr = Text("Chiếu hộp ℓ∞ (clip)", font=SANS, font_size=18, color=MINT).move_to(rc + UP * 2.15)
        c_l2 = Circle(radius=r_b, color=CYAN, fill_color=CYAN, fill_opacity=0.24, stroke_width=3.2).move_to(lc)
        c_li = Square(side_length=2 * r_b, color=MINT, fill_color=MINT, fill_opacity=0.24, stroke_width=3.2).move_to(rc)
        self.play(FadeIn(l_b_hdr), FadeIn(r_b_hdr), Create(c_l2), Create(c_li), run_time=2.0)

        # Orbit external point x0 around both shapes and show live projection ray!
        orb_p = ValueTracker(0.3)

        def make_proj_duo():
            a = orb_p.get_value()
            rx = 1.42 * math.cos(a)
            ry = 1.42 * math.sin(a)
            # Left: L2 projection
            x0_l = lc + np.array([rx, ry, 0])
            norm_r = math.hypot(rx, ry)
            px_l = lc + np.array([r_b * rx / norm_r, r_b * ry / norm_r, 0])
            ray_l = DashedLine(x0_l, px_l, color=GOLD, stroke_width=3.2)
            # Right: L_inf clip projection
            x0_r = rc + np.array([rx, ry, 0])
            px_r = rc + np.array([max(-r_b, min(r_b, rx)), max(-r_b, min(r_b, ry)), 0])
            ray_r = DashedLine(x0_r, px_r, color=GOLD, stroke_width=3.2)
            return VGroup(
                ray_l, Dot(x0_l, radius=0.09, color=PINK), Dot(px_l, radius=0.10, color=GOLD),
                ray_r, Dot(x0_r, radius=0.09, color=PINK), Dot(px_r, radius=0.10, color=GOLD),
            )

        pr_dyn = always_redraw(make_proj_duo)
        self.add(pr_dyn)
        self.play(orb_p.animate.set_value(0.3 + 2.0 * math.pi), run_time=20.0, rate_func=linear)
        self.play(orb_p.animate.set_value(0.3 + 3.0 * math.pi), run_time=10.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(pr_dyn)
        self.play(FadeOut(Group(cap4, card4, l_b_hdr, r_b_hdr, c_l2, c_li)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Bốn kỹ năng thực hành cốt lõi Chương 02", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Nón đối ngẫu đa diện: K = cone{vᵢ} ⇒ K* = {y : vᵢᵀy ≥ 0, ∀i}.", CYAN, 21),
            ("2. Siêu phẳng phân tách: tìm cặp gần nhất (x*, y*), lấy trung trực!", GOLD, 21),
            ("3. Bao lồi & Carathéodory: mọi điểm trong conv(S) ⊂ ℝⁿ cần ≤ n + 1 đỉnh.", PINK, 21),
            ("4. Phép chiếu Euclidean: cầu ℓ₂ (co bán kính) · hộp ℓ∞ (clip từng chiều).", MINT, 21),
            ("• Bài học 02-09 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
