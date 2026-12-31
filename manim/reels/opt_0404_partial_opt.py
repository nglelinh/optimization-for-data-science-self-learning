"""Manim 3D-neon reel (>= 3 min): Partial Optimization — Mini-SVM Hinge Loss, Saddle Counter-example & 3D Epigraph Projection.
Lesson: 04-04 Partial Optimization (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 04-04 ───────────────────────────────────
# min_{w, xi} 0.5*w^2 + 2*xi  s.t. xi >= 0, xi >= 1 - 2*w
# Partial opt over xi: xi*(w) = max(0, 1 - 2*w)
# Reduced g(w) = 0.5*w^2 + 2*max(0, 1 - 2*w)
# Global minimum: w* = 0.5, xi* = 0, g(0.5) = 0.125
def g_svm(w):
    return 0.5 * w * w + 2.0 * max(0.0, 1.0 - 2.0 * w)

assert abs(g_svm(0.5) - 0.125) < 1e-9
assert g_svm(0.0) == 2.0 and g_svm(1.0) == 0.5 and g_svm(0.5) < g_svm(0.4) and g_svm(0.5) < g_svm(0.6)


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


class OptPartialOpt(Scene):
    def construct(self):
        stars = make_starfield(90, seed=404)
        self.add(stars)

        tag = Text("CHƯƠNG 04 · BÀI 04-04 TỐI ƯU HÓA TỪNG PHẦN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tối Ưu Hóa Từng Phần", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("SVM Biên Mềm → Hàm Mất Mát Bản Lề (Hinge Loss)", size=29, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # Stage coords for (w, xi) plane: w in [-0.6, 1.6], xi in [-0.3, 2.5]
        def pt_wxi(w, xi):
            px = -0.95 + w * 2.15
            py = -1.25 + xi * 1.55
            return np.array([px, py, 0.0])

        ax_w = Arrow(pt_wxi(-0.55, 0), pt_wxi(1.55, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_xi = Arrow(pt_wxi(0, -0.25), pt_wxi(0, 2.45), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lw = Text("w", font=SANS, font_size=19, color=WHITE).next_to(ax_w.get_end(), DOWN, buff=0.08)
        lxi = Text("ξ", font=SANS, font_size=19, color=WHITE).next_to(ax_xi.get_end(), RIGHT, buff=0.08)

        # Feasible wedge: xi >= max(0, 1 - 2w)
        wedge = Polygon(
            pt_wxi(-0.55, 2.1), pt_wxi(0.5, 0.0), pt_wxi(1.55, 0.0),
            pt_wxi(1.55, 2.4), pt_wxi(-0.55, 2.4),
            fill_color=TEAL, fill_opacity=0.20, stroke_width=0,
        )
        hinge_env = VMobject(color=GOLD, stroke_width=4.4).set_points_as_corners([
            pt_wxi(-0.55, 2.1), pt_wxi(0.5, 0.0), pt_wxi(1.55, 0.0),
        ])
        lbl_env = Text("ξ*(w) = max(0, 1−2w)", font=SANS, font_size=17, color=GOLD).move_to(pt_wxi(0.72, 1.55))
        base_wxi = VGroup(wedge, ax_w, ax_xi, lw, lxi, hinge_env, lbl_env)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Fix w, Drop xi Down to xi*(w) = max(0, 1 - 2w)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Bước 1 · Cố định w, tối ưu theo biến phụ ξ → max(0, 1−2w)", color=GOLD, size=22, y=4.08)
        card1 = badge_box([
            ("Ví dụ SVM mini · min ½w² + 2ξ  s.t.  ξ ≥ 0, ξ ≥ 1 − 2w:", GOLD, 20),
            ("• Hai ràng buộc gộp thành:  ξ ≥ max(0, 1 − 2w).", WHITE, 20),
            ("• Vì hệ số của ξ là +2 > 0, cực tiểu theo ξ chọn đáy ξ*(w)!", MINT, 20),
            ("• Quét từng lát dọc w: viên bi rơi chạm đúng đường bản lề vàng.", CYAN, 20),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base_wxi), FadeIn(card1), run_time=2.2,
        )

        w_tr = ValueTracker(-0.40)

        def make_slice():
            w = w_tr.get_value()
            x_star = max(0.0, 1.0 - 2.0 * w)
            p_top = pt_wxi(w, 2.35)
            p_bot = pt_wxi(w, x_star)
            vline = DashedLine(p_top, p_bot, color=CYAN, stroke_width=2.8)
            arr = Arrow(pt_wxi(w, min(2.3, x_star + 0.65)), p_bot, buff=0.04, color=MINT, stroke_width=3.6, max_tip_length_to_length_ratio=0.22)
            dot = Dot(p_bot, radius=0.11, color=GOLD)
            ring = Circle(radius=0.22, color=GOLD, stroke_width=2.5).move_to(p_bot)
            read = fit_readout(f"w = {w:+.2f}  ·  ξ*(w) = max(0, 1−2w) = {x_star:.2f}", GOLD)
            return VGroup(vline, arr, dot, ring, read)

        sl_obj = always_redraw(make_slice)
        self.add(sl_obj)
        self.play(w_tr.animate.set_value(1.35), run_time=14.0, rate_func=smooth)
        self.play(w_tr.animate.set_value(0.50), run_time=10.0, rate_func=smooth)
        self.wait(4.0)
        self.play(w_tr.animate.set_value(-0.20), run_time=6.0, rate_func=smooth)
        self.play(w_tr.animate.set_value(0.50), run_time=5.0, rate_func=smooth)
        self.remove(sl_obj)
        self.play(FadeOut(Group(cap1, card1, base_wxi)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Reduced 1D Unconstrained Convex Function g(w)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Hàm rút gọn 1 biến g(w) = ½w² + 2 max(0, 1−2w)", color=CYAN, size=22, y=4.08)
        card2 = badge_box([
            ("Thay ξ*(w) vào bài toán → không ràng buộc chỉ còn 1 biến w:", GOLD, 20),
            ("• w < 0.5:  g(w) = ½w² + 2 − 4w,  g'(w) = w − 4 < 0 (giảm mạnh).", CORAL, 20),
            ("• w ≥ 0.5:  g(w) = ½w²  (parabol tăng dần từ w = 0.5).", CYAN, 20),
            ("• Nghiệm toàn cục: w* = 0.5, ξ* = 0, g* = 0.125 (tại góc gãy!).", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        def pt_g(w, val):
            px = -1.05 + w * 1.90
            py = -1.35 + val * 0.92
            return np.array([px, py, 0.0])

        ax_gw = Arrow(pt_g(-0.6, 0), pt_g(1.85, 0), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        ax_gy = Arrow(pt_g(0, -0.25), pt_g(0, 4.4), buff=0, color=WHITE, stroke_opacity=0.40, stroke_width=2.0)
        lgw = Text("w", font=SANS, font_size=19, color=WHITE).next_to(ax_gw.get_end(), DOWN, buff=0.08)
        lgy = Text("g(w)", font=SANS, font_size=19, color=WHITE).next_to(ax_gy.get_end(), RIGHT, buff=0.08)

        ws_l = np.linspace(-0.5, 0.5, 45)
        ws_r = np.linspace(0.5, 1.8, 45)
        crv_l = VMobject(color=CORAL, stroke_width=4.5).set_points_smoothly([pt_g(w, g_svm(w)) for w in ws_l])
        crv_r = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([pt_g(w, g_svm(w)) for w in ws_r])
        d_kink = Dot(pt_g(0.5, 0.125), radius=0.11, color=GOLD)
        l_kink = Text("w*=0.5, g*=0.125", font=SANS, font_size=17, color=GOLD).next_to(d_kink, DOWN + RIGHT, buff=0.08)
        base_g = VGroup(ax_gw, ax_gy, lgw, lgy, crv_l, crv_r, d_kink, l_kink)

        self.play(FadeIn(cap2), FadeIn(card2), FadeIn(base_g), run_time=1.6)

        wg_tr = ValueTracker(-0.45)

        def make_g_probe():
            w = wg_tr.get_value()
            gv = g_svm(w)
            p = pt_g(w, gv)
            at_opt = abs(w - 0.5) < 0.04
            col = GOLD if at_opt else (CORAL if w < 0.5 else CYAN)
            drop = DashedLine(p, pt_g(w, 0), color=col, stroke_width=2.6)
            dp = Dot(p, radius=0.11, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.6).move_to(p)
            branch = "ĐÁY TỐI ƯU ★" if at_opt else ("g'(w)=w−4<0" if w < 0.5 else "g'(w)=w>0")
            read = fit_readout(f"w={w:+.2f}  ·  g(w)={gv:.3f}   [{branch}]", col)
            return VGroup(drop, dp, ring, read)

        g_probe = always_redraw(make_g_probe)
        self.add(g_probe)
        self.play(wg_tr.animate.set_value(1.70), run_time=14.0, rate_func=smooth)
        self.play(wg_tr.animate.set_value(0.50), run_time=11.0, rate_func=smooth)
        self.wait(4.5)
        self.play(wg_tr.animate.set_value(-0.25), run_time=5.5, rate_func=smooth)
        self.play(wg_tr.animate.set_value(0.50), run_time=4.5, rate_func=smooth)
        self.remove(g_probe)
        self.play(FadeOut(Group(cap2, card2, base_g)), run_time=1.2)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Pitfall — Joint Convexity vs Separate Convexity (f=xy)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Cảnh báo · Lồi riêng lẻ (f = xy) KHÔNG đủ — phải lồi ĐỒNG THỜI!", color=CORAL, size=21, y=4.08)
        card3 = badge_box([
            ("Phản ví dụ bài học · Mặt yên ngựa f(x, y) = x·y:", GOLD, 21),
            ("• Cố định y → tuyến tính theo x (lồi); cố định x → tuyến tính theo y.", CYAN, 20),
            ("• Nhưng dọc đường chéo y = −x:  f(x, −x) = −x²  (LÕM xuống!).", CORAL, 20),
            ("• Định lý chỉ đúng khi f(x, y) lồi ĐỒNG THỜI theo cặp (x, y) ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        az_s = ValueTracker(0.45)
        u_s = np.linspace(-1.25, 1.25, 22)
        v_s = [-1.0, -0.5, 0.0, 0.5, 1.0]

        def make_saddle():
            az = az_s.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            # Straight lines along fixed y (appear convex separately!)
            for y0 in v_s:
                pts3 = np.column_stack([u_s, np.full_like(u_s, y0), 0.72 * u_s * y0])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in rot]
                g.add(VMobject(color=CYAN, stroke_width=2.8, stroke_opacity=0.65).set_points_smoothly(pts2))
            # Concave diagonal y = -x -> z = -0.72 * x^2 (RED warning arch!)
            diag_neg = np.column_stack([u_s, -u_s, -0.72 * u_s * u_s])
            drot = diag_neg @ R.T
            dpts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in drot]
            g.add(VMobject(color=CORAL, stroke_width=5.2).set_points_smoothly(dpts2))
            # Convex diagonal y = +x -> z = +0.72 * x^2
            diag_pos = np.column_stack([u_s, u_s, 0.72 * u_s * u_s])
            prot = diag_pos @ R.T
            ppts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in prot]
            g.add(VMobject(color=MINT, stroke_width=4.0, stroke_opacity=0.85).set_points_smoothly(ppts2))
            read = fit_readout("f(x, −x) = −x² (đỏ: LÕM)  ·  KHÔNG lồi đồng thời ✗", CORAL)
            g.add(read)
            return g

        sad_obj = always_redraw(make_saddle)
        self.add(sad_obj)
        self.play(az_s.animate.set_value(0.45 + 4.0 * math.pi), run_time=34.0, rate_func=linear)
        self.wait(3.2)
        self.remove(sad_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Epigraph Projection (Why g(x) Stays Convex)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Chứng minh hình học 3D · Chiếu Epigraph bảo toàn tính lồi", color=LAVENDER, size=21, y=4.08)
        card4 = badge_box([
            ("Vì sao g(x) = inf_{y∈C} f(x, y) luôn lồi?", GOLD, 21),
            ("• Tập trên đồ thị epi(f) trong không gian (x, y, t) là tập lồi.", CYAN, 20),
            ("• epi(g) chính là HÌNH CHIẾU của epi(f) xuống mặt phẳng (x, t)!", MINT, 20),
            ("• Phép chiếu tuyến tính luôn bảo toàn tính lồi → g(x) lồi ✓", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_e = ValueTracker(0.25)
        w_3 = np.linspace(-0.7, 1.4, 24)
        xi_offsets = [0.0, 0.35, 0.70, 1.05]

        def make_epi_proj():
            az = az_e.get_value()
            R = rot_matrix(elev=1.06, azim=az)
            g = VGroup()
            cols = [GOLD, MINT, CYAN, LAVENDER]
            for off, col in zip(xi_offsets, cols):
                xi_v = np.maximum(0.0, 1.0 - 2.0 * w_3) + off
                z_v = 0.5 * w_3**2 + 1.2 * xi_v - 1.15
                pts3 = np.column_stack([w_3 - 0.35, xi_v * 0.55 - 0.65, z_v * 0.65])
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in rot]
                g.add(VMobject(color=col, stroke_width=4.2 if off == 0.0 else 2.8, stroke_opacity=0.95 if off == 0.0 else 0.65).set_points_smoothly(pts2))
            # Projected lower envelope on back wall y_wall = -1.25
            z_env = 0.5 * w_3**2 + 1.2 * np.maximum(0.0, 1.0 - 2.0 * w_3) - 1.15
            proj3 = np.column_stack([w_3 - 0.35, np.full_like(w_3, -1.25), z_env * 0.65])
            prot = proj3 @ R.T
            ppts2 = [np.array([p[0] * 1.15, 0.35 + p[1] * 1.15, 0.0]) for p in prot]
            g.add(VMobject(color=PINK, stroke_width=4.8).set_points_smoothly(ppts2))
            # Minimum dot at w=0.5 on projected envelope
            m3 = np.array([0.5 - 0.35, -1.25, (0.5 * 0.25 - 1.15) * 0.65]) @ R.T
            mp2 = np.array([m3[0] * 1.15, 0.35 + m3[1] * 1.15, 0.0])
            g.add(Dot(mp2, radius=0.12, color=GOLD))
            g.add(Circle(radius=0.23, color=GOLD, stroke_width=2.5).move_to(mp2))
            return g

        epi_obj = always_redraw(make_epi_proj)
        self.add(epi_obj)
        self.play(az_e.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.8)
        self.remove(epi_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Tối ưu hóa Từng phần & SVM Hinge Loss", color=MINT, size=23, y=3.65)
        summary = badge_box([
            ("• Định lý:  f(x, y) lồi đồng thời, C lồi ⇒ g(x) = min_{y∈C} f(x,y) lồi.", GOLD, 20),
            ("• Cơ chế:   epi(g) = hình chiếu tuyến tính của tập lồi epi(f).", CYAN, 20),
            ("• SVM:  min ½‖β‖₂² + C∑ξᵢ  ⇔  min ½‖β‖₂² + C∑max(0, 1−yᵢ(xᵢᵀβ+β₀)).", MINT, 19),
            ("• Đánh đổi: Bỏ biến phụ ξᵢ (ít biến hơn) ↔ hàm max không trơn.", LAVENDER, 20),
            ("• Bài học 04-04 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
