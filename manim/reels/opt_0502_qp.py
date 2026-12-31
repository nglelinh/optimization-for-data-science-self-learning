"""Manim 3D-neon reel (>= 3 min): Quadratic Programming (QP) — Markowitz Portfolio & Ellipsoid Geometry.
Lesson: 05-02 Quadratic Programming (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-02 ───────────────────────────────────
# Markowitz 2-asset QP:
# min x1^2 + 2*x2^2 - x1 - 2*x2  s.t.  x1 + x2 = 1,  x1, x2 >= 0
# Substitute x2 = 1 - x1: phi(x1) = 3*x1^2 - 3*x1 -> x1* = 0.5, x2* = 0.5, f* = -0.75
assert 3 * (0.5 ** 2) - 3 * 0.5 == -0.75
assert (0.5 ** 2) + 2 * (0.5 ** 2) - 0.5 - 2 * 0.5 == -0.75
# Compare LP (gamma = 0): min -x1 - 2*x2 -> (0, 1), f_LP = -2
assert -0 - 2 * 1 == -2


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


def fit_readout(txt, color, y=-2.22, max_w=5.25, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptQuadraticProg(Scene):
    def construct(self):
        stars = make_starfield(90, seed=502)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-02", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Bậc Hai (QP)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Danh Mục Markowitz · Ellipsoid Trên Đa Diện", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt2(x1, x2):
            px = -1.75 + x1 * 3.10
            py = -1.35 + x2 * 3.10
            return np.array([px, py, 0.0])

        ax_x = Arrow(pt2(-0.15, 0), pt2(1.28, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.15), pt2(0, 1.28), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lx1 = Text("x₁", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        lx2 = Text("x₂", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)
        seg = Line(pt2(0, 1), pt2(1, 0), color=TEAL, stroke_width=5.0)
        seg_lbl = Text("x₁ + x₂ = 1", font=SANS, font_size=17, color=TEAL).move_to(pt2(0.80, 0.45))
        base_qp = VGroup(ax_x, ax_y, lx1, lx2, seg, seg_lbl)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): LP (gamma=0) vs QP (gamma>0) Diversification
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · LP dồn 100% vốn vào (0,1), QP đa dạng hóa về (0.5,0.5)", color=CYAN, size=21, y=4.08)
        card1 = badge_box([
            ("Danh mục Markowitz · min γ(x₁² + 2x₂²) − (x₁ + 2x₂),  x₁+x₂ = 1:", GOLD, 20),
            ("• Khi γ = 0 (LP): bỏ rủi ro → dồn hết vào tài sản 2 tại đỉnh (0, 1)!", CORAL, 20),
            ("• Tăng hệ số ngại rủi ro γ → 1: đường đồng mức cong thành ellipse.", CYAN, 20),
            ("• Nghiệm QP dịch chuyển từ đỉnh (0, 1) vào giữa đoạn (0.5, 0.5) ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_qp), FadeIn(card1), run_time=2.2,
        )

        gam_tr = ValueTracker(0.05)

        def make_gamma_sweep():
            g = gam_tr.get_value()
            # min g*(x1^2 + 2*(1-x1)^2) - x1 - 2*(1-x1) = 3g*x1^2 + (1 - 4g)*x1 + 2g - 2
            # x1* = clamp((4g - 1) / (6g), 0, 1)
            x1_opt = max(0.0, min(1.0, (4.0 * g - 1.0) / (6.0 * g)))
            x2_opt = 1.0 - x1_opt
            col = GOLD if abs(g - 1.0) < 0.08 else CYAN
            # Draw 2 concentric ellipses centered at unconstrained min (1/(2g), 1/(2g))
            cx = min(1.15, 1.0 / (2.0 * g))
            cy = min(1.15, 1.0 / (2.0 * g))
            th = np.linspace(0, 2 * math.pi, 64)
            rx1 = 0.28
            ry1 = 0.28 / math.sqrt(2.0)
            pts_e1 = [pt2(cx + rx1 * math.cos(a), cy + ry1 * math.sin(a)) for a in th]
            pts_e2 = [pt2(cx + 1.8 * rx1 * math.cos(a), cy + 1.8 * ry1 * math.sin(a)) for a in th]
            e1 = VMobject(color=col, stroke_width=2.8, stroke_opacity=0.80).set_points_smoothly(pts_e1)
            e2 = VMobject(color=LAVENDER, stroke_width=2.2, stroke_opacity=0.55).set_points_smoothly(pts_e2)
            dp = Dot(pt2(x1_opt, x2_opt), radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(pt2(x1_opt, x2_opt))
            read = fit_readout(f"γ = {g:.2f}  ·  x* = ({x1_opt:.2f}, {x2_opt:.2f})", col)
            return VGroup(e2, e1, dp, ring, read)

        gam_obj = always_redraw(make_gamma_sweep)
        self.add(gam_obj)
        self.play(gam_tr.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.wait(4.5)
        self.play(gam_tr.animate.set_value(0.25), run_time=7.0, rate_func=smooth)
        self.play(gam_tr.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.wait(2.5)
        self.remove(gam_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Sliding Along Budget Segment x1 in [0, 1] -> phi(x1)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Trượt trên đoạn x₁ + x₂ = 1  ⇒  φ(x₁) = 3x₁² − 3x₁", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Khử ràng buộc x₂ = 1 − x₁ vào hàm mục tiêu bậc hai:", GOLD, 21),
            ("• φ(x₁) = x₁² + 2(1 − x₁)² − x₁ − 2(1 − x₁) = 3x₁² − 3x₁.", CYAN, 20),
            ("• Đạo hàm φ'(x₁) = 6x₁ − 3 = 0  ⇒  x₁* = 0.5,  x₂* = 0.5.", MINT, 20),
            ("• Giá trị tối ưu:  f* = 3(0.25) − 3(0.5) = −0.75 (nằm giữa đoạn!).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        x1_tr = ValueTracker(0.05)

        def make_phi_probe():
            x1 = x1_tr.get_value()
            x2 = 1.0 - x1
            phi = 3.0 * x1 * x1 - 3.0 * x1
            at_opt = abs(x1 - 0.5) < 0.04
            col = GOLD if at_opt else MINT
            p = pt2(x1, x2)
            dp = Dot(p, radius=0.115, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p)
            # Mini parabola inset in upper right of stage
            par_pts = [pt2(0.45 + u * 0.65, 0.85 + (3 * u * u - 3 * u + 0.75) * 0.42) for u in np.linspace(0, 1, 25)]
            par = VMobject(color=LAVENDER, stroke_width=2.8).set_points_smoothly(par_pts)
            p_dot = Dot(pt2(0.45 + x1 * 0.65, 0.85 + (phi + 0.75) * 0.42), radius=0.075, color=col)
            read = fit_readout(f"x=({x1:.2f},{x2:.2f})  ·  φ(x₁) = {phi:+.3f}  {'✓ MIN' if at_opt else ''}", col)
            return VGroup(par, p_dot, dp, ring, read)

        phi_obj = always_redraw(make_phi_probe)
        self.add(phi_obj)
        self.play(x1_tr.animate.set_value(0.95), run_time=13.0, rate_func=smooth)
        self.play(x1_tr.animate.set_value(0.50), run_time=10.5, rate_func=smooth)
        self.wait(4.5)
        self.play(x1_tr.animate.set_value(0.15), run_time=5.0, rate_func=smooth)
        self.play(x1_tr.animate.set_value(0.50), run_time=5.5, rate_func=smooth)
        self.wait(2.0)
        self.remove(phi_obj)
        self.play(FadeOut(Group(cap2, card2, base_qp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): PSD Condition P >= 0 vs Non-Convex (Eigenvalue Sweep)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Điều kiện lồi P ∈ 𝕊₊ⁿ: Trị riêng λ₂ quyết định độ cong", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Hàm f(x) = ½ xᵀPx + qᵀx chỉ LỒI khi mọi trị riêng λᵢ(P) ≥ 0:", GOLD, 20),
            ("• λ₂ > 0: các đường đồng mức là ELLIPSOID khép kín → cực tiểu duy nhất.", MINT, 19),
            ("• λ₂ = 0: parabol trụ suy biến (hoặc P = 0 chính là LP!).", CYAN, 20),
            ("• λ₂ < 0: đường hyperbol yên ngựa → PHI LỒI, nhiều cực tiểu địa phương!", CORAL, 19),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        lam_tr = ValueTracker(2.0)

        def make_eig_contours():
            lam2 = lam_tr.get_value()
            # Plot contours of x1^2 + lam2 * x2^2 = c in [-1.8, 1.8]^2
            g = VGroup()
            if lam2 > 0.15:
                col = MINT
                status = f"λ₂ = {lam2:+.2f} > 0  [LỒI CHẶT · ELLIPSE]"
                for r in (0.65, 1.15, 1.65):
                    th = np.linspace(0, 2 * math.pi, 48)
                    rx = r
                    ry = min(2.2, r / math.sqrt(lam2))
                    pts = [np.array([rx * math.cos(a), 0.35 + ry * math.sin(a), 0.0]) for a in th]
                    g.add(VMobject(color=col, stroke_width=3.0).set_points_smoothly(pts))
            elif lam2 >= -0.15:
                col = CYAN
                status = f"λ₂ = {lam2:+.2f} ≈ 0  [SUY BIẾN · PARABOL TRỤ]"
                for x0 in (-1.4, -0.8, 0.8, 1.4):
                    g.add(Line([x0, -1.6, 0], [x0, 2.3, 0], color=col, stroke_width=3.0))
            else:
                col = CORAL
                status = f"λ₂ = {lam2:+.2f} < 0  [PHI LỒI · YÊN NGỰA]"
                k = abs(lam2)
                for c_val in (0.4, 1.0):
                    ts = np.linspace(-1.4, 1.4, 32)
                    pts1 = [np.array([math.sqrt(c_val + k * u * u), 0.35 + u, 0.0]) for u in ts]
                    pts2 = [np.array([-math.sqrt(c_val + k * u * u), 0.35 + u, 0.0]) for u in ts]
                    g.add(VMobject(color=col, stroke_width=3.0).set_points_smoothly(pts1))
                    g.add(VMobject(color=col, stroke_width=3.0).set_points_smoothly(pts2))
            g.add(Dot([0, 0.35, 0], radius=0.095, color=GOLD))
            g.add(fit_readout(status, col))
            return g

        eig_obj = always_redraw(make_eig_contours)
        self.add(eig_obj)
        self.play(lam_tr.animate.set_value(-1.5), run_time=18.0, rate_func=smooth)
        self.wait(3.5)
        self.play(lam_tr.animate.set_value(2.0), run_time=14.0, rate_func=smooth)
        self.wait(3.5)
        self.remove(eig_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Quadratic Bowl Sliced by x1 + x2 = 1
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Mặt paraboloid lồi cắt trên đoạn x₁ + x₂ = 1", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Ứng dụng thực tiễn của Quy hoạch Bậc hai (QP):", GOLD, 21),
            ("• Danh mục Markowitz: cân bằng lợi suất μᵀx và rủi ro xᵀPx.", CYAN, 20),
            ("• Máy vector hỗ trợ (SVM): cực tiểu hóa ½‖β‖₂² + C∑ξᵢ.", MINT, 20),
            ("• Điều khiển dự báo (MPC) & Hồi quy Bình phương tối thiểu.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr = ValueTracker(0.3)
        th_r = np.linspace(0, 2 * math.pi, 44, endpoint=False)
        bowl_rings = [
            np.column_stack([
                r * np.cos(th_r),
                r * 0.72 * np.sin(th_r),
                np.full_like(th_r, 0.45 * r * r - 1.15),
            ])
            for r in (0.6, 1.2, 1.8)
        ]
        u_s = np.linspace(-1.2, 1.2, 30)
        slice_3d = np.column_stack([u_s, -u_s, 0.45 * (u_s**2 + (u_s / 0.72)**2) - 1.15])

        def make_3d_qp():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(bowl_rings, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.5, stroke_opacity=0.82).set_points_smoothly(pts2))
            srot = slice_3d @ R.T
            spts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in srot]
            g.add(VMobject(color=GOLD, stroke_width=4.6).set_points_smoothly(spts2))
            orot = np.array([0.0, 0.0, -1.15]) @ R.T
            op2 = np.array([orot[0] * 0.92, 0.35 + orot[1] * 0.92, 0.0])
            g.add(Dot(op2, radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to(op2))
            return g

        qp_3d = always_redraw(make_3d_qp)
        self.add(qp_3d)
        self.play(az_tr.animate.set_value(0.3 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(qp_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Quy hoạch Bậc hai (QP)", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Dạng chuẩn:  min ½ xᵀPx + qᵀx + r   s.t.   Gx ≤ h,  Ax = b.", GOLD, 20),
            ("• Điều kiện lồi:  P ∈ 𝕊₊ⁿ (nửa xác định dương);  P = 0 → LP.", CYAN, 20),
            ("• Ví dụ Markowitz:  x* = (0.5, 0.5),  f* = −0.75 (đa dạng hóa).", MINT, 20),
            ("• Ứng dụng: Tài chính, C-SVM, MPC, Bình phương tối thiểu.", LAVENDER, 20),
            ("• Bài học 05-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
