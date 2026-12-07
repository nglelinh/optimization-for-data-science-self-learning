"""Manim 3D-neon reel (>= 3 min): Chapter 01-04 Brief History of Convex Optimization — 3 Waves, Simplex vs IPM & Central Path.
Lesson: 01-04 Lịch sử ngắn gọn về tối ưu hóa lồi (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 01-04 ────────────────────────────────
# Central path example: min x s.t. x >= 0 => x* = 0, p* = 0
# Log-barrier: min phi_t(x) = t*x - ln(x) => phi_t'(x) = t - 1/x = 0 => x*(t) = 1/t
def x_central(t):
    return 1.0 / t

assert abs(x_central(1.0) - 1.0) < 1e-9
assert abs(x_central(10.0) - 0.1) < 1e-9
assert abs(x_central(1000.0) - 0.001) < 1e-9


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


class OptCh01History(Scene):
    def construct(self):
        stars = make_starfield(90, seed=104)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~38s): Three Historical Waves (1900 -> 2026)
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 01 · BÀI 01-04 · LƯỢC SỬ TỐI ƯU HÓA LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Một Thế kỷ Tối ưu hóa Lồi", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Từ Simplex 1947 đến Kỷ nguyên AI", size=39, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Ba làn sóng lịch sử kiến tạo các bộ giải hiện đại", color=SKY, size=24, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        card1 = badge_box([
            ("Ba làn sóng lớn của tối ưu hóa lồi:", GOLD, 22),
            ("• 1900–1970: Nền tảng (Minkowski, Kantorovich, von Neumann, KKT).", CYAN, 20),
            ("• 1947–1994: Thuật toán đa thức (Simplex, Ellipsoid, Điểm trong).", MINT, 20),
            ("• 2000–nay: CVX/CVXPY, ADMM, SGD/Adam cho hàng tỷ tham số AI!", PINK, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(card1), run_time=1.2)

        # Vertical glowing timeline inside the stage
        spine = Line([-1.65, 2.55, 0], [-1.65, -1.85, 0], color=TEAL, stroke_width=4.0)
        milestones = [
            ("1900s", "Minkowski · Kantorovich · KKT", SKY, 2.25),
            ("1947", "Dantzig · Thuật toán Simplex", GOLD, 1.35),
            ("1979", "Khachiyan · Ellipsoid (LP ∈ P)", LAVENDER, 0.45),
            ("1984", "Karmarkar · Điểm trong O(n³·⁵L)", CYAN, -0.45),
            ("1994", "Nesterov–Nemirovski · Tự điều hòa", MINT, -1.35),
        ]
        self.play(Create(spine), run_time=1.4)
        ms_objs = VGroup()
        for yr, desc, col, cy in milestones:
            dot = Dot([-1.65, cy, 0], radius=0.11, color=col)
            yr_t = Text(yr, font=SANS, font_size=20, color=col).move_to([-2.32, cy, 0])
            box = RoundedRectangle(width=3.85, height=0.64, corner_radius=0.14, fill_color="#091d24", fill_opacity=0.9, stroke_color=col, stroke_width=2.0).move_to([0.65, cy, 0])
            dt = Text(desc, font=SANS, font_size=17, color=WHITE)
            if dt.width > 3.55:
                dt.scale_to_fit_width(3.55)
            dt.move_to(box.get_center())
            row = VGroup(dot, yr_t, box, dt)
            ms_objs.add(row)
            self.play(FadeIn(row, shift=RIGHT * 0.15), run_time=2.2)
            self.wait(1.4)

        self.wait(14.6)
        self.play(FadeOut(Group(cap1, card1, spine, ms_objs)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Simplex (1947) vs Interior-Point Method (1984)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Simplex (đi dọc cạnh biên) vs. Điểm trong (xuyên lòng đa diện)", color=GOLD, size=22, y=4.05)
        card2 = badge_box([
            ("Hai triết lý giải quy hoạch tuyến tính kinh điển:", GOLD, 22),
            ("• Simplex (Dantzig 1947): nhảy qua các đỉnh biên — nhanh thực tế.", CORAL, 20),
            ("• Nhưng trường hợp xấu nhất có thể mất số bước hàm mũ!", WHITE, 20),
            ("• Điểm trong (Karmarkar 1984): đi xuyên lòng trong, đa thức O(n³·⁵L)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        orig = np.array([0.0, 0.25, 0.0])
        verts = [
            orig + np.array([-1.9, -1.5, 0]),
            orig + np.array([1.2, -1.7, 0]),
            orig + np.array([2.1, -0.2, 0]),
            orig + np.array([1.3, 1.65, 0]),
            orig + np.array([-0.8, 1.85, 0]),
            orig + np.array([-2.1, 0.4, 0]),
        ]
        poly = Polygon(*verts, fill_color=TEAL, fill_opacity=0.22, stroke_color=TEAL, stroke_width=3.0)
        opt_star = Dot(verts[3], radius=0.12, color=GOLD)
        opt_lbl = Text("x* (Đỉnh tối ưu)", font=SANS, font_size=19, color=GOLD).next_to(opt_star, UP, buff=0.16)

        self.play(FadeIn(poly), FadeIn(opt_star), FadeIn(opt_lbl), run_time=1.8)

        # Simplex path: v0 -> v1 -> v2 -> v3 along boundary
        simp_pts = [verts[0], verts[1], verts[2], verts[3]]
        simp_path = VMobject(color=CORAL, stroke_width=4.5).set_points_as_corners(simp_pts)
        simp_dot = Dot(verts[0], radius=0.10, color=CORAL)
        simp_lbl = Text("Simplex (1947)", font=SANS, font_size=19, color=CORAL).move_to([1.35, -1.95, 0])

        # Interior-point central path: smooth curve inside polytope from center to v3
        ipm_pts = [
            orig + np.array([-0.4, -0.2, 0]),
            orig + np.array([0.2, 0.1, 0]),
            orig + np.array([0.75, 0.55, 0]),
            orig + np.array([1.12, 1.15, 0]),
            verts[3],
        ]
        ipm_path = VMobject(color=MINT, stroke_width=4.5).set_points_smoothly(ipm_pts)
        ipm_dot = Dot(ipm_pts[0], radius=0.10, color=MINT)
        ipm_lbl = Text("Điểm trong (1984)", font=SANS, font_size=19, color=MINT).move_to([-0.95, 0.55, 0])

        self.play(FadeIn(simp_dot), FadeIn(simp_lbl), run_time=0.8)
        self.play(Create(simp_path), MoveAlongPath(simp_dot, simp_path), run_time=9.0, rate_func=linear)
        self.wait(2.5)
        self.play(FadeIn(ipm_dot), FadeIn(ipm_lbl), run_time=0.8)
        self.play(Create(ipm_path), MoveAlongPath(ipm_dot, ipm_path), run_time=9.0, rate_func=smooth)
        self.wait(15.7)

        self.play(FadeOut(Group(cap2, card2, poly, opt_star, opt_lbl, simp_path, simp_dot, simp_lbl, ipm_path, ipm_dot, ipm_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~48s): Central Path Worked Example phi_t(x) = t*x - ln(x)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Đường trung tâm · min x (x ≥ 0) với rào chắn −(1/t) ln(x)", color=CYAN, size=22, y=4.05)
        card3 = badge_box([
            ("Giải chính xác φ_t'(x) = t − 1/x = 0  ⇒  x*(t) = 1/t :", GOLD, 22),
            ("• t = 1 ⇒ x* = 1.000   |   t = 10 ⇒ x* = 0.100", CYAN, 21),
            ("• t = 1000 ⇒ x* = 0.001 (sai số đối ngẫu luôn đúng bằng 1/t!)", MINT, 20),
            ("• Bức tường −ln(x) → +∞ giữ nghiệm an toàn trong miền x > 0.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        def pt3(x, y):
            sx = -2.15 + x * 2.15
            sy = -1.65 + y * 1.12
            return np.array([sx, sy, 0.0])

        ax3_x = Arrow(pt3(-0.2, 0), pt3(2.3, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax3_y = Arrow(pt3(0, -0.3), pt3(0, 3.85), buff=0, color=CORAL, stroke_width=3.2)
        wall_lbl = Text("Rào x = 0", font=SANS, font_size=18, color=CORAL).move_to(pt3(0.32, 3.6))
        orig_line = DashedLine(pt3(0, 0), pt3(2.2, 2.2), color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        orig_lbl = Text("f(x) = x", font=SANS, font_size=18, color=WHITE).move_to(pt3(1.95, 2.35))

        self.play(Create(ax3_x), Create(ax3_y), FadeIn(wall_lbl), Create(orig_line), FadeIn(orig_lbl), run_time=2.0)

        # Animate log10(t) from 0 (t=1) to 2.5 (t~316) so x*(t) glides smoothly to 0+
        logt_tr = ValueTracker(0.0)

        def make_barrier():
            lt = logt_tr.get_value()
            tv = 10.0 ** lt
            xs_opt = 1.0 / tv
            # Plot normalized barrier curve b_t(x) = x - (1/t)*ln(x) + (1/t)*ln(1/t) shifted nicely
            # Or directly y = x - (1/t)*ln(x), clipped to y <= 3.7
            xs = np.linspace(max(0.008, 0.12 / tv), 2.2, 130)
            pts = []
            for xv in xs:
                yv = xv - (1.0 / tv) * math.log(xv)
                if -0.2 <= yv <= 3.75:
                    pts.append(pt3(xv, yv))
            g = VGroup()
            if len(pts) > 2:
                g.add(VMobject(color=CYAN, stroke_width=4.2).set_points_smoothly(pts))
            y_opt = xs_opt - (1.0 / tv) * math.log(xs_opt)
            if y_opt <= 3.7:
                p_opt = pt3(xs_opt, y_opt)
                g.add(DashedLine(pt3(xs_opt, 0), p_opt, color=MINT, stroke_width=2.0))
                g.add(Dot(p_opt, radius=0.16, color=GOLD).set_opacity(0.35))
                g.add(Dot(p_opt, radius=0.09, color=GOLD))
            g.add(Text(f"t = {tv:.1f}  ⇒  x*(t) = {xs_opt:.4f}  (sai số = 1/t)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.95, 0]))
            return g

        bar_dyn = always_redraw(make_barrier)
        self.add(bar_dyn)
        self.wait(2.0)
        self.play(logt_tr.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(4.0)
        self.play(logt_tr.animate.set_value(2.0), run_time=9.0, rate_func=smooth)
        self.wait(3.0)
        self.play(logt_tr.animate.set_value(3.0), run_time=6.0, rate_func=smooth)
        self.wait(9.6)

        self.remove(bar_dyn)
        self.play(FadeOut(Group(cap3, card3, ax3_x, ax3_y, wall_lbl, orig_line, orig_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Post-1990 Engineering Explosion (MPC, MRI, 5G, ML)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Từ 1990 đến nay · Bùng nổ ứng dụng Kỹ thuật & AI", color=PINK, size=24, y=4.05)
        card4 = badge_box([
            ("Khi lý thuyết + phần cứng + phần mềm (CVX) hội tụ:", GOLD, 22),
            ("• Điều khiển (MPC): tên lửa tự hạ cánh, lái tự động máy bay.", CYAN, 20),
            ("• Tín hiệu & 5G: tái tạo ảnh MRI nén, định dạng chùm ăng-ten.", MINT, 20),
            ("• Thiết kế chip & Học máy: tối ưu công suất CPU, SVM, Lasso, AI!", PINK, 20),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        quads = [
            ([-1.35, 1.55, 0], "Điều khiển MPC", "Quỹ đạo tối ưu", CYAN),
            ([1.35, 1.55, 0], "Xử lý tín hiệu", "Ảnh MRI nén (ℓ₁)", MINT),
            ([-1.35, -0.95, 0], "Truyền thông 5G", "Beamforming", GOLD),
            ([1.35, -0.95, 0], "Học máy & AI", "SGD · Adam · SDP", PINK),
        ]
        q_objs = VGroup()
        for pos, hd, sb, col in quads:
            b = RoundedRectangle(width=2.55, height=2.15, corner_radius=0.20, fill_color="#091d24", fill_opacity=0.9, stroke_color=col, stroke_width=2.4).move_to(pos)
            th = Text(hd, font=SANS, font_size=18, color=col).move_to(np.array(pos) + UP * 0.52)
            ts = Text(sb, font=SANS, font_size=16, color=WHITE).move_to(np.array(pos) + DOWN * 0.45)
            # Small decorative icon line inside
            ico = Circle(radius=0.26, color=col, fill_color=col, fill_opacity=0.22, stroke_width=2.2).move_to(np.array(pos) + UP * 0.02)
            grp = VGroup(b, th, ico, ts)
            q_objs.add(grp)
            self.play(GrowFromCenter(grp), run_time=2.5)
            self.wait(1.3)

        self.wait(16.4)
        self.play(FadeOut(Group(cap4, card4, q_objs)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bài 01-04 Lược sử Tối ưu hóa Lồi", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. 1900–1970: Minkowski, Kantorovich, von Neumann, KKT dựng nền.", CYAN, 21),
            ("2. 1947: Dantzig sáng tạo Simplex — đi dọc các đỉnh đa diện LP.", GOLD, 21),
            ("3. 1979–1994: Ellipsoid & Điểm trong (Karmarkar, Nesterov–Nemirovski).", MINT, 20),
            ("4. Rào chắn logarit φ_t(x) = tx − ln(x) cho sai số chính xác 1/t.", CORAL, 21),
            ("5. Hôm nay: động cơ của MPC, MRI, 5G, chip và học máy quy mô lớn.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.8)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
