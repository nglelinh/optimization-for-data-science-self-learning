"""Manim 3D-neon reel (>= 3 min): Linear Least Squares — Residual Squares, Normal Equations & 3D Orthogonal Projection.
Lesson: 05-02-01 Least Square (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-02-01 ────────────────────────────────
# Data points: (0, 1), (1, 2), (2, 4) -> fit y = beta0 + beta1 * t
# A = [[1, 0], [1, 1], [1, 2]], b = [1, 2, 4]
A_mat = np.array([[1.0, 0.0], [1.0, 1.0], [1.0, 2.0]])
b_vec = np.array([1.0, 2.0, 4.0])
ATA = A_mat.T @ A_mat
ATb = A_mat.T @ b_vec
assert np.allclose(ATA, [[3.0, 3.0], [3.0, 5.0]])
assert np.allclose(ATb, [7.0, 10.0])
x_star = np.linalg.solve(ATA, ATb)
assert np.allclose(x_star, [5.0 / 6.0, 1.5])
b_hat = A_mat @ x_star
r_vec = b_vec - b_hat
assert np.allclose(r_vec, [1.0 / 6.0, -2.0 / 6.0, 1.0 / 6.0])
assert abs(float(A_mat[:, 0] @ r_vec)) < 1e-12
assert abs(float(A_mat[:, 1] @ r_vec)) < 1e-12
assert abs(float(r_vec @ r_vec) - 1.0 / 6.0) < 1e-12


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


class OptLeastSquares(Scene):
    def construct(self):
        stars = make_starfield(90, seed=521)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-02-01", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bình Phương Tối Thiểu", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Phương Trình Chuẩn · Phép Chiếu Trực Giao", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt2(t, y):
            px = -1.65 + t * 1.45
            py = -1.35 + y * 0.80
            return np.array([px, py, 0.0])

        pts_data = [(0.0, 1.0), (1.0, 2.0), (2.0, 4.0)]
        ax_t = Arrow(pt2(-0.35, 0), pt2(2.65, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_y = Arrow(pt2(0, -0.35), pt2(0, 4.75), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lt = Text("t", font=SANS, font_size=19, color=WHITE).next_to(ax_t.get_end(), DOWN, buff=0.06)
        ly = Text("y", font=SANS, font_size=19, color=WHITE).next_to(ax_y.get_end(), RIGHT, buff=0.06)
        dots_d = VGroup(*[Dot(pt2(ti, yi), radius=0.095, color=GOLD) for ti, yi in pts_data])
        lbls_d = VGroup(
            Text("(0,1)", font=SANS, font_size=15, color=GOLD).next_to(pt2(0, 1), LEFT, buff=0.08),
            Text("(1,2)", font=SANS, font_size=15, color=GOLD).next_to(pt2(1, 2), RIGHT, buff=0.08),
            Text("(2,4)", font=SANS, font_size=15, color=GOLD).next_to(pt2(2, 4), UP, buff=0.08),
        )
        base_ls = VGroup(ax_t, ax_y, lt, ly, dots_d, lbls_d)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Sweeping Slope beta1 & Residual Squares Area
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Tối thiểu hóa tổng diện tích các hình vuông sai số", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ bài học · Dữ liệu (0,1), (1,2), (2,4)  (Gauss 1801 · Ceres):", GOLD, 20),
            ("• Khớp y = β₀ + β₁t sao cho S = ∑(yᵢ − β₀ − β₁tᵢ)² nhỏ nhất.", WHITE, 20),
            ("• Quét hệ số góc β₁ (với β₀ = ȳ − β₁t̄): hình vuông sai số co lại!", CYAN, 20),
            ("• Cực tiểu tại β₀* = 5/6 ≈ 0.833,  β₁* = 3/2 = 1.500,  S* = 1/6.", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_ls), FadeIn(card1), run_time=2.2,
        )

        # Keep mean (1, 7/3) fixed as slope b1 sweeps from 0.4 to 2.2 then locks at 1.5
        b1_tr = ValueTracker(0.4)

        def make_ls_squares():
            b1 = b1_tr.get_value()
            b0 = 7.0 / 3.0 - b1 * 1.0
            at_opt = abs(b1 - 1.5) < 0.04
            col = GOLD if at_opt else CYAN
            line = Line(pt2(-0.2, b0 - 0.2 * b1), pt2(2.4, b0 + 2.4 * b1), color=col, stroke_width=3.8)
            g = VGroup(line)
            sse = 0.0
            for ti, yi in pts_data:
                yhat = b0 + b1 * ti
                r = yi - yhat
                sse += r * r
                p_data = pt2(ti, yi)
                p_hat = pt2(ti, yhat)
                g.add(Line(p_data, p_hat, color=CORAL, stroke_width=2.8))
                side_px = max(0.03, abs(p_data[1] - p_hat[1]))
                y_bot = min(p_data[1], p_hat[1])
                sq = Rectangle(
                    width=side_px, height=side_px,
                    fill_color=CORAL, fill_opacity=0.28,
                    stroke_color=CORAL, stroke_width=2.0,
                ).move_to([p_data[0] + side_px / 2.0, y_bot + side_px / 2.0, 0.0])
                g.add(sq)
            read = fit_readout(f"β₀={b0:.2f}, β₁={b1:.2f}  ·  Tổng S = {sse:.3f}  {'✓ MIN (1/6)' if at_opt else ''}", col)
            g.add(read)
            return g

        ls_obj = always_redraw(make_ls_squares)
        self.add(ls_obj)
        self.play(b1_tr.animate.set_value(2.2), run_time=14.0, rate_func=smooth)
        self.play(b1_tr.animate.set_value(1.5), run_time=10.5, rate_func=smooth)
        self.wait(4.5)
        self.play(b1_tr.animate.set_value(0.8), run_time=4.5, rate_func=smooth)
        self.play(b1_tr.animate.set_value(1.5), run_time=5.0, rate_func=smooth)
        self.wait(1.5)
        self.remove(ls_obj)
        self.play(FadeOut(Group(cap1, card1, base_ls)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Normal Equations A^T A x = A^T b in Parameter Space
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Phương trình Chuẩn AᵀAx = Aᵀb trên đồng mức S(β₀, β₁)", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Góc nhìn Giải tích · Cho gradient ∇f(x) = 2Aᵀ(Ax − b) = 0:", GOLD, 20),
            ("• AᵀA = [[3, 3], [3, 5]],   Aᵀb = [7, 10]ᵀ  (hệ 2×2 khả nghịch).", CYAN, 20),
            ("• Nghiệm đóng:  x* = (AᵀA)⁻¹Aᵀb = (5/6, 3/2) ≈ (0.833, 1.500).", MINT, 20),
            ("• Trong thực hành số: dùng QR hoặc SVD để tránh bình phương κ(A)!", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=GOLD)

        def pp(b0, b1):
            return np.array([-1.5 + b0 * 1.4, -1.6 + b1 * 1.4, 0.0])

        pax_x = Arrow(pp(-0.2, 0), pp(2.3, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        pax_y = Arrow(pp(0, -0.2), pp(0, 2.7), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        plx = Text("β₀", font=SANS, font_size=18, color=WHITE).next_to(pax_x.get_end(), DOWN, buff=0.06)
        ply = Text("β₁", font=SANS, font_size=18, color=WHITE).next_to(pax_y.get_end(), RIGHT, buff=0.06)
        # Draw 3 elliptical contours around (5/6, 1.5)
        contours = VGroup()
        for c_lvl, col in zip((0.5, 1.5, 3.0), (MINT, CYAN, LAVENDER)):
            # 3*(db0)^2 + 6*db0*db1 + 5*(db1)^2 = c_lvl -> sample via Cholesky
            L = np.linalg.cholesky(ATA)
            L_inv = np.linalg.inv(L.T)
            th = np.linspace(0, 2 * math.pi, 50)
            pts_c = []
            for a in th:
                u = math.sqrt(c_lvl) * np.array([math.cos(a), math.sin(a)])
                d = L_inv @ u
                pts_c.append(pp(x_star[0] + d[0], x_star[1] + d[1]))
            contours.add(VMobject(color=col, stroke_width=2.5, stroke_opacity=0.65).set_points_smoothly(pts_c))
        p_base = VGroup(pax_x, pax_y, plx, ply, contours)
        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(p_base), run_time=1.6)

        t_gd = ValueTracker(0.0)

        def make_param_path():
            u = t_gd.get_value()
            # Smooth spiral/path from (0.1, 0.3) -> (5/6, 1.5)
            b0 = 0.1 * (1 - u) + x_star[0] * u + 0.35 * math.sin(math.pi * u) * (1 - u)
            b1 = 0.3 * (1 - u) + x_star[1] * u - 0.25 * math.sin(math.pi * u) * (1 - u)
            res = A_mat @ np.array([b0, b1]) - b_vec
            grad = 2.0 * (A_mat.T @ res)
            gnorm = float(np.linalg.norm(grad))
            sse = float(res @ res)
            at_opt = gnorm < 0.15
            col = GOLD if at_opt else CYAN
            p = pp(b0, b1)
            dp = Dot(p, radius=0.11, color=col)
            arr = Arrow(p, p - np.array([grad[0], grad[1], 0.0]) * 0.08, buff=0, color=PINK, stroke_width=3.5)
            read = fit_readout(f"S={sse:.3f}  ·  ‖∇f‖ = {gnorm:.2f}  {'→ 0 ✓' if at_opt else ''}", col)
            return VGroup(arr, dp, read)

        gd_obj = always_redraw(make_param_path)
        self.add(gd_obj)
        self.play(t_gd.animate.set_value(1.0), run_time=15.0, rate_func=smooth)
        self.wait(4.5)
        self.play(t_gd.animate.set_value(0.2), run_time=7.0, rate_func=smooth)
        self.play(t_gd.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(3.0)
        self.remove(gd_obj)
        self.play(FadeOut(Group(cap2, card2, p_base)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): 3D Orthogonal Projection b_hat = A x* & r perp R(A)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Hình học 3D · Phép chiếu trực giao b̂ = Ax* và phần dư r ⊥ ℛ(A)", color=MINT, size=21, y=4.08)
        card3 = badge_box([
            ("Trong không gian mẫu ℝ³:", GOLD, 21),
            ("• Mặt phẳng teal ℛ(A) = span{a₁, a₂} chứa mọi dự đoán Ax.", CYAN, 20),
            ("• b = (1, 2, 4) nằm ngoài ℛ(A); điểm gần nhất là b̂ = (5/6, 14/6, 23/6).", MINT, 19),
            ("• Phần dư r = b − b̂ = (1/6, −2/6, 1/6) VUÔNG GÓC hoàn toàn với ℛ(A)!", GOLD, 19),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        az_tr = ValueTracker(0.4)
        # Center around b_hat for clean 3D visualization
        # Plane R(A) spanned by e1 = (1,1,1)/sqrt(3), e2 = (-1,0,1)/sqrt(2)
        e1 = np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0)
        e2 = np.array([-1.0, 0.0, 1.0]) / math.sqrt(2.0)
        plane_corners = np.array([
            -1.4 * e1 - 1.4 * e2,
            1.4 * e1 - 1.4 * e2,
            1.4 * e1 + 1.4 * e2,
            -1.4 * e1 + 1.4 * e2,
        ])
        # b_hat at origin of local viz, r perpendicular to plane along e1 x e2 = (1, -2, 1)/sqrt(6)
        r_dir = np.array([1.0, -2.0, 1.0]) / math.sqrt(6.0)
        b_tip = 1.45 * r_dir
        src_pt = -1.0 * e1 - 0.6 * e2

        def make_3d_proj():
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            prot = plane_corners @ R.T
            p2 = [np.array([p[0] * 0.95, 0.35 + p[1] * 0.95, 0.0]) for p in prot]
            plane = Polygon(*p2, fill_color=TEAL, fill_opacity=0.22, stroke_color=TEAL, stroke_width=2.8)
            o_rot = np.array([0.0, 0.0, 0.0]) @ R.T
            b_rot = b_tip @ R.T
            s_rot = src_pt @ R.T
            op2 = np.array([o_rot[0] * 0.95, 0.35 + o_rot[1] * 0.95, 0.0])
            bp2 = np.array([b_rot[0] * 0.95, 0.35 + b_rot[1] * 0.95, 0.0])
            sp2 = np.array([s_rot[0] * 0.95, 0.35 + s_rot[1] * 0.95, 0.0])
            v_b = Arrow(sp2, bp2, buff=0, color=CYAN, stroke_width=3.8)
            v_bhat = Arrow(sp2, op2, buff=0, color=MINT, stroke_width=3.8)
            v_r = Arrow(op2, bp2, buff=0, color=GOLD, stroke_width=4.2)
            l_b = Text("b", font=SANS, font_size=18, color=CYAN).next_to(bp2, UP, buff=0.06)
            l_bh = Text("b̂=Ax*", font=SANS, font_size=17, color=MINT).next_to(op2, DOWN, buff=0.06)
            l_r = Text("r⊥ℛ(A)", font=SANS, font_size=16, color=GOLD).next_to(v_r.get_center(), RIGHT, buff=0.08)
            return VGroup(plane, v_b, v_bhat, v_r, l_b, l_bh, l_r)

        proj_3d = always_redraw(make_3d_proj)
        self.add(proj_3d)
        self.play(az_tr.animate.set_value(0.4 + 4.0 * math.pi), run_time=35.0, rate_func=linear)
        self.wait(3.6)
        self.remove(proj_3d)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Paraboloid Surface S(beta0, beta1)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Bề mặt lồi S(β₀, β₁) = ‖Ax − b‖₂²", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Tại sao Gauss chọn Bình phương tối thiểu (1801)?", GOLD, 21),
            ("• Hàm S(x) = ‖Ax − b‖₂² là QP không ràng buộc trơn và lồi.", CYAN, 20),
            ("• Không có cực tiểu địa phương giả — giải 1 lần ra cực tiểu toàn cục.", MINT, 20),
            ("• Độ phức tạp O(p³ + np²); giải ổn định bằng QR / SVD.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr2 = ValueTracker(0.2)
        th_r = np.linspace(0, 2 * math.pi, 44, endpoint=False)
        rings = [
            np.column_stack([
                r * np.cos(th_r),
                r * 0.78 * np.sin(th_r),
                np.full_like(th_r, 0.42 * r * r - 1.1),
            ])
            for r in (0.65, 1.25, 1.85)
        ]

        def make_bowl():
            az = az_tr2.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(rings, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.5, stroke_opacity=0.82).set_points_smoothly(pts2))
            orot = np.array([0.0, 0.0, -1.1]) @ R.T
            op2 = np.array([orot[0] * 0.92, 0.35 + orot[1] * 0.92, 0.0])
            g.add(Dot(op2, radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to(op2))
            return g

        bowl_3d = always_redraw(make_bowl)
        self.add(bowl_3d)
        self.play(az_tr2.animate.set_value(0.2 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(bowl_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bình phương Tối thiểu Tuyến tính", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Bài toán:  min ‖Ax − b‖₂²  (QP không ràng buộc lồi).", GOLD, 20),
            ("• Phương trình chuẩn:  AᵀAx = Aᵀb  ⇒  x* = (AᵀA)⁻¹Aᵀb.", CYAN, 20),
            ("• Hình học:  b̂ = Ax* là phép chiếu trực giao,  r = b − b̂ ⊥ ℛ(A).", MINT, 20),
            ("• Ví dụ 05-02-01:  β₀* = 5/6,  β₁* = 3/2,  ‖r‖₂² = 1/6.", LAVENDER, 20),
            ("• Bài học 05-02-01 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
