"""Manim 3D-neon reel (>= 3 min): Slack Variables — Woodworking LP, Active Constraints & Nonlinear Trap.
Lesson: 04-07 Slack variables (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-07 ───────────────────────────────────
# Woodworking LP: max 3x1 + 5x2 s.t. x1 <= 4, 2x2 <= 12, 3x1 + 2x2 <= 18, x >= 0
x_star = (2.0, 6.0)
profit_star = 3 * x_star[0] + 5 * x_star[1]
s1_star = 4.0 - x_star[0]
s2_star = 12.0 - 2.0 * x_star[1]
s3_star = 18.0 - 3.0 * x_star[0] - 2.0 * x_star[1]
assert profit_star == 36.0
assert s1_star == 2.0 and s2_star == 0.0 and s3_star == 0.0
# Nonlinear trap: x^2 + s = 4, s >= 0. P1=(2,0), P2=(-2,0) -> M=(0,0): 0^2 + 0 = 0 != 4
assert 2.0**2 + 0.0 == 4.0 and (-2.0)**2 + 0.0 == 4.0 and (0.0**2 + 0.0) != 4.0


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


class OptSlackVars(Scene):
    def construct(self):
        stars = make_starfield(90, seed=407)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-07 · BIẾN PHỤ", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Biến Phụ (Slack Variables)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Khoảng Dư Tài Nguyên & Bẫy Phi Tuyến", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Stage coords for woodworking LP: x1 in [-0.4, 5.6], x2 in [-0.5, 8.2]
        def pt_lp(x1, x2):
            px = -2.35 + x1 * 0.82
            py = -1.70 + x2 * 0.52
            return np.array([px, py, 0.0])

        ax1 = Arrow(pt_lp(-0.3, 0), pt_lp(5.5, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax2 = Arrow(pt_lp(0, -0.3), pt_lp(0, 8.0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁ (SP 1)", font=SANS, font_size=17, color=WHITE).next_to(ax1.get_end(), DOWN, buff=0.08)
        lx2 = Text("x₂ (SP 2)", font=SANS, font_size=17, color=WHITE).next_to(ax2.get_end(), RIGHT, buff=0.08)

        # Feasible polygon vertices: (0,0), (4,0), (4,3), (2,6), (0,6)
        poly_pts = [pt_lp(0, 0), pt_lp(4, 0), pt_lp(4, 3), pt_lp(2, 6), pt_lp(0, 6)]
        poly = Polygon(*poly_pts, fill_color=TEAL, fill_opacity=0.20, stroke_color=CYAN, stroke_width=3.2)

        # Constraint lines
        l_c1 = Line(pt_lp(4, -0.2), pt_lp(4, 7.2), color=GOLD, stroke_width=2.6, stroke_opacity=0.85)
        l_c2 = Line(pt_lp(-0.2, 6), pt_lp(5.2, 6), color=LAVENDER, stroke_width=2.6, stroke_opacity=0.85)
        l_c3 = Line(pt_lp(0.5, 8.25), pt_lp(5.5, 0.75), color=CORAL, stroke_width=2.6, stroke_opacity=0.85)
        t_c1 = Text("x₁=4", font=SANS, font_size=16, color=GOLD).move_to(pt_lp(4.55, 4.6))
        t_c2 = Text("2x₂=12", font=SANS, font_size=16, color=LAVENDER).move_to(pt_lp(4.45, 6.45))
        t_c3 = Text("3x₁+2x₂=18", font=SANS, font_size=16, color=CORAL).move_to(pt_lp(3.65, 7.25))

        lp_base = VGroup(ax1, ax2, lx1, lx2, poly, l_c1, l_c2, l_c3, t_c1, t_c2, t_c3)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Moving Point Inside Polytope — Live Slack Readout
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Đo khoảng dư s₁, s₂, s₃ theo thời gian thực", color=MINT, size=24, y=4.08)
        card1 = badge_box([
            ("Xưởng mộc · Đưa 3 biến phụ không âm s₁, s₂, s₃ ≥ 0:", GOLD, 21),
            ("• Gỗ: x₁ + s₁ = 4   ·   Nhân công: 2x₂ + s₂ = 12", WHITE, 20),
            ("• Thời gian máy: 3x₁ + 2x₂ + s₃ = 18   (x₁, x₂ ≥ 0)", CYAN, 20),
            ("• sᵢ > 0: còn dư (không tích cực)  |  sᵢ = 0: cạn kiệt (tích cực)!", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(lp_base), FadeIn(card1), run_time=2.2,
        )

        x1_tr = ValueTracker(0.8)
        x2_tr = ValueTracker(1.2)

        def make_slack_probe():
            x1 = x1_tr.get_value()
            x2 = x2_tr.get_value()
            s1 = max(0.0, 4.0 - x1)
            s2 = max(0.0, 12.0 - 2.0 * x2)
            s3 = max(0.0, 18.0 - 3.0 * x1 - 2.0 * x2)
            p = pt_lp(x1, x2)

            # Visual slack segments to each boundary
            seg1 = Line(p, pt_lp(4.0, x2), color=GOLD, stroke_width=3.2)
            seg2 = Line(p, pt_lp(x1, 6.0), color=LAVENDER, stroke_width=3.2)
            # Perpendicular projection onto 3x1 + 2x2 = 18
            t_proj = (18.0 - 3.0 * x1 - 2.0 * x2) / 13.0
            p_proj = pt_lp(x1 + 3.0 * t_proj, x2 + 2.0 * t_proj)
            seg3 = Line(p, p_proj, color=CORAL, stroke_width=3.2)

            dot = Dot(p, radius=0.11, color=MINT)
            ring = Circle(radius=0.20, color=MINT, stroke_width=2.2).move_to(p)

            c1 = GOLD if s1 > 0.08 else CORAL
            c2 = LAVENDER if s2 > 0.08 else CORAL
            c3 = MINT if s3 > 0.08 else CORAL
            read = Text(
                f"x=({x1:.1f},{x2:.1f}) · s₁={s1:.1f}  s₂={s2:.1f}  s₃={s3:.1f}",
                font=SANS, font_size=19, color=MINT if (s2 > 0.08 or s3 > 0.08) else GOLD,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            # Indicator dots on readout
            d_s1 = Dot([-2.4, -2.22, 0], radius=0.001, color=c1).set_opacity(0)
            d_s2 = Dot([-2.3, -2.22, 0], radius=0.001, color=c2).set_opacity(0)
            d_s3 = Dot([-2.2, -2.22, 0], radius=0.001, color=c3).set_opacity(0)
            return VGroup(seg1, seg2, seg3, dot, ring, read, d_s1, d_s2, d_s3)

        probe1 = always_redraw(make_slack_probe)
        self.add(probe1)
        # Sweep interior -> right boundary -> corner (4,3) -> edge -> optimal (2,6)
        self.play(x1_tr.animate.set_value(2.5), x2_tr.animate.set_value(2.0), run_time=8.5, rate_func=smooth)
        self.play(x1_tr.animate.set_value(4.0), x2_tr.animate.set_value(3.0), run_time=9.0, rate_func=smooth)
        self.play(x1_tr.animate.set_value(2.0), x2_tr.animate.set_value(6.0), run_time=10.5, rate_func=smooth)
        self.play(x1_tr.animate.set_value(0.5), x2_tr.animate.set_value(5.0), run_time=5.5, rate_func=smooth)
        self.play(x1_tr.animate.set_value(2.0), x2_tr.animate.set_value(6.0), run_time=5.0, rate_func=smooth)
        self.wait(1.3)

        self.remove(probe1)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~40s): Profit Iso-Line Sweep to Optimal Vertex x* = (2, 6)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Đường đồng mức lợi nhuận 3x₁ + 5x₂ chạm đỉnh tối ưu", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Nghiệm tối ưu x* = (2, 6) · Lợi nhuận f* = 3(2) + 5(6) = 36:", GOLD, 21),
            ("• s₁* = 4 − 2 = 2 > 0   → Gỗ còn dư (ràng buộc KHÔNG tích cực).", MINT, 20),
            ("• s₂* = 12 − 2(6) = 0   → Hết nhân công (ràng buộc TÍCH CỰC).", CORAL, 20),
            ("• s₃* = 18 − 6 − 12 = 0 → Hết giờ máy (nút thắt cổ chai!).", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        c_tr = ValueTracker(8.0)

        def make_iso_sweep():
            c = c_tr.get_value()
            # Line 3x1 + 5x2 = c -> x2 = (c - 3x1)/5
            xa = max(-0.2, (c - 5.0 * 7.8) / 3.0)
            xb = min(5.3, (c + 5.0 * 0.2) / 3.0)
            ya = (c - 3.0 * xa) / 5.0
            yb = (c - 3.0 * xb) / 5.0
            iso = Line(pt_lp(xa, ya), pt_lp(xb, yb), color=GOLD, stroke_width=4.2)
            glow_iso = Line(pt_lp(xa, ya), pt_lp(xb, yb), color=GOLD, stroke_width=10.0, stroke_opacity=0.18)
            hit = abs(c - 36.0) < 0.4
            col = GOLD if hit else CYAN
            # Track optimal point along feasible region for current c (clamped to star)
            u = np.clip((c - 8.0) / (36.0 - 8.0), 0.0, 1.0)
            cx1 = 2.0 * u
            cx2 = 1.6 + (6.0 - 1.6) * u
            d_opt = Dot(pt_lp(cx1, cx2), radius=0.12 if hit else 0.09, color=col)
            ring = Circle(radius=0.26 if hit else 0.16, color=col, stroke_width=2.6).move_to(pt_lp(cx1, cx2))
            tag_txt = "ĐỈNH TỐI ƯU x*=(2,6) ✓" if hit else "Đang đẩy lợi nhuận lên..."
            read = Text(
                f"3x₁ + 5x₂ = {c:.1f}   ·   {tag_txt}",
                font=SANS, font_size=19, color=col,
            ).scale_to_fit_width(5.2).move_to([0, -2.22, 0])
            return VGroup(glow_iso, iso, d_opt, ring, read)

        iso_obj = always_redraw(make_iso_sweep)
        self.add(iso_obj)
        self.play(c_tr.animate.set_value(36.0), run_time=14.0, rate_func=smooth)
        star_lbl = Text("x*=(2,6), f*=36\ns₁*=2, s₂*=s₃*=0", font=SANS, font_size=16, color=GOLD).move_to(
            pt_lp(1.22, 4.15)
        )
        self.play(FadeIn(star_lbl), run_time=0.9)
        self.wait(4.5)
        self.play(c_tr.animate.set_value(18.0), run_time=7.5, rate_func=smooth)
        self.play(c_tr.animate.set_value(36.0), run_time=8.5, rate_func=smooth)
        self.wait(2.2)

        self.remove(iso_obj)
        self.play(FadeOut(Group(cap2, card2, star_lbl, lp_base)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): The Nonlinear Convexity Trap (x^2 + s = 4, s >= 0)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Cạm bẫy kinh điển: Biến phụ với g(x) phi tuyến!", color=CORAL, size=23, y=4.08)
        card3 = badge_box([
            ("Phản ví dụ bài học · Ràng buộc lồi x² ≤ 4 → x² + s = 4, s ≥ 0:", GOLD, 21),
            ("• Hai điểm thỏa mãn:  P₁ = (2, 0)  và  P₂ = (−2, 0).", WHITE, 20),
            ("• Trung điểm M = (0, 0) cho:  0² + 0 = 0 ≠ 4  (nằm NGOÀI parabol!).", CORAL, 20),
            ("• Kết luận: Chỉ dùng biến phụ thành đẳng thức khi gᵢ(x) AFFINE!", PINK, 20),
        ], y=-4.85, h=2.65, accent=CORAL)

        # Stage coords for (x, s): x in [-2.6, 2.6], s in [-0.6, 4.8]
        def pt_nl(x, s):
            px = x * 0.98
            py = -1.45 + s * 0.85
            return np.array([px, py, 0.0])

        ax_nx = Arrow(pt_nl(-2.6, 0), pt_nl(2.6, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_ns = Arrow(pt_nl(0, -0.15), pt_nl(0, 4.65), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lnx = Text("x", font=SANS, font_size=18, color=WHITE).next_to(ax_nx.get_end(), DOWN, buff=0.08)
        lns = Text("s ≥ 0", font=SANS, font_size=18, color=WHITE).next_to(ax_ns.get_end(), RIGHT, buff=0.08)

        xs_p = np.linspace(-2.0, 2.0, 120)
        pts_p = [pt_nl(x, 4.0 - x * x) for x in xs_p]
        parab = VMobject(color=CORAL, stroke_width=4.6).set_points_smoothly(pts_p)
        glow_p = VMobject(color=CORAL, stroke_width=11.0, stroke_opacity=0.18).set_points_smoothly(pts_p)
        lbl_p = Text("s = 4 − x²  (phi affine!)", font=SANS, font_size=19, color=CORAL).move_to(pt_nl(0.0, 5.10))

        d_p1 = Dot(pt_nl(2.0, 0.0), radius=0.10, color=GOLD)
        d_p2 = Dot(pt_nl(-2.0, 0.0), radius=0.10, color=GOLD)
        t_p1 = Text("P₁(2,0)", font=SANS, font_size=17, color=GOLD).next_to(d_p1, DOWN, buff=0.10)
        t_p2 = Text("P₂(−2,0)", font=SANS, font_size=17, color=GOLD).next_to(d_p2, DOWN, buff=0.10)
        nl_base = VGroup(ax_nx, ax_ns, lnx, lns, glow_p, parab, lbl_p, d_p1, d_p2, t_p1, t_p2)

        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(nl_base), run_time=1.6)

        th_tr = ValueTracker(0.05)

        def make_nl_chord():
            th = th_tr.get_value()
            xm = (1.0 - th) * (-2.0) + th * 2.0
            sm = 0.0
            s_curve = 4.0 - xm * xm
            pm = pt_nl(xm, sm)
            pc = pt_nl(xm, s_curve)
            chord = Line(pt_nl(-2.0, 0.0), pt_nl(2.0, 0.0), color=GOLD, stroke_width=3.6)
            gap = Line(pm, pc, color=PINK, stroke_width=4.0)
            dm = Dot(pm, radius=0.11, color=PINK)
            dc = Dot(pc, radius=0.095, color=CORAL)
            val = xm * xm + sm
            ok = abs(val - 4.0) < 0.08
            status = "THUỘC TẬP ✓" if ok else "KHÔNG LỒI ✗"
            read = Text(
                f"M=({xm:+.2f}, 0)  ·  x²+s = {val:.2f} ≠ 4   [{status}]",
                font=SANS, font_size=19, color=MINT if ok else CORAL,
            ).scale_to_fit_width(5.25).move_to([0, -2.22, 0])
            return VGroup(chord, gap, dm, dc, read)

        nl_probe = always_redraw(make_nl_chord)
        self.add(nl_probe)
        self.play(th_tr.animate.set_value(0.50), run_time=11.0, rate_func=smooth)
        m_lbl = Text("M=(0,0): 0²+0=0 ≠ 4 ✗", font=SANS, font_size=17, color=PINK).move_to(
            pt_nl(0.0, -0.45)
        )
        self.play(FadeIn(m_lbl), run_time=0.8)
        self.wait(4.5)
        self.play(th_tr.animate.set_value(0.95), run_time=9.0, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.50), run_time=9.5, rate_func=smooth)
        self.wait(3.4)

        self.remove(nl_probe)
        self.play(FadeOut(Group(cap3, card3, nl_base, m_lbl)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~37s): 3D Neon Affine Plane (3x1 + 2x2 + s3 = 18, s3 >= 0)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Hình học 3D: Mặt phẳng affine 3x₁ + 2x₂ + s₃ = 18", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Không gian mở rộng (x₁, x₂, s₃) cho ràng buộc affine:", GOLD, 21),
            ("• 3x₁ + 2x₂ + s₃ = 18 tạo thành MẶT PHẲNG PHẲNG trong ℝ³.", CYAN, 20),
            ("• Giao với nón không âm (x₁, x₂, s₃ ≥ 0) là đa diện LỒI chuẩn!", MINT, 20),
            ("• Tại x* = (2, 6): chiều cao s₃* = 0 (nằm sát sàn s₃ = 0).", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        # Normalized 3D vertices of the woodworking feasible polygon lifted to s3 = 18 - 3x1 - 2x2
        # Scale x1 in [0,4] -> [-1.4, 1.4], x2 in [0,6] -> [-1.4, 1.4], s3 in [0,18] -> [-1.2, 1.5]
        def lift3d(x1, x2):
            s3 = 18.0 - 3.0 * x1 - 2.0 * x2
            return np.array([(x1 - 2.0) * 0.65, (x2 - 3.0) * 0.45, (s3 / 18.0) * 2.4 - 1.1])

        verts_raw = [(0, 0), (4, 0), (4, 3), (2, 6), (0, 6)]
        top_3d = np.array([lift3d(a, b) for a, b in verts_raw])
        bot_3d = np.array([[p[0], p[1], -1.1] for p in top_3d])
        opt_3d = lift3d(2.0, 6.0)

        az_tr = ValueTracker(0.3)

        def make_3d_slack():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()

            def proj(pt3):
                r = pt3 @ R.T
                return np.array([r[0] * 1.12, 0.35 + r[1] * 1.12, 0.0])

            b2 = [proj(p) for p in bot_3d]
            t2 = [proj(p) for p in top_3d]
            g.add(Polygon(*b2, fill_color=TEAL, fill_opacity=0.14, stroke_color=TEAL, stroke_width=2.5))
            g.add(Polygon(*t2, fill_color=LAVENDER, fill_opacity=0.22, stroke_color=CYAN, stroke_width=3.8))
            for i in range(5):
                col = GOLD if i in (2, 3) else MINT
                g.add(Line(b2[i], t2[i], color=col, stroke_width=2.6, stroke_opacity=0.80))
            op = proj(opt_3d)
            g.add(Dot(op, radius=0.13, color=GOLD))
            g.add(Circle(radius=0.25, color=GOLD, stroke_width=2.6).move_to(op))
            lbl = Text("x*=(2,6, s₃=0)", font=SANS, font_size=17, color=GOLD).next_to(op, UP + RIGHT, buff=0.10)
            g.add(lbl)
            return g

        s3d_obj = always_redraw(make_3d_slack)
        self.add(s3d_obj)
        self.play(az_tr.animate.set_value(0.3 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.2)
        self.remove(s3d_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ba nguyên tắc vàng của Biến phụ", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Phép đổi chuẩn:  gᵢ(x) ≤ 0  ⇔  gᵢ(x) + sᵢ = 0,   sᵢ ≥ 0", CYAN, 21),
            ("• Đọc trạng thái:  sᵢ* = 0 (tích cực)  |  sᵢ* > 0 (dư thừa, λᵢ* = 0)", GOLD, 20),
            ("• Bảo toàn lồi:    CHỈ giữ tính lồi khi gᵢ(x) là hàm AFFINE (LP)!", CORAL, 20),
            ("• Xương sống của thuật toán Simplex & phương pháp điểm trong.", MINT, 20),
            ("• Bài học 04-07 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 19),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
