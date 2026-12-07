"""Manim 3D-neon reel (>= 3 min): Semidefinite Programming (SDP).
Lesson: 05-05 Quy Hoach Ban Xac Dinh (SDP) (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-05 ───────────────────────────────────
# Example 1: A(x) = [[1 + x, 2], [2, 3 - x]]
# Eigenvalues: 2 +/- sqrt(4 + (x - 1)^2)
# Minimum lambda_max(A(x)) occurs at x* = 1: A(1) = [[2, 2], [2, 2]], eigenvalues = {4, 0}, t* = 4
def lam_max(x):
    return 2.0 + math.sqrt(4.0 + (x - 1.0) ** 2)

def lam_min(x):
    return 2.0 - math.sqrt(4.0 + (x - 1.0) ** 2)

assert abs(lam_max(1.0) - 4.0) < 1e-12
assert abs(lam_min(1.0) - 0.0) < 1e-12

# Schur Complement: ||u||_2 <= t  <=>  [[t*I, u], [u^T, t]] >= 0
# Eigenvalues of [[t, 0, u1], [0, t, u2], [u1, u2, t]] are {t, t + ||u||_2, t - ||u||_2}
assert 1.5 - math.hypot(0.9, 0.8) > 0  # PSD
assert 1.5 - math.hypot(1.4, 1.0) < 0  # Indefinite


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


def fit_readout(txt, color, y=-2.22, max_w=5.35, sz=19):
    t = Text(txt, font=SANS, font_size=sz, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


class OptSDP(Scene):
    def construct(self):
        stars = make_starfield(90, seed=505)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · QUY HOẠCH BÁN XÁC ĐỊNH (SDP)", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Bán Xác Định", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nón Ma Trận S₊ⁿ · Trị Riêng · Bù Schur", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): 3D PSD Cone S_+^2 = {[[a, b], [b, c]] : a>=0, c>=0, ac>=b^2}
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Hình học Nón ma trận S₊²:  ac ≥ b², a ≥ 0, c ≥ 0", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Không gian ma trận đối xứng 2×2:  X = [[a, b], [b, c]] ≽ 0", GOLD, 20),
            ("• Khác góc phần tư LP (mặt phẳng), biên S₊² vừa cong trơn vừa có gờ!", WHITE, 20),
            ("• Với vết a + c = 2s, thiết diện là đĩa tròn (a−s)² + b² ≤ s².", MINT, 20),
            ("• Trên mặt biên (det = 0): ma trận suy biến hạng 1 (v·vᵀ).", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        az_tr = ValueTracker(0.4)
        u_tr = ValueTracker(0.0)
        th_vals = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        s_levels = [0.55, 1.10, 1.65, 2.20]
        ring_cols = (TEAL, CYAN, LAVENDER, PINK)

        def make_psd_cone():
            az = az_tr.get_value()
            r_val = u_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            apex3 = np.array([0.0, 0.0, -1.25])
            ap = apex3 @ R.T
            ap2 = np.array([ap[0] * 0.92, 0.35 + ap[1] * 0.92, 0.0])

            for s_v, col in zip(s_levels, ring_cols):
                # In coordinates (u = (a-c)/2, b, s = (a+c)/2): u^2 + b^2 <= s^2
                pts3 = np.column_stack([
                    s_v * 0.85 * np.cos(th_vals),
                    s_v * 0.85 * np.sin(th_vals),
                    np.full_like(th_vals, -1.25 + s_v * 1.15),
                ])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.2, stroke_opacity=0.85).set_points_smoothly(pts2))

            # Rank-1 ridges (b = 0, u = +/- s)
            top_s = s_levels[-1]
            for ang in (0.0, math.pi, math.pi / 2, 3 * math.pi / 2):
                tip3 = np.array([top_s * 0.85 * math.cos(ang), top_s * 0.85 * math.sin(ang), -1.25 + top_s * 1.15])
                tp = tip3 @ R.T
                tp2 = np.array([tp[0] * 0.92, 0.35 + tp[1] * 0.92, 0.0])
                g.add(Line(ap2, tp2, color=GOLD if ang in (0.0, math.pi) else TEAL, stroke_width=2.2, stroke_opacity=0.6))

            # Matrix probe at trace/2 = 1.65: a = 1.65 + r*cos(0.6), c = 1.65 - r*cos(0.6), b = r*sin(0.6)
            s_p = 1.65
            ang_p = 0.65
            u_v = r_val * math.cos(ang_p)
            b_v = r_val * math.sin(ang_p)
            a_v, c_v = s_p + u_v, s_p - u_v
            det_v = a_v * c_v - b_v * b_v

            p3 = np.array([u_v * 0.85, b_v * 0.85, -1.25 + s_p * 1.15])
            c3 = np.array([0.0, 0.0, -1.25 + s_p * 1.15])
            pr = p3 @ R.T
            cr = c3 @ R.T
            p2 = np.array([pr[0] * 0.92, 0.35 + pr[1] * 0.92, 0.0])
            c2 = np.array([cr[0] * 0.92, 0.35 + cr[1] * 0.92, 0.0])

            col = GOLD if abs(det_v) < 0.15 else (MINT if det_v > 0 else CORAL)
            g.add(Line(c2, p2, color=col, stroke_width=3.2))
            g.add(Dot(p2, radius=0.11, color=col))
            g.add(Circle(radius=0.22, color=col, stroke_width=2.4).move_to(p2))
            tag_s = "HẠNG 1 (Biên S₊²)" if abs(det_v) < 0.15 else ("X ≻ 0 ✓" if det_v > 0 else "BẤT ĐỊNH ✗")
            g.add(fit_readout(f"det(X) = ac − b² = {det_v:+.2f}   [{tag_s}]", col))
            return g

        cone_obj = always_redraw(make_psd_cone)
        self.add(cone_obj)
        self.play(
            az_tr.animate.set_value(0.4 + 2.5 * math.pi),
            u_tr.animate.set_value(1.65),
            run_time=15.0, rate_func=linear,
        )
        self.play(
            az_tr.animate.set_value(0.4 + 4.0 * math.pi),
            u_tr.animate.set_value(2.15),
            run_time=10.5, rate_func=smooth,
        )
        self.play(
            az_tr.animate.set_value(0.4 + 5.5 * math.pi),
            u_tr.animate.set_value(0.95),
            run_time=9.5, rate_func=smooth,
        )
        self.wait(1.8)
        self.remove(cone_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Worked Example 1: min lambda_max(A(x)) -> t* = 4 at x* = 1
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Ví dụ:  min λ_max(A(x))  với A(x) = [[1+x, 2], [2, 3−x]]", color=GOLD, size=21, y=4.08)
        card2 = badge_box([
            ("Chuyển về LMI:  tI − A(x) = [[t−1−x, −2], [−2, t−3+x]] ≽ 0:", GOLD, 20),
            ("• Tiêu chuẩn Sylvester:  (t − 2)² − (x − 1)² ≥ 4.", CYAN, 20),
            ("• Cực tiểu hóa t tại x* = 1  ⇒  A(1) = [[2, 2], [2, 2]],  λ = {4, 0}.", MINT, 20),
            ("• Giá trị tối ưu chính xác:  λ_max* = t* = 4.00 ✓", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt_xl(xv, lv):
            return np.array([-0.55 + xv * 0.72, -0.45 + lv * 0.40, 0.0])

        ax_x = Arrow(pt_xl(-2.3, 0), pt_xl(4.2, 0), buff=0, color=WHITE, stroke_opacity=0.42, stroke_width=2.0)
        ax_l = Arrow(pt_xl(0, -1.6), pt_xl(0, 6.2), buff=0, color=WHITE, stroke_opacity=0.42, stroke_width=2.0)
        lx = Text("x", font=SANS, font_size=19, color=WHITE).next_to(ax_x.get_end(), DOWN, buff=0.06)
        ll = Text("λ", font=SANS, font_size=19, color=WHITE).next_to(ax_l.get_end(), RIGHT, buff=0.06)

        xs_c = np.linspace(-2.0, 4.0, 65)
        curve_max = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([pt_xl(xv, lam_max(xv)) for xv in xs_c])
        curve_min = VMobject(color=LAVENDER, stroke_width=3.0, stroke_opacity=0.8).set_points_smoothly([pt_xl(xv, lam_min(xv)) for xv in xs_c])
        l_max_lbl = Text("λ_max(x)", font=SANS, font_size=17, color=CYAN).move_to(pt_xl(3.3, 5.45))
        l_min_lbl = Text("λ_min(x)", font=SANS, font_size=17, color=LAVENDER).move_to(pt_xl(3.3, -1.35))
        t4_dash = DashedLine(pt_xl(-2.2, 4.0), pt_xl(4.0, 4.0), color=GOLD, stroke_width=2.2)
        base_eg = VGroup(ax_x, ax_l, lx, ll, curve_max, curve_min, l_max_lbl, l_min_lbl, t4_dash)
        self.play(FadeIn(base_eg), run_time=1.4)

        x_tr = ValueTracker(-1.8)

        def make_eig_probe():
            xv = x_tr.get_value()
            l1 = lam_max(xv)
            l2 = lam_min(xv)
            at_opt = abs(xv - 1.0) < 0.08
            col = GOLD if at_opt else MINT
            p1 = pt_xl(xv, l1)
            p2 = pt_xl(xv, l2)
            seg = Line(p2, p1, color=col, stroke_width=3.2)
            d1 = Dot(p1, radius=0.11, color=col)
            d2 = Dot(p2, radius=0.09, color=LAVENDER)
            ring = Circle(radius=0.22, color=col, stroke_width=2.5).move_to(p1)
            tag_o = "ĐẠT CỰC TIỂU t*=4 ✓" if at_opt else "Đang quét x..."
            read = fit_readout(f"x = {xv:+.2f}  ·  λ_max = {l1:.2f},  λ_min = {l2:+.2f}   [{tag_o}]", col)
            return VGroup(seg, d1, d2, ring, read)

        eig_obj = always_redraw(make_eig_probe)
        self.add(eig_obj)
        self.play(x_tr.animate.set_value(3.8), run_time=14.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(1.0), run_time=11.0, rate_func=smooth)
        self.wait(6.0)
        self.play(x_tr.animate.set_value(-0.5), run_time=4.5, rate_func=smooth)
        self.play(x_tr.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.wait(1.5)
        self.remove(eig_obj)
        self.play(FadeOut(Group(cap2, card2, base_eg)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Schur Complement Bridge SOCP <= SDP
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Bổ đề Bù Schur:  ‖u‖₂ ≤ t  ⇔  [[tI, u], [uᵀ, t]] ≽ 0", color=MINT, size=21, y=4.08)
        card3 = badge_box([
            ("Cầu nối vàng chứng minh SOCP ⊆ SDP:", GOLD, 20),
            ("• Ma trận khối 3×3:  M(u, t) = [[t, 0, u₁], [0, t, u₂], [u₁, u₂, t]].", CYAN, 20),
            ("• Ba trị riêng của M(u, t) là:  t,  t + ‖u‖₂,  và  t − ‖u‖₂.", MINT, 20),
            ("• Mọi trị riêng ≥ 0  ⇔  t − ‖u‖₂ ≥ 0  ⇔  u nằm trong đĩa bán kính t!", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        t_lim = 1.5
        disk = Circle(radius=t_lim * 1.15, fill_color=TEAL, fill_opacity=0.20, stroke_color=TEAL, stroke_width=3.2).move_to([0, 0.35, 0])
        ax_u1 = Arrow([-2.3, 0.35, 0], [2.3, 0.35, 0], buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax_u2 = Arrow([0, -1.75, 0], [0, 2.45, 0], buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        disk_lbl = Text("‖u‖₂ ≤ t = 1.50", font=SANS, font_size=18, color=TEAL).move_to([-1.55, 2.15, 0])
        base_sch = VGroup(disk, ax_u1, ax_u2, disk_lbl)
        self.play(FadeIn(base_sch), run_time=1.2)

        s_tr = ValueTracker(0.0)

        def make_schur_probe():
            s = s_tr.get_value()
            # Spiral outward then back inside
            ang = s * 2.0 * math.pi
            rad = 0.35 + 1.55 * math.sin(s * math.pi)
            u1, u2 = rad * math.cos(ang), rad * math.sin(ang)
            lam3 = t_lim - rad
            ok = lam3 >= -1e-4
            col = MINT if ok else CORAL
            p = np.array([u1 * 1.15, 0.35 + u2 * 1.15, 0.0])
            vec = Arrow([0, 0.35, 0], p, buff=0, color=col, stroke_width=3.6)
            dp = Dot(p, radius=0.10, color=col)
            # Eigenvalue bar for lam3 = t - ||u||_2 on right
            bx = 2.38
            by_mid = 0.35
            bh = np.clip(lam3 * 1.1, -1.4, 1.4)
            zline = Line([bx - 0.25, by_mid, 0], [bx + 0.25, by_mid, 0], color=WHITE, stroke_width=2.0)
            bar = Line([bx, by_mid, 0], [bx, by_mid + bh, 0], color=col, stroke_width=12.0)
            bt = Text("λ₃", font=SANS, font_size=17, color=col).next_to([bx, by_mid + bh, 0], UP if bh >= 0 else DOWN, buff=0.06)
            status = "M ≽ 0 ✓" if ok else "M BẤT ĐỊNH ✗"
            read = fit_readout(f"‖u‖₂ = {rad:.2f}  ·  λ₃ = t − ‖u‖₂ = {lam3:+.2f}   [{status}]", col)
            return VGroup(vec, dp, zline, bar, bt, read)

        sch_obj = always_redraw(make_schur_probe)
        self.add(sch_obj)
        self.play(s_tr.animate.set_value(1.0), run_time=28.0, rate_func=linear)
        self.play(s_tr.animate.set_value(0.18), run_time=6.5, rate_func=smooth)
        self.wait(3.0)
        self.remove(sch_obj)
        self.play(FadeOut(Group(cap3, card3, base_sch)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Rank-1 Relaxation & Spectrahedron (Max-Cut Intuition)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bước 4 · Nới lỏng SDP:  Bỏ ràng buộc phi lồi rank(X) = 1", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Ý tưởng Goemans–Williamson (Max-Cut, đảm bảo 0.878):", GOLD, 20),
            ("• Biến rời rạc xᵢ ∈ {−1, +1}  ⇔  X = xxᵀ,  Xᵢᵢ = 1,  X ≽ 0,  rank(X) = 1.", CYAN, 19),
            ("• Bỏ điều kiện rank(X) = 1  ⇒  bài toán SDP lồi hoàn toàn (Spectrahedron)!", MINT, 20),
            ("• Các đỉnh nhọn chạm tổ hợp {−1, +1}; miền cong lồi bao bọc mượt mà.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        rel_tr = ValueTracker(0.0)
        th_sq = np.linspace(0, 2 * math.pi, 64)

        def make_spectrahedron():
            s = rel_tr.get_value()
            # Morph from discrete 4 vertices {(+/-1, +/-1)} / diamond to smooth inflated spectrahedron (elliptope projection)
            pts = []
            for th in th_sq:
                # L1/square -> smoothed rounded square (p-norm p=2 -> p=4 -> circle)
                c, si = math.cos(th), math.sin(th)
                r_base = 1.65 / (abs(c) + abs(si) + 1e-6)
                r_smooth = 1.65
                r = r_base * (1 - s) + r_smooth * s
                pts.append(np.array([r * c, 0.35 + r * si, 0.0]))
            col = interpolate_color(ManimColor(CORAL), ManimColor(LAVENDER), s)
            poly = Polygon(*pts, fill_color=col, fill_opacity=0.22, stroke_color=col, stroke_width=3.6)
            verts = VGroup(*[
                Dot([1.65 * vx, 0.35 + 1.65 * vy, 0], radius=0.10, color=GOLD)
                for vx, vy in [(1, 0), (-1, 0), (0, 1), (0, -1)]
            ])
            lbl = "SPECTRAHEDRON LỒI (X ≽ 0, Xᵢᵢ = 1) ✓" if s > 0.92 else f"Nới lỏng bỏ rank(X)=1   ({int(round(s*100))}%)"
            read = fit_readout(lbl, col)
            return VGroup(poly, verts, read)

        spec_obj = always_redraw(make_spectrahedron)
        self.add(spec_obj)
        self.play(rel_tr.animate.set_value(1.0), run_time=18.0, rate_func=smooth)
        self.wait(4.5)
        self.play(rel_tr.animate.set_value(0.0), run_time=7.0, rate_func=smooth)
        self.play(rel_tr.animate.set_value(1.0), run_time=4.5, rate_func=smooth)
        self.wait(1.5)
        self.remove(spec_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Formula & Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Quy hoạch Nửa xác định (SDP)", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("Dạng chuẩn SDP:", GOLD, 22),
            ("  min tr(CX)   s.t.   tr(AᵢX) = bᵢ  (i = 1..m),   X ≽ 0", CYAN, 20),
            ("• Dạng LMI:  min cᵀx  s.t.  x₁F₁ + … + xₙFₙ + G ≼ 0,  Ax = b.", MINT, 20),
            ("• Chuỗi bao hàm:  LP  ⊂  QP  ⊂  QCQP  ⊂  SOCP  ⊂  SDP.", LAVENDER, 20),
            ("• Bù Schur + Nới lỏng rank-1 là vũ khí tối thượng trong AI & Điều khiển.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.8, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(19.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
