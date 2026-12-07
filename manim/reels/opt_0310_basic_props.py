"""Manim 3D-neon reel (>= 3 min): Three Ways to Prove f(x1,x2) = x1^2 + x1*x2 + x2^2 is Convex.
Lesson: 03-01 Basic Properties and Examples (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-01 ───────────────────────────────────
def f_quad(x1, x2):
    return x1 * x1 + x1 * x2 + x2 * x2

H = np.array([[2.0, 1.0], [1.0, 2.0]])
evals = np.sort(np.linalg.eigvalsh(H))
assert abs(f_quad(2, 0) - 4) < 1e-9 and abs(f_quad(0, 2) - 4) < 1e-9
assert abs(f_quad(1, 1) - 3) < 1e-9 and f_quad(1, 1) <= 0.5 * (f_quad(2, 0) + f_quad(0, 2))
assert np.allclose(evals, [1.0, 3.0]) and abs(np.linalg.det(H) - 3.0) < 1e-9
# Sum-of-squares identity: 0.5*x1^2 + 0.5*x2^2 + 0.5*(x1+x2)^2 == x1^2 + x1*x2 + x2^2
for a, b in [(2, 0), (1, 1), (-1.5, 2.3)]:
    assert abs(0.5 * a * a + 0.5 * b * b + 0.5 * (a + b) ** 2 - f_quad(a, b)) < 1e-9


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


class OptBasicProps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=310)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-01 TÍNH CHẤT CƠ BẢN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Ba Bộ Công Cụ Nhận Diện Hàm Lồi", size=40, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Jensen · Hessian · Tổng Bình Phương", size=34, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        O = np.array([-0.55, 0.15, 0.0])
        sc = 0.92

        def pt(x1, x2):
            return O + np.array([x1 * sc, x2 * sc, 0.0])

        # Tilted ellipses: x1^2 + x1*x2 + x2^2 = c
        def make_contour(c, col, sw=2.4, op=0.65):
            ang = np.linspace(0, 2 * math.pi, 100)
            # In rotated coords u = (x1+x2)/sqrt(2), v = (x1-x2)/sqrt(2): 1.5 u^2 + 0.5 v^2 = c
            u = math.sqrt(c / 1.5) * np.cos(ang)
            v = math.sqrt(c / 0.5) * np.sin(ang)
            x1 = (u + v) / math.sqrt(2)
            x2 = (u - v) / math.sqrt(2)
            pts = [pt(a, b) for a, b in zip(x1, x2)]
            return VMobject(color=col, stroke_width=sw, stroke_opacity=op).set_points_smoothly(pts)

        ax1 = Arrow(pt(-2.0, 0), pt(2.9, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax2 = Arrow(pt(0, -2.0), pt(0, 2.9), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        c1 = make_contour(1.0, TEAL, 2.0, 0.45)
        c3 = make_contour(3.0, MINT, 3.0, 0.85)
        c4 = make_contour(4.0, CYAN, 3.2, 0.90)
        c6 = make_contour(6.0, LAVENDER, 2.0, 0.40)
        l_c3 = Text("f=3", font=SANS, font_size=17, color=MINT).move_to(pt(1.38, 0.72))
        l_c4 = Text("f=4", font=SANS, font_size=17, color=CYAN).move_to(pt(2.08, 0.42))
        contours = VGroup(ax1, ax2, c1, c3, c4, c6, l_c3, l_c4)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Way 1 — Jensen Check on x=(2,0), y=(0,2), z=(1,1)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Cách 1 · Kiểm tra Jensen trên f(x₁,x₂) = x₁² + x₁x₂ + x₂²", color=MINT, size=23, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · Thử hai điểm x = (2, 0), y = (0, 2):", GOLD, 22),
            ("• Cả hai nằm trên đường đồng mức f(2,0) = f(0,2) = 4.", CYAN, 21),
            ("• Trung điểm z = (1, 1) tụt sâu vào trong: f(1, 1) = 3 ≤ 4 ✓", MINT, 21),
            ("• Mọi điểm trên đoạn nối [x, y] đều có f(z) ≤ 4!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(contours), FadeIn(card1), run_time=2.2,
        )

        px, py = pt(2, 0), pt(0, 2)
        seg = Line(px, py, color=GOLD, stroke_width=4.0)
        dx = Dot(px, radius=0.095, color=GOLD)
        dy = Dot(py, radius=0.095, color=GOLD)
        lx = Text("x=(2,0)", font=SANS, font_size=18, color=GOLD).next_to(dx, DOWN, buff=0.14)
        ly = Text("y=(0,2)", font=SANS, font_size=18, color=GOLD).next_to(dy, LEFT, buff=0.14)
        self.play(Create(seg), FadeIn(dx), FadeIn(dy), FadeIn(lx), FadeIn(ly), run_time=1.5)

        th_tr = ValueTracker(0.0)

        def make_jensen_dot():
            th = th_tr.get_value()
            z1 = 2.0 * (1.0 - th)
            z2 = 2.0 * th
            fv = f_quad(z1, z2)
            zp = pt(z1, z2)
            hit = abs(th - 0.5) < 0.04
            col = GOLD if hit else MINT
            dot = Dot(zp, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.8).move_to(zp)
            read = Text(
                f"z=({z1:.2f},{z2:.2f})  ⇒  f(z) = {fv:.2f}  ≤  4.00  ✓",
                font=SANS, font_size=20, color=col,
            ).scale_to_fit_width(5.05).move_to([0, -2.22, 0])
            return VGroup(dot, ring, read)

        j_obj = always_redraw(make_jensen_dot)
        self.add(j_obj)
        self.play(th_tr.animate.set_value(0.5), run_time=8.5, rate_func=smooth)
        lz = Text("z=(1,1): f=3 ✓", font=SANS, font_size=18, color=MINT).next_to(pt(1, 1), UP + RIGHT, buff=0.12)
        self.play(FadeIn(lz), run_time=0.8)
        self.wait(4.5)
        self.play(th_tr.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.0), run_time=7.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.5), run_time=5.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(j_obj)
        self.play(FadeOut(Group(cap1, card1, seg, dx, dy, lx, ly, lz)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Way 2 — Hessian Curvature Sweep v^T H v in [1, 3]
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Cách 2 · Ma trận Hessian H = [[2,1],[1,2]] — Độ cong mọi hướng > 0", color=CYAN, size=21, y=4.08)
        card2 = badge_box([
            ("Chứng minh chặt bằng Hessian ∇²f(x) = [[2, 1], [1, 2]]:", GOLD, 22),
            ("• Vết tr(H) = 4, định thức det(H) = 4 − 1 = 3 > 0.", WHITE, 21),
            ("• Giá trị riêng:  λ₁ = 3 > 0  và  λ₂ = 1 > 0  (∇²f ≻ 0 mọi nơi).", CYAN, 21),
            ("• Độ cong theo mọi phương vᵀHv ∈ [1, 3] → Hàm 1-lồi mạnh!", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        phi_tr = ValueTracker(0.0)
        # Fixed principal axis indicators
        p_e1 = Arrow(O, pt(1.4, 1.4), buff=0, color=PINK, stroke_width=3.0, stroke_opacity=0.6)
        p_e2 = Arrow(O, pt(1.4, -1.4), buff=0, color=GOLD, stroke_width=3.0, stroke_opacity=0.6)
        le1 = Text("λ₁=3", font=SANS, font_size=18, color=PINK).next_to(p_e1.get_end(), UP + RIGHT, buff=0.06)
        le2 = Text("λ₂=1", font=SANS, font_size=18, color=GOLD).next_to(p_e2.get_end(), DOWN + RIGHT, buff=0.06)
        self.play(FadeIn(p_e1), FadeIn(p_e2), FadeIn(le1), FadeIn(le2), run_time=1.2)

        def make_hess_probe():
            phi = phi_tr.get_value()
            vx, vy = math.cos(phi), math.sin(phi)
            curv = 2.0 + math.sin(2.0 * phi)  # v^T H v
            tip = pt(vx * curv * 0.72, vy * curv * 0.72)
            col = PINK if curv > 2.8 else (GOLD if curv < 1.2 else CYAN)
            vec = Arrow(O, tip, buff=0, color=col, stroke_width=5.0)
            dot = Dot(tip, radius=0.10, color=WHITE)
            read = Text(
                f"góc={math.degrees(phi)%360:05.1f}°  ·  độ cong vᵀHv = {curv:.2f}  ≥ 1.0 > 0 ✓",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(vec, dot, read)

        hess_obj = always_redraw(make_hess_probe)
        self.add(hess_obj)
        self.play(phi_tr.animate.set_value(4.0 * math.pi), run_time=35.0, rate_func=linear)
        self.wait(3.2)
        self.remove(hess_obj)
        self.play(FadeOut(Group(cap2, card2, p_e1, p_e2, le1, le2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Restriction to a Line g(t) = f(x0 + t v)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Công cụ cắt lát 1D · Mọi lát cắt g(t) = f(x₀ + tv) đều lồi", color=LAVENDER, size=22, y=4.08)
        card3 = badge_box([
            ("Định lý Cắt lát 1D (Restriction to a Line):", GOLD, 22),
            ("• f(x) lồi trên ℝⁿ ⇔ mọi lát cắt g(t) = f(x₀ + tv) lồi theo t ∈ ℝ.", WHITE, 20),
            ("• Quét đường thẳng theo mọi góc α: g(t) luôn là parabol ngửa lên!", LAVENDER, 21),
            ("• Công cụ cực mạnh để chứng minh −log det(X) lồi trên ma trận!", MINT, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        ang_tr = ValueTracker(0.0)

        def make_slice():
            a = ang_tr.get_value()
            vx, vy = math.cos(a), math.sin(a)
            x0, y0 = 0.55, 0.35
            p_a = pt(x0 - 2.1 * vx, y0 - 2.1 * vy)
            p_b = pt(x0 + 2.1 * vx, y0 + 2.1 * vy)
            sline = Line(p_a, p_b, color=LAVENDER, stroke_width=4.0)
            d0 = Dot(pt(x0, y0), radius=0.09, color=GOLD)
            # Mini 1D parabola inset at bottom of stage
            ts = np.linspace(-1.6, 1.6, 60)
            c_quad = vx * vx + vx * vy + vy * vy  # always in [0.5, 1.5]
            c_lin = 2 * x0 * vx + x0 * vy + y0 * vx + 2 * y0 * vy
            c_0 = f_quad(x0, y0)
            gvals = c_quad * ts * ts + c_lin * ts + c_0
            gpts = [np.array([0.0 + t * 1.15, -2.05 + min(1.3, g * 0.16), 0.0]) for t, g in zip(ts, gvals)]
            mini_curve = VMobject(color=MINT, stroke_width=3.8).set_points_smoothly(gpts)
            read = Text(
                f"g''(t) = 2({c_quad:.2f}) = {2*c_quad:.2f} > 0  ⇒  g(t) luôn lồi ✓",
                font=SANS, font_size=19, color=MINT,
            ).scale_to_fit_width(5.1).move_to([0, -2.35, 0])
            return VGroup(sline, d0, mini_curve, read)

        slice_obj = always_redraw(make_slice)
        self.add(slice_obj)
        self.play(ang_tr.animate.set_value(3.0 * math.pi), run_time=34.0, rate_func=linear)
        self.wait(3.5)
        self.remove(slice_obj)
        self.play(FadeOut(Group(cap3, card3, contours)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Way 3 — Sum-of-Squares Decomposition (Zero Determinants!)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Cách 3 · Tách tổng bình phương — Không cần tính định thức!", color=GOLD, size=23, y=4.08)
        card4 = badge_box([
            ("Phân tích đại số tức thì (chỉ mất 3 giây):", GOLD, 22),
            ("• f(x₁, x₂) = ½ x₁²  +  ½ x₂²  +  ½ (x₁ + x₂)².", WHITE, 22),
            ("• Cả 3 số hạng đều là bình phương hàm tuyến tính (hiển nhiên ≥ 0).", CYAN, 20),
            ("• Tổng các hàm lồi là hàm lồi → Kết luận ngay f lồi trên ℝ² ✓", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Animate stacked radial/bar breakdown along unit circle x=(cos t, sin t)
        t_sos = ValueTracker(0.0)
        bar_labels = VGroup(
            Text("½ x₁²", font=SANS, font_size=20, color=CYAN).move_to([-1.8, -1.65, 0]),
            Text("½ x₂²", font=SANS, font_size=20, color=LAVENDER).move_to([-0.6, -1.65, 0]),
            Text("½ (x₁+x₂)²", font=SANS, font_size=20, color=PINK).move_to([0.75, -1.65, 0]),
            Text("Tổng f", font=SANS, font_size=20, color=GOLD).move_to([2.05, -1.65, 0]),
        )
        base_line = Line([-2.5, -1.35, 0], [2.6, -1.35, 0], color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(FadeIn(bar_labels), Create(base_line), run_time=1.2)

        def make_sos_bars():
            ang = t_sos.get_value()
            x1 = 1.6 * math.cos(ang)
            x2 = 1.6 * math.sin(ang)
            v1 = 0.5 * x1 * x1
            v2 = 0.5 * x2 * x2
            v3 = 0.5 * (x1 + x2) ** 2
            vt = v1 + v2 + v3
            sc_h = 0.85
            xs = [-1.8, -0.6, 0.75, 2.05]
            vals = [v1, v2, v3, vt]
            cols = [CYAN, LAVENDER, PINK, GOLD]
            g = VGroup()
            for bx, bv, col in zip(xs, vals, cols):
                h = max(0.08, bv * sc_h)
                r = RoundedRectangle(
                    width=0.78, height=h, corner_radius=0.08,
                    fill_color=col, fill_opacity=0.72, stroke_color=col, stroke_width=2.2,
                ).move_to([bx, -1.35 + h / 2.0, 0])
                lbl = Text(f"{bv:.2f}", font=SANS, font_size=18, color=WHITE).next_to(r, UP, buff=0.08)
                g.add(r, lbl)
            read = Text(
                f"x=({x1:+.1f},{x2:+.1f})  ·  {v1:.2f} + {v2:.2f} + {v3:.2f} = {vt:.2f}",
                font=SANS, font_size=19, color=GOLD,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            g.add(read)
            return g

        sos_obj = always_redraw(make_sos_bars)
        self.add(sos_obj)
        self.play(t_sos.animate.set_value(4.0 * math.pi), run_time=32.5, rate_func=linear)
        self.wait(3.5)
        self.remove(sos_obj)
        self.play(FadeOut(Group(cap4, card4, bar_labels, base_line)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ba công cụ chứng minh Hàm lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Hình học (Jensen & Epigraph): Dùng được cho cả hàm không trơn.", MINT, 21),
            ("• Giải tích (Hessian ∇²f ⪰ 0):  Kiểm tra nhanh độ cong mọi hướng.", CYAN, 21),
            ("• Cắt lát 1D (f(x₀ + tv)):      Đưa hàm ma trận về hàm một biến.", LAVENDER, 21),
            ("• Cấu trúc (Tổng bình phương):  Nhìn ra tính lồi ngay trong 3 giây!", GOLD, 21),
            ("• Bài học 03-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
