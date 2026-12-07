"""Manim 3D-neon reel (>= 3 min): Cone vs Convex Cone, Counterexample U & 3D Conic Optimization.
Lesson: 02-01-04 Convex cone (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-01-04 ────────────────────────────────
# U = {(x1, 0): x1 >= 0} U {(0, x2): x2 >= 0} (cone, NOT convex!)
X1_U = np.array([1.0, 0.0])
X2_U = np.array([0.0, 1.0])
SUM_U = X1_U + X2_U  # (1, 1) not in U!
assert np.allclose(SUM_U, [1.0, 1.0]) and SUM_U[0] > 0 and SUM_U[1] > 0



def stage_txt(s, col=GOLD, sz=19, y=2.85, max_w=5.25):
    t = Text(s, font=SANS, font_size=sz, color=col)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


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


class OptConvexCone(Scene):
    def construct(self):
        stars = make_starfield(90, seed=214)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · HÌNH NÓN & HÌNH NÓN LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hình Nón & Hình Nón Lồi", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Chùm tia · Phản ví dụ · Bao nón", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        O = np.array([-1.55, -1.25, 0.0])
        sc = 1.05

        def pt(x, y):
            return O + np.array([x * sc, y * sc, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Flashlight Beam Intuition — Scaling θx (θ ≥ 0)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Hình nón (Cone): Đóng dưới nhân không âm θx (θ ≥ 0)", color=GOLD, size=22, y=4.05)
        card1 = badge_box([
            ("Trực giác chùm đèn pin phát ra từ gốc tọa độ 0:", GOLD, 22),
            ("• Tập C là hình nón ⇔ ∀x ∈ C, ∀θ ≥ 0:  θx ∈ C.", CYAN, 21),
            ("• Kéo dài gấp đôi (θ = 2) hay thu về gốc (θ = 0) đều vẫn thuộc C!", MINT, 21),
            ("• Mọi hình nón khác rỗng luôn chứa gốc tọa độ 0 (khi θ = 0).", WHITE, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        ax_x = Arrow(pt(-0.4, 0), pt(3.8, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt(0, -0.4), pt(0, 3.6), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        fan = Polygon(pt(0, 0), pt(3.5, 1.0), pt(1.1, 3.4), fill_color=GOLD, fill_opacity=0.18, stroke_color=GOLD, stroke_width=2.8)
        d0 = Dot(pt(0, 0), radius=0.09, color=WHITE)
        self.play(Create(ax_x), Create(ax_y), FadeIn(fan), FadeIn(d0), run_time=2.0)

        x_base = np.array([1.2, 1.1])
        d_base = Dot(pt(x_base[0], x_base[1]), radius=0.085, color=CYAN)
        l_base = Text("x", font=SANS, font_size=20, color=CYAN).next_to(d_base, UL, buff=0.10)
        self.play(FadeIn(d_base), FadeIn(l_base), run_time=1.0)

        th_tr = ValueTracker(1.0)

        def make_scale_ray():
            th = th_tr.get_value()
            pos = th * x_base
            p = pt(pos[0], pos[1])
            arr = Arrow(pt(0, 0), p if th > 0.05 else pt(0.05, 0.05), buff=0, color=GOLD, stroke_width=5.0)
            dot = Dot(p, radius=0.105, color=WHITE)
            ring = Circle(radius=0.20, color=GOLD, stroke_width=2.6).move_to(p)
            txt = Text(f"θ = {th:.2f} ≥ 0  ⇒  θx = ({pos[0]:.2f}, {pos[1]:.2f}) ∈ C ✓", font=SANS, font_size=20, color=GOLD).move_to([0, 2.85, 0])
            return VGroup(arr, dot, ring, txt)

        ray_obj = always_redraw(make_scale_ray)
        self.add(ray_obj)
        self.play(th_tr.animate.set_value(2.4), run_time=8.0, rate_func=smooth)
        self.wait(3.0)
        self.play(th_tr.animate.set_value(0.0), run_time=8.0, rate_func=smooth)
        self.wait(3.0)
        self.play(th_tr.animate.set_value(2.0), run_time=8.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(ray_obj)
        self.play(FadeOut(Group(cap1, card1, fan, d_base, l_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Non-Convex Cone Counterexample U (Two Positive Axes)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Phản ví dụ: Hình nón U KHÔNG LỒI!", color=CORAL, size=24, y=4.05)
        card2 = badge_box([
            ("Xét U = {(x₁, 0) : x₁ ≥ 0} ∪ {(0, x₂) : x₂ ≥ 0} (2 nửa trục dương):", GOLD, 20),
            ("• Kiểm tra hình nón: θ(3, 0) = (3θ, 0) ∈ U với mọi θ ≥ 0 → LÀ HÌNH NÓN!", MINT, 20),
            ("• Lấy x₁ = (1, 0) ∈ U, x₂ = (0, 1) ∈ U với θ₁ = θ₂ = 1 > 0:", WHITE, 20),
            ("• θ₁x₁ + θ₂x₂ = (1, 1) ∉ U!  ⇒  U KHÔNG PHẢI hình nón lồi!", CORAL, 21),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        u_x = Line(pt(0, 0), pt(3.5, 0), color=CYAN, stroke_width=6.0)
        u_y = Line(pt(0, 0), pt(0, 3.3), color=CYAN, stroke_width=6.0)
        du1 = Dot(pt(1, 0), radius=0.095, color=GOLD)
        lu1 = Text("x₁=(1,0)", font=SANS, font_size=18, color=GOLD).next_to(du1, DOWN, buff=0.14)
        du2 = Dot(pt(0, 1), radius=0.095, color=MINT)
        lu2 = Text("x₂=(0,1)", font=SANS, font_size=18, color=MINT).next_to(du2, LEFT, buff=0.14)
        self.play(Create(u_x), Create(u_y), FadeIn(du1), FadeIn(lu1), FadeIn(du2), FadeIn(lu2), run_time=2.0)

        # First slide θ(3, 0) along x-axis (passes cone test), then add x1 + x2 -> (1, 1) (fails convex cone!)
        ph_u = ValueTracker(0.0)  # 0..1: scaling (3,0); 1..2: summing x1 + x2 -> (1,1)

        def make_u_test():
            v = ph_u.get_value()
            if v <= 1.0:
                th = 0.2 + 0.9 * v
                pos = np.array([3.0 * th, 0.0])
                p = pt(pos[0], pos[1])
                d = Dot(p, radius=0.11, color=MINT)
                ring = Circle(radius=0.20, color=MINT, stroke_width=2.8).move_to(p)
                seg = Line(pt(0, 0), p, color=MINT, stroke_width=4.0)
                txt = Text(f"θ(3, 0) = ({pos[0]:.2f}, 0) ∈ U  ✓ (Là hình nón)", font=SANS, font_size=20, color=MINT).move_to([0, 2.85, 0])
            else:
                u = v - 1.0
                pos = u * X1_U + u * X2_U
                p = pt(pos[0], pos[1])
                bad = u > 0.15
                col = CORAL if bad else GOLD
                d = Dot(p, radius=0.115, color=col)
                ring = Circle(radius=0.22, color=col, stroke_width=3.2).move_to(p)
                seg = Line(pt(1, 0), pt(0, 1), color=CORAL, stroke_width=3.8, stroke_opacity=u)
                txt = Text(f"{u:.2f}x₁ + {u:.2f}x₂ = ({pos[0]:.2f}, {pos[1]:.2f}) ∉ U! ✗", font=SANS, font_size=20, color=col).move_to([0, 2.85, 0])
            return VGroup(seg, d, ring, txt)

        u_obj = always_redraw(make_u_test)
        self.add(u_obj)
        self.play(ph_u.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(3.5)
        self.play(ph_u.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        bad_lbl = Text("(1, 1) ∉ U!", font=SANS, font_size=20, color=CORAL).next_to(pt(1, 1), UR, buff=0.14)
        self.play(FadeIn(bad_lbl), run_time=1.0)
        self.wait(13.5)

        self.remove(u_obj)
        self.play(FadeOut(Group(cap2, card2, bad_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Conic Hull cone(U) = ℝ₊² (Filling the First Quadrant!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Bao Nón cone(U) = ℝ₊² (Hình nón lồi nhỏ nhất)", color=MINT, size=23, y=4.05)
        card3 = badge_box([
            ("Lấy mọi tổ hợp nón  θ₁(1, 0) + θ₂(0, 1) = (θ₁, θ₂)  với θ₁, θ₂ ≥ 0:", GOLD, 20),
            ("• Toàn bộ góc phần tư thứ nhất K = ℝ₊² được lấp đầy trọn vẹn!", MINT, 21),
            ("• K vừa là hình nón vừa lồi: mọi tổ hợp nón đều ở lại trong K!", CYAN, 21),
            ("• cone(U) chính là hình nón lồi NHỎ NHẤT chứa tập U.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        # Sweep angle 0 -> pi/2 to paint the entire first quadrant!
        ang_tr = ValueTracker(0.02)

        def make_hull_sweep():
            a = ang_tr.get_value()
            # Build sector polygon up to angle a clipped nicely inside [0, 3.2]^2
            pts_sec = [pt(0, 0)]
            for k in range(16):
                ak = a * k / 15.0
                r_max = min(3.2 / max(1e-4, math.cos(ak)), 3.2 / max(1e-4, math.sin(ak)))
                r_use = min(3.2, r_max)
                pts_sec.append(pt(r_use * math.cos(ak), r_use * math.sin(ak)))
            poly = Polygon(*pts_sec, fill_color=MINT, fill_opacity=0.25, stroke_color=MINT, stroke_width=2.5)
            tip = pt(2.6 * math.cos(a), 2.6 * math.sin(a))
            ray = Arrow(pt(0, 0), tip, buff=0, color=GOLD, stroke_width=4.5)
            txt = Text(f"cone(U) = ℝ₊² · Quét góc {math.degrees(a):.0f}° / 90°", font=SANS, font_size=21, color=MINT).move_to([0, 2.85, 0])
            return VGroup(poly, ray, txt)

        hull_obj = always_redraw(make_hull_sweep)
        self.add(hull_obj)
        self.play(ang_tr.animate.set_value(math.pi / 2.0 - 0.01), run_time=15.0, rate_func=smooth)
        ok_k = Text("K = ℝ₊² (Hình nón lồi ✓)", font=SANS, font_size=21, color=GOLD).move_to(pt(1.85, 1.85))
        self.play(FadeIn(ok_k), run_time=1.2)
        self.wait(6.0)
        self.play(ang_tr.animate.set_value(math.pi / 4.0), run_time=6.0, rate_func=smooth)
        self.play(ang_tr.animate.set_value(math.pi / 2.0 - 0.01), run_time=6.0, rate_func=smooth)
        self.wait(5.5)

        self.remove(hull_obj)
        self.play(FadeOut(Group(cap3, card3, ax_x, ax_y, d0, u_x, u_y, du1, lu1, du2, lu2, ok_k)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): 3D Rotating Neon Cone — Conic Optimization Unifier
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Hình nón lồi 3D: Xương sống của LP · SOCP · SDP", color=LAVENDER, size=23, y=4.05)
        card4 = badge_box([
            ("Tối ưu hóa nón thống nhất 3 lớp bài toán quan trọng nhất:", GOLD, 21),
            ("• Nón không âm ℝ₊ⁿ  →  Quy hoạch tuyến tính (LP).", CYAN, 21),
            ("• Nón bậc hai (SOC)  →  Quy hoạch nón bậc hai (SOCP).", LAVENDER, 21),
            ("• Nón bán xác định dương S₊ⁿ  →  Quy hoạch bán xác định (SDP).", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        az_tr = ValueTracker(0.0)
        ths = np.linspace(0, 2 * math.pi, 48)

        def make_3d_cone():
            R = rot_matrix(0.45, az_tr.get_value())

            def pr(v):
                rv = R @ v
                return np.array([rv[0] * 0.95, 0.35 + rv[1] * 0.95, 0.0])

            # 3 horizontal rings at z = 0.6, 1.3, 2.0 (shifted by -1.0 so centered)
            rings = []
            for h_val, col_r in [(0.6, CYAN), (1.3, LAVENDER), (2.0, PINK)]:
                pts_r = [pr(np.array([h_val * 0.72 * math.cos(t), h_val * 0.72 * math.sin(t), h_val - 1.1])) for t in ths]
                rings.append(VMobject(color=col_r, stroke_width=3.2).set_points_smoothly(pts_r))
            # 6 generator rays from apex (0,0,-1.1) to top ring
            apex = pr(np.array([0.0, 0.0, -1.1]))
            gens = []
            for k in range(6):
                a = k * math.pi / 3.0
                top_p = pr(np.array([2.0 * 0.72 * math.cos(a), 2.0 * 0.72 * math.sin(a), 2.0 - 1.1]))
                gens.append(Line(apex, top_p, color=GOLD, stroke_opacity=0.65, stroke_width=2.2))
            apex_dot = Dot(apex, radius=0.09, color=WHITE)
            return VGroup(*rings, *gens, apex_dot)

        cone3d = always_redraw(make_3d_cone)
        self.add(cone3d)
        self.play(az_tr.animate.set_value(2.5 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(4.5)
        self.remove(cone3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Hình Nón & Hình Nón Lồi", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Hình nón:  ∀x ∈ C, θ ≥ 0 ⇒ θx ∈ C  (chưa chắc lồi!).", GOLD, 21),
            ("2. Hình nón lồi:  ∀x₁, x₂ ∈ C, θ₁, θ₂ ≥ 0 ⇒ θ₁x₁ + θ₂x₂ ∈ C.", MINT, 21),
            ("3. Phản ví dụ U (2 nửa trục dương): là nón, KHÔNG lồi; cone(U) = ℝ₊².", CORAL, 20),
            ("4. Nền tảng cho bất đẳng thức tổng quát (A ⪰ 0) & đối ngẫu nón.", LAVENDER, 21),
            ("• Bài học 02-01-04 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
