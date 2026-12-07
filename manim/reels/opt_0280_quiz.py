"""Manim 3D-neon reel (>= 3 min): Chapter 02 Convex Sets Quiz Review & Diagnostic Traps.
Lesson: 02-08 Quiz Convex Sets (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-08 ──────────────────────────────────
# Q22: A(0,0), B(2,0), C(1,2) -> (1,1) = 0.25 A + 0.25 B + 0.5 C
PT_A = np.array([0.0, 0.0])
PT_B = np.array([2.0, 0.0])
PT_C = np.array([1.0, 2.0])
PT_IN = 0.25 * PT_A + 0.25 * PT_B + 0.5 * PT_C
assert np.allclose(PT_IN, np.array([1.0, 1.0]))

# Set B union counterexample: midpoint of (0,0) and (3,0) is (1.5, 0) outside both radius-1 disks
MID_B = 0.5 * (np.array([0.0, 0.0]) + np.array([3.0, 0.0]))
assert abs(MID_B[0] - 1.5) < 1e-9 and np.linalg.norm(MID_B) > 1.0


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


class OptCh02Quiz(Scene):
    def construct(self):
        stars = make_starfield(90, seed=280)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · ÔN TẬP TRẮC NGHIỆM TẬP LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("3 Trục phân biệt & Bẫy Quiz", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Trọng số θ · Chẩn đoán 3 tập · p-Chuẩn", size=32, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): The 4 Weight Rules (Affine vs Convex vs Cone vs Subspace)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Trục 1: Phân biệt theo điều kiện trọng số θ", color=CYAN, size=23, y=4.05)
        card1 = badge_box([
            ("Ghi nhớ nhanh 4 họ tập hợp qua θ₁x₁ + θ₂x₂ (Câu 1–5):", GOLD, 21),
            ("• Affine (Σθᵢ = 1, θ ∈ ℝ): cả ĐƯỜNG THẲNG đi qua x₁, x₂.", CYAN, 20),
            ("• Lồi (Σθᵢ = 1, θᵢ ≥ 0): chỉ ĐOẠN THẲNG nối x₁, x₂ (0 ≤ θ ≤ 1).", MINT, 20),
            ("• Nón lồi (θᵢ ≥ 0): cả HÌNH QUẠT tia xuất phát từ gốc 0!", PINK, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        p1 = orig + np.array([-1.35, 0.45, 0])
        p2 = orig + np.array([1.25, 1.35, 0])
        o_pt = orig + np.array([0.0, -1.65, 0])
        d_o = Dot(o_pt, radius=0.08, color=WHITE)
        l_o = Text("0", font=SANS, font_size=19, color=WHITE).next_to(d_o, DOWN, buff=0.1)
        d1 = Dot(p1, radius=0.10, color=GOLD)
        d2 = Dot(p2, radius=0.10, color=GOLD)
        l1 = Text("x₁", font=SANS, font_size=21, color=GOLD).next_to(d1, UL, buff=0.1)
        l2 = Text("x₂", font=SANS, font_size=21, color=GOLD).next_to(d2, UR, buff=0.1)

        # Full affine line & convex segment & cone wedge
        dv = p2 - p1
        aff_line = Line(p1 - 0.55 * dv, p2 + 0.55 * dv, color=CYAN, stroke_width=3.6, stroke_opacity=0.75)
        cvx_seg = Line(p1, p2, color=MINT, stroke_width=6.0)
        r1 = o_pt + (p1 - o_pt) * 1.28
        r2 = o_pt + (p2 - o_pt) * 1.28
        cone_w = Polygon(o_pt, r1, r2, color=PINK, fill_color=PINK, fill_opacity=0.18, stroke_width=2.6)

        self.play(FadeIn(d_o), FadeIn(l_o), FadeIn(d1), FadeIn(d2), FadeIn(l1), FadeIn(l2), run_time=1.8)
        self.play(Create(aff_line), run_time=1.8)

        # Sweep theta from -0.45 to 1.45 showing Affine (outside [0,1]) vs Convex (inside [0,1])!
        th_q = ValueTracker(-0.45)

        def make_theta_probe():
            th = th_q.get_value()
            pos = th * p1 + (1.0 - th) * p2
            in_seg = (0.0 <= th <= 1.0)
            col = MINT if in_seg else CYAN
            tag_t = "ĐOẠN LỒI (0 ≤ θ ≤ 1) ✓" if in_seg else "NGOÀI ĐOẠN (Chỉ Affine!)"
            dot_t = Dot(pos, radius=0.12, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=3.0).move_to(pos)
            txt = Text(f"θ = {th:+.2f}  ⇒  {tag_t}", font=SANS, font_size=20, color=col).move_to([0, 2.95, 0])
            return VGroup(ring, dot_t, txt)

        th_dyn = always_redraw(make_theta_probe)
        self.add(th_dyn)
        self.play(Create(cvx_seg), th_q.animate.set_value(1.45), run_time=16.0, rate_func=linear)
        self.play(th_q.animate.set_value(0.5), run_time=5.0, rate_func=smooth)
        self.remove(th_dyn)

        # Reveal Convex Cone wedge (theta1, theta2 >= 0)
        cone_lbl = Text("Nón lồi: θ₁x₁ + θ₂x₂ (θ₁, θ₂ ≥ 0, không cần tổng = 1)", font=SANS, font_size=19, color=PINK).move_to([0, 2.85, 0])
        self.play(FadeIn(cone_w), FadeIn(cone_lbl), run_time=2.5)
        # Sweep a point inside the cone with growing scale
        sc_tr = ValueTracker(0.25)

        def make_cone_ray():
            s = sc_tr.get_value()
            pt = o_pt + s * (0.45 * (p1 - o_pt) + 0.55 * (p2 - o_pt))
            return VGroup(Arrow(o_pt, pt, buff=0, color=GOLD, stroke_width=4.5), Dot(pt, radius=0.09, color=WHITE))

        cr_dyn = always_redraw(make_cone_ray)
        self.add(cr_dyn)
        self.play(sc_tr.animate.set_value(1.35), run_time=8.0, rate_func=smooth)
        self.play(sc_tr.animate.set_value(0.45), run_time=4.5, rate_func=smooth)
        self.remove(cr_dyn)

        self.play(FadeOut(Group(cap1, card1, d_o, l_o, d1, d2, l1, l2, aff_line, cvx_seg, cone_w, cone_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Exact Lesson 3-Set Diagnostic (A: Convex, B: Non-Convex, C: Convex Cone)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Chẩn đoán nhanh 3 tập hợp trong ℝ² (Ví dụ bài học)", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("Kiểm tra nhanh 3 tập A, B, C trước khi làm 25 câu trắc nghiệm:", GOLD, 20),
            ("• A = {x₁²+x₂² ≤ 4} ∩ {x₁+x₂ ≥ 1}: Giao hình tròn & nửa KG ⇒ LỒI ✓!", MINT, 20),
            ("• B = Hợp 2 hình tròn tâm (0,0) & (3,0): trung điểm (1.5,0) ∉ B ⇒ KHÔNG LỒI ✗!", CORAL, 20),
            ("• C = {x₂ ≥ |x₁|}: Hình nón chuẩn chữ V ⇒ HÌNH NÓN LỒI ✓!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Sub-scene 2A: Set A (disk radius 2 intersected with x1 + x2 >= 1)
        sc_a = 0.92
        disk_a = Circle(radius=2.0 * sc_a, color=CYAN, stroke_opacity=0.45, stroke_width=2.2).move_to(orig)
        # Points on circle where x1 + x2 >= 1: x1 + x2 = 1 intersects r=2 at angles around pi/4 +/- acos(1/(2*sqrt(2)))
        ang_h = math.acos(1.0 / (2.0 * math.sqrt(2.0)))
        ths_a = np.linspace(math.pi / 4.0 - ang_h, math.pi / 4.0 + ang_h, 48)
        cap_pts = [orig + np.array([2.0 * sc_a * math.cos(t), 2.0 * sc_a * math.sin(t), 0]) for t in ths_a]
        set_a = Polygon(*cap_pts, color=MINT, fill_color=MINT, fill_opacity=0.35, stroke_width=3.8)
        hp_a = Line(orig + np.array([-1.4, 2.32, 0]), orig + np.array([2.32, -1.4, 0]), color=GOLD, stroke_width=2.8)
        lbl_a = Text("Tập A: Giao hình tròn & nửa không gian ⇒ LỒI ✓", font=SANS, font_size=20, color=MINT).move_to([0, 2.85, 0])
        self.play(Create(disk_a), Create(hp_a), FadeIn(set_a), FadeIn(lbl_a), run_time=2.5)
        self.wait(6.5)
        self.play(FadeOut(Group(disk_a, hp_a, set_a, lbl_a)), run_time=0.8)

        # Sub-scene 2B: Set B (union of 2 disjoint disks at (0,0) and (3,0), radius 1)
        b_c1 = orig + np.array([-1.35, 0.0, 0])
        b_c2 = orig + np.array([1.35, 0.0, 0])
        bd1 = Circle(radius=0.90, color=CORAL, fill_color=CORAL, fill_opacity=0.28, stroke_width=3.5).move_to(b_c1)
        bd2 = Circle(radius=0.90, color=CORAL, fill_color=CORAL, fill_opacity=0.28, stroke_width=3.5).move_to(b_c2)
        b_seg = Line(b_c1, b_c2, color=GOLD, stroke_width=4.2)
        b_mid = Dot(orig, radius=0.12, color=CORAL)
        b_lbl = Text("Tập B: Hợp 2 hình tròn ⇒ (1.5, 0) ∉ B ⇒ KHÔNG LỒI ✗", font=SANS, font_size=19, color=CORAL).move_to([0, 2.85, 0])
        b_mtxt = Text("Trung điểm (1.5, 0) ∉ B!", font=SANS, font_size=19, color=GOLD).next_to(b_mid, UP, buff=0.35)
        self.play(Create(bd1), Create(bd2), FadeIn(b_lbl), run_time=2.0)
        self.play(Create(b_seg), GrowFromCenter(b_mid), FadeIn(b_mtxt), run_time=2.5)
        self.wait(7.0)
        self.play(FadeOut(Group(bd1, bd2, b_seg, b_mid, b_lbl, b_mtxt)), run_time=0.8)

        # Sub-scene 2C: Set C = {x2 >= |x1|} (V-shaped convex cone!)
        v_o = orig + DOWN * 1.45
        c_poly = Polygon(v_o, v_o + np.array([-2.1, 2.1, 0]), v_o + np.array([2.1, 2.1, 0]),
                         color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=3.6)
        c_lbl = Text("Tập C = {x₂ ≥ |x₁|}: Vừa là nón vừa lồi ⇒ NÓN LỒI ✓", font=SANS, font_size=19, color=CYAN).move_to([0, 2.85, 0])
        self.play(FadeIn(c_poly), FadeIn(c_lbl), run_time=2.0)
        # Sweep convex/conic sum inside V-cone
        cv_tr = ValueTracker(0.0)

        def make_v_check():
            s = cv_tr.get_value()
            u1 = np.array([-0.85, 1.15, 0]) * (0.6 + 0.35 * math.sin(s))
            u2 = np.array([0.95, 1.25, 0]) * (0.6 + 0.35 * math.cos(s))
            us = 0.7 * (u1 + u2)
            a1 = Arrow(v_o, v_o + u1, buff=0, color=GOLD, stroke_width=3.8)
            a2 = Arrow(v_o, v_o + u2, buff=0, color=PINK, stroke_width=3.8)
            a3 = Arrow(v_o, v_o + us, buff=0, color=MINT, stroke_width=4.8)
            return VGroup(a1, a2, a3)

        vc_dyn = always_redraw(make_v_check)
        self.add(vc_dyn)
        self.play(cv_tr.animate.set_value(2.0 * math.pi), run_time=14.0, rate_func=linear)
        self.wait(2.5)
        self.remove(vc_dyn)

        self.play(FadeOut(Group(cap2, card2, c_poly, c_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Quiz Visual Drills — Norm Balls (p >= 1 vs p < 1) & Q22 Triangle
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Bẫy Câu 12 (p-Chuẩn) & Câu 22 (Bao lồi tam giác)", color=PINK, size=22, y=4.05)
        card3 = badge_box([
            ("Hai câu trắc nghiệm kinh điển hay gây bẫy:", GOLD, 21),
            ("• Câu 12: Hình cầu chuẩn ‖x‖_p ≤ 1 LỒI với mọi p ≥ 1 (ℓ₁, ℓ₂, ℓ∞)!", MINT, 20),
            ("• Khi p < 1 (ví dụ p = 0.5): bị lõm vào trong ⇒ KHÔNG phải chuẩn, KHÔNG lồi!", CORAL, 20),
            ("• Câu 22: (1,1) = 0.25(0,0) + 0.25(2,0) + 0.5(1,2) nằm trong tam giác ✓!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Morph p-norm ball smoothly: p = 4.0 -> 2.0 -> 1.0 -> 0.5 -> 2.0!
        p_tr = ValueTracker(4.0)
        ths_p = np.linspace(0, 2 * math.pi, 160)

        def make_pball():
            p = p_tr.get_value()
            is_cvx = (p >= 0.99)
            col = MINT if is_cvx else CORAL
            pts = []
            for t in ths_p:
                ct, st = math.cos(t), math.sin(t)
                r = (abs(ct) ** p + abs(st) ** p) ** (-1.0 / p)
                pts.append(orig + np.array([r * ct * 1.75, r * st * 1.75, 0]))
            shp = Polygon(*pts, color=col, fill_color=col, fill_opacity=0.24, stroke_width=4.0)
            # Test chord between (1, 0) and (0, 1)
            q1 = orig + np.array([1.75, 0, 0])
            q2 = orig + np.array([0, 1.75, 0])
            ch = Line(q1, q2, color=GOLD if is_cvx else CORAL, stroke_width=3.8)
            mid = 0.5 * (q1 + q2)
            dm = Dot(mid, radius=0.09, color=GOLD if is_cvx else CORAL)
            st = f"p = {p:.2f} ≥ 1  ⇒  HÌNH CẦU LỒI ✓" if is_cvx else f"p = {p:.2f} < 1  ⇒  LÕM, KHÔNG LỒI ✗"
            txt = Text(st, font=SANS, font_size=21, color=col).move_to([0, 2.85, 0])
            return VGroup(shp, ch, dm, txt)

        pb_dyn = always_redraw(make_pball)
        self.add(pb_dyn)
        self.play(p_tr.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        self.wait(2.0)
        self.play(p_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(2.0)
        self.play(p_tr.animate.set_value(0.5), run_time=9.0, rate_func=smooth)
        self.wait(4.0)
        self.play(p_tr.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        self.wait(2.0)

        self.remove(pb_dyn)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Separating vs Supporting Hyperplane & Operations Checklist
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Trục 2 & 3: Phép toán bảo toàn & 2 Định lý siêu phẳng", color=MINT, size=22, y=4.05)
        card4 = badge_box([
            ("Không bao giờ nhầm ở Câu 13–15 và Câu 25:", GOLD, 21),
            ("• Phép toán bảo toàn lồi: Giao ✓ · Affine ✓ · Phối cảnh ✓  |  Hợp ✗ · Hiệu ✗.", CYAN, 20),
            ("• Siêu phẳng PHÂN TÁCH: dùng cho HAI tập lồi rời nhau (C ∩ D = ∅).", MINT, 20),
            ("• Siêu phẳng HỖ TRỢ: dùng tại 1 điểm BIÊN x₀ ∈ ∂C của MỘT tập lồi!", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        lc = np.array([-1.55, 0.25, 0.0])
        rc = np.array([1.55, 0.25, 0.0])

        # Left: Separating (2 disjoint convex disks)
        l_hdr = Text("PHÂN TÁCH (2 tập)", font=SANS, font_size=20, color=MINT).move_to(lc + UP * 2.15)
        ld1 = Circle(radius=0.58, color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=3.0).move_to(lc + LEFT * 0.72)
        ld2 = Circle(radius=0.58, color=PINK, fill_color=PINK, fill_opacity=0.28, stroke_width=3.0).move_to(lc + RIGHT * 0.72)
        l_sub = Text("aᵀx ≤ b ≤ aᵀy", font=SANS, font_size=18, color=GOLD).move_to(lc + DOWN * 1.95)

        # Right: Supporting (1 convex disk + boundary point x0)
        r_hdr = Text("HỖ TRỢ (1 tập, biên ∂C)", font=SANS, font_size=20, color=PINK).move_to(rc + UP * 2.15)
        rd1 = Circle(radius=0.95, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.28, stroke_width=3.0).move_to(rc)
        r_sub = Text("aᵀx ≤ aᵀx₀ (x₀ ∈ ∂C)", font=SANS, font_size=18, color=GOLD).move_to(rc + DOWN * 1.95)

        self.play(FadeIn(l_hdr), Create(ld1), Create(ld2), FadeIn(l_sub),
                  FadeIn(r_hdr), Create(rd1), FadeIn(r_sub), run_time=2.2)

        # Animate both hyperplanes moving smoothly in sync!
        q4_tr = ValueTracker(0.0)

        def make_sep_sup_compare():
            t = q4_tr.get_value()
            # Left: gently tilting separating line
            ang_l = 0.22 * math.sin(t)
            dv_l = np.array([-math.sin(ang_l), math.cos(ang_l), 0]) * 1.55
            sep_l = Line(lc - dv_l, lc + dv_l, color=MINT, stroke_width=4.2)
            # Right: rolling supporting tangent around rd1
            nv_r = np.array([math.cos(t), math.sin(t), 0])
            tv_r = np.array([-math.sin(t), math.cos(t), 0])
            x0 = rc + nv_r * 0.95
            sup_r = Line(x0 - tv_r * 1.15, x0 + tv_r * 1.15, color=GOLD, stroke_width=4.2)
            dx0 = Dot(x0, radius=0.09, color=WHITE)
            return VGroup(sep_l, sup_r, dx0)

        q4_dyn = always_redraw(make_sep_sup_compare)
        self.add(q4_dyn)
        self.play(q4_tr.animate.set_value(4.0 * math.pi), run_time=28.5, rate_func=linear)
        self.wait(4.5)

        self.remove(q4_dyn)
        self.play(FadeOut(Group(cap4, card4, l_hdr, ld1, ld2, l_sub, r_hdr, rd1, r_sub)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Exam Cheat-Sheet
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Bảng chốt nhanh 25 câu Quiz Chương 02", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Trọng số: Affine (Σθ=1) · Lồi (Σθ=1, θ≥0) · Nón lồi (θ≥0).", CYAN, 21),
            ("2. Bảo toàn lồi: Giao ✓, Affine ✓, Phối cảnh ✓  |  Hợp ✗, Hiệu ✗.", GOLD, 21),
            ("3. Hình cầu p-chuẩn: lồi với MỌI p ≥ 1; p < 1 bị lõm (không lồi!).", PINK, 21),
            ("4. Phân tách (2 tập rời nhau) vs Hỗ trợ (tại điểm biên x₀ của 1 tập).", MINT, 21),
            ("• Bài học 02-08 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
