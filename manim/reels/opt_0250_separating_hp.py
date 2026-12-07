"""Manim 3D-neon reel (>= 3 min): Separating and Supporting Hyperplane Theorems.
Lesson: 02-05 Separating and supporting hyperplanes (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-05 ──────────────────────────────────
# C = {||x||_2 <= 1}, D = {||x - (4, 0)||_2 <= 1}
C_CTR = np.array([0.0, 0.0])
D_CTR = np.array([4.0, 0.0])
C_STAR = np.array([1.0, 0.0])
D_STAR = np.array([3.0, 0.0])
DIST_CD = float(np.linalg.norm(D_STAR - C_STAR))
A_SEP = D_STAR - C_STAR  # (2, 0)
M_MID = 0.5 * (C_STAR + D_STAR)  # (2, 0)
B_SEP = float(A_SEP @ M_MID)  # 4.0 -> 2 x1 = 4 <=> x1 = 2
assert abs(DIST_CD - 2.0) < 1e-9
assert abs(B_SEP - 4.0) < 1e-9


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


class OptSepSupHyperplanes(Scene):
    def construct(self):
        stars = make_starfield(90, seed=250)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · HÌNH HỌC TẬP LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Siêu phẳng phân tách & hỗ trợ", size=42, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nền tảng của SVM · Farkas · Đối ngẫu", size=33, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Separating Hyperplane Construction (Exact Lesson Example!)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Dựng siêu phẳng phân tách hai hình tròn (Ví dụ bài học)", color=CYAN, size=22, y=4.05)
        card1 = badge_box([
            ("C = {‖x‖₂ ≤ 1} (tâm (0,0)),   D = {‖x − (4,0)‖₂ ≤ 1} (tâm (4,0)):", GOLD, 20),
            ("• Cặp điểm gần nhau nhất: c* = (1, 0), d* = (3, 0), khoảng cách = 2.", CYAN, 20),
            ("• Pháp tuyến a = d* − c* = (2, 0), trung điểm m = (2, 0) ⇒ b = 4.", MINT, 20),
            ("• Siêu phẳng phân tách chặt: 2x₁ = 4 ⇔ x₁ = 2 (lề = 1 mỗi bên!).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Map math (x1, x2) with x1 in [-1.5, 5.5] to stage coords
        def pt_cd(x1, x2):
            return np.array([-1.65 + x1 * 0.82, 0.35 + x2 * 0.82, 0.0])

        r_sc = 0.82
        c_disk = Circle(radius=r_sc, color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=3.5).move_to(pt_cd(0, 0))
        d_disk = Circle(radius=r_sc, color=PINK, fill_color=PINK, fill_opacity=0.25, stroke_width=3.5).move_to(pt_cd(4, 0))
        lbl_c = Text("C (0,0)", font=SANS, font_size=20, color=CYAN).move_to(pt_cd(0, 0) + DOWN * 1.15)
        lbl_d = Text("D (4,0)", font=SANS, font_size=20, color=PINK).move_to(pt_cd(4, 0) + DOWN * 1.15)
        self.play(Create(c_disk), Create(d_disk), FadeIn(lbl_c), FadeIn(lbl_d), run_time=2.0)

        # Animate searching closest pair (c, d) converging to c*=(1,0), d*=(3,0)
        pair_tr = ValueTracker(0.0)

        def make_closest_search():
            s = pair_tr.get_value()  # 0..1
            a_c = 1.45 * (1.0 - s) * math.cos(3.0 * s)
            a_d = math.pi - 1.35 * (1.0 - s) * math.cos(2.5 * s)
            pc_m = np.array([math.cos(a_c), math.sin(a_c)])
            pd_m = np.array([4.0 + math.cos(a_d), math.sin(a_d)])
            dist = float(np.linalg.norm(pd_m - pc_m))
            pc = pt_cd(pc_m[0], pc_m[1])
            pd = pt_cd(pd_m[0], pd_m[1])
            seg = Line(pc, pd, color=GOLD, stroke_width=3.8)
            dc = Dot(pc, radius=0.09, color=WHITE)
            dd = Dot(pd, radius=0.09, color=WHITE)
            txt = Text(f"Tìm min ‖d − c‖₂ = {dist:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.75, 0])
            return VGroup(seg, dc, dd, txt)

        search_dyn = always_redraw(make_closest_search)
        self.add(search_dyn)
        self.play(pair_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(2.0)
        self.remove(search_dyn)

        # Lock c*, d*, normal a, and draw separating hyperplane x1 = 2 + margin shading!
        p_cs = pt_cd(1, 0)
        p_ds = pt_cd(3, 0)
        p_m = pt_cd(2, 0)
        min_seg = DashedLine(p_cs, p_ds, color=GOLD, stroke_width=3.2)
        dot_cs = Dot(p_cs, radius=0.09, color=CYAN)
        dot_ds = Dot(p_ds, radius=0.09, color=PINK)
        dot_m = Dot(p_m, radius=0.09, color=GOLD)
        sep_line = Line(pt_cd(2, -2.5), pt_cd(2, 2.5), color=MINT, stroke_width=5.0)
        norm_arr = Arrow(p_m, pt_cd(3.0, 0), buff=0, color=GOLD, stroke_width=5.0)
        lbl_sep = Text("x₁ = 2 (aᵀx = b)", font=SANS, font_size=21, color=MINT).move_to(pt_cd(2, 2.75))
        lbl_a = Text("a = (2,0)", font=SANS, font_size=19, color=GOLD).next_to(norm_arr, UP, buff=0.14)
        self.play(Create(min_seg), FadeIn(dot_cs), FadeIn(dot_ds), FadeIn(dot_m), run_time=1.8)
        self.play(Create(sep_line), Create(norm_arr), FadeIn(lbl_sep), FadeIn(lbl_a), run_time=2.4)

        # Tilt & slide separating hyperplane within the strict separation gap!
        tilt_tr = ValueTracker(0.0)

        def make_margin_sweep():
            v = tilt_tr.get_value()
            ang = 0.28 * math.sin(v)
            shift_x = 0.45 * math.sin(v * 0.5)
            ctr = pt_cd(2.0 + shift_x, 0.0)
            dv = np.array([-math.sin(ang), math.cos(ang), 0.0]) * 2.4
            ln = Line(ctr - dv, ctr + dv, color=SKY, stroke_width=3.2, stroke_opacity=0.85)
            lbl = Text("Phân tách chặt: aᵀx < b < aᵀy (vô số mặt tách)", font=SANS, font_size=19, color=SKY).move_to([0, -2.25, 0])
            return VGroup(ln, lbl)

        mar_dyn = always_redraw(make_margin_sweep)
        self.add(mar_dyn)
        self.play(tilt_tr.animate.set_value(4.0 * math.pi), run_time=16.0, rate_func=linear)
        self.wait(2.5)
        self.remove(mar_dyn)

        self.play(FadeOut(Group(
            cap1, card1, c_disk, d_disk, lbl_c, lbl_d, min_seg, dot_cs, dot_ds, dot_m,
            sep_line, norm_arr, lbl_sep, lbl_a,
        )), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Strict Separation vs Asymptote & Converse Counterexample
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Phân tách chặt & Hai lưu ý tinh tế của định lý", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("Khi nào phân tách NGHIÊM NGẶT (aᵀx < b < aᵀy)?", GOLD, 21),
            ("• Đủ: C, D lồi, đóng, rời nhau và ít nhất 1 tập bị chặn (compact).", MINT, 20),
            ("• Nếu cả hai không bị chặn: C = {y ≥ 1/x, x>0}, D = {y ≤ 0} chỉ tách yếu!", CORAL, 20),
            ("• Chiều ngược SAI: C = D = {0} vẫn có x = 0 thỏa aᵀx ≤ 0 ≤ aᵀy.", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Draw hyperbola y >= 1/x (x > 0) vs lower halfplane y <= 0
        def pt_h(x, y):
            return np.array([-2.35 + x * 0.95, -0.45 + y * 0.85, 0.0])

        xs_h = np.linspace(0.32, 4.9, 60)
        curve_pts = [pt_h(x, 1.0 / x) for x in xs_h]
        poly_c = curve_pts + [pt_h(4.9, 3.2), pt_h(0.32, 3.2)]
        reg_c = Polygon(*poly_c, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=0)
        crv_c = VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(curve_pts)
        reg_d = Polygon(pt_h(-0.2, 0), pt_h(4.9, 0), pt_h(4.9, -1.6), pt_h(-0.2, -1.6),
                        color=PINK, fill_color=PINK, fill_opacity=0.20, stroke_width=0)
        asym = Line(pt_h(-0.2, 0), pt_h(4.9, 0), color=GOLD, stroke_width=4.0)
        lbl_hc = Text("C = {y ≥ 1/x, x > 0}", font=SANS, font_size=20, color=CYAN).move_to(pt_h(2.5, 2.3))
        lbl_hd = Text("D = {y ≤ 0}", font=SANS, font_size=20, color=PINK).move_to(pt_h(2.5, -0.95))
        self.play(FadeIn(reg_c), Create(crv_c), FadeIn(reg_d), Create(asym), FadeIn(lbl_hc), FadeIn(lbl_hd), run_time=2.5)

        # Animate point sliding right along y = 1/x approaching y = 0 (gap -> 0!)
        x_tr = ValueTracker(0.5)

        def make_asym_probe():
            xv = x_tr.get_value()
            yv = 1.0 / xv
            p_top = pt_h(xv, yv)
            p_bot = pt_h(xv, 0.0)
            seg = Line(p_bot, p_top, color=CORAL, stroke_width=4.0)
            dt = Dot(p_top, radius=0.09, color=WHITE)
            db = Dot(p_bot, radius=0.09, color=GOLD)
            txt = Text(f"x = {xv:.1f}  ⇒  khoảng cách = 1/x = {yv:.2f} → 0 (không tách chặt!)",
                       font=SANS, font_size=19, color=CORAL).move_to([0, 2.85, 0])
            return VGroup(seg, dt, db, txt)

        as_dyn = always_redraw(make_asym_probe)
        self.add(as_dyn)
        self.play(x_tr.animate.set_value(4.7), run_time=16.0, rate_func=smooth)
        self.wait(3.0)
        self.play(x_tr.animate.set_value(0.7), run_time=8.0, rate_func=smooth)
        self.play(x_tr.animate.set_value(4.7), run_time=5.0, rate_func=smooth)
        self.wait(1.0)

        self.remove(as_dyn)
        self.play(FadeOut(Group(cap2, card2, reg_c, crv_c, reg_d, asym, lbl_hc, lbl_hd)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Non-Convex Trap — Crescent Wrapping Around a Disk
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Bẫy tập không lồi: Trăng khuyết ôm lấy hình tròn", color=CORAL, size=23, y=4.05)
        card3 = badge_box([
            ("Vì sao giả thiết TẬP LỒI là bắt buộc?", GOLD, 21),
            ("• Hình trăng khuyết C (không lồi) và hình tròn D hoàn toàn rời nhau.", WHITE, 20),
            ("• Quay siêu phẳng 360°: MỌI đường thẳng đi giữa đều cắt xuyên qua C!", CORAL, 20),
            ("⇒ Không tồn tại siêu phẳng phân tách khi mất tính lồi!", PINK, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        # Build crescent C wrapping around disk D at orig + RIGHT*0.25
        th_out = np.linspace(-2.15, 2.15, 50)
        th_in = np.linspace(2.15, -2.15, 50)
        cresc_pts = (
            [orig + np.array([2.05 * math.cos(t) - 0.15, 2.05 * math.sin(t), 0]) for t in th_out]
            + [orig + np.array([1.22 * math.cos(t) + 0.35, 1.22 * math.sin(t), 0]) for t in th_in]
        )
        crescent = Polygon(*cresc_pts, color=CORAL, fill_color=CORAL, fill_opacity=0.28, stroke_width=3.5)
        inner_d = Circle(radius=0.68, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=3.5).move_to(orig + RIGHT * 0.25)
        lbl_cr = Text("C (Không lồi)", font=SANS, font_size=19, color=CORAL).move_to(orig + LEFT * 1.4 + UP * 1.95)
        lbl_id = Text("D", font=SANS, font_size=22, color=CYAN).move_to(orig + RIGHT * 0.25)
        self.play(FadeIn(crescent), FadeIn(inner_d), FadeIn(lbl_cr), FadeIn(lbl_id), run_time=2.0)

        # Sweep candidate hyperplane rotating 360 degrees around the disk tangent
        rot_tr = ValueTracker(0.0)

        def make_fail_line():
            a = rot_tr.get_value()
            n_vec = np.array([math.cos(a), math.sin(a), 0.0])
            t_vec = np.array([-math.sin(a), math.cos(a), 0.0])
            # Tangent to inner disk D on side n_vec
            pt = orig + RIGHT * 0.25 + n_vec * 0.80
            ln = Line(pt - t_vec * 2.4, pt + t_vec * 2.4, color=GOLD, stroke_width=4.2)
            st = Text(f"Góc {math.degrees(a) % 360:.0f}°: Cắt xuyên C hoặc chạm D → THẤT BẠI ✗",
                      font=SANS, font_size=19, color=CORAL).move_to([0, 2.85, 0])
            return VGroup(ln, Dot(pt, color=GOLD, radius=0.07), st)

        fail_dyn = always_redraw(make_fail_line)
        self.add(fail_dyn)
        self.play(rot_tr.animate.set_value(2.0 * math.pi), run_time=22.0, rate_func=linear)
        self.play(rot_tr.animate.set_value(3.0 * math.pi), run_time=12.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(fail_dyn)
        self.play(FadeOut(Group(cap3, card3, crescent, inner_d, lbl_cr, lbl_id)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Supporting Hyperplane Theorem (Smooth Circle & Sharp Corner)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Định lý siêu phẳng hỗ trợ tại biên ∂C", color=MINT, size=24, y=4.05)
        card4 = badge_box([
            ("Tại MỌI điểm biên x₀ ∈ ∂C của tập lồi C, luôn tồn tại a ≠ 0:", GOLD, 21),
            ("• Toàn bộ C nằm về một phía: aᵀx ≤ aᵀx₀ với mọi x ∈ C.", CYAN, 20),
            ("• Tại điểm trơn (hình tròn): siêu phẳng hỗ trợ là tiếp tuyến duy nhất.", MINT, 20),
            ("• Tại góc nhọn (đa giác): có cả QUẠT vô số siêu phẳng hỗ trợ!", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        lc = np.array([-1.55, 0.25, 0.0])
        rc = np.array([1.55, 0.25, 0.0])
        c_sm = Circle(radius=1.05, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.2).move_to(lc)
        # Right: triangle with sharp top vertex
        v_top = rc + np.array([0.0, 1.05, 0.0])
        v_bl = rc + np.array([-1.05, -0.85, 0.0])
        v_br = rc + np.array([1.05, -0.85, 0.0])
        c_poly = Polygon(v_top, v_bl, v_br, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3.2)
        l_t = Text("Biên trơn: 1 tiếp tuyến", font=SANS, font_size=19, color=CYAN).move_to(lc + UP * 2.15)
        r_t = Text("Góc nhọn: Quạt hỗ trợ", font=SANS, font_size=19, color=PINK).move_to(rc + UP * 2.15)
        self.play(Create(c_sm), Create(c_poly), FadeIn(l_t), FadeIn(r_t), run_time=2.0)

        # Synchronized animation: left rolls around circle (starting at c*=(1,0)), right fans through normal cone at v_top!
        sup_tr = ValueTracker(0.0)

        def make_sup_duo():
            s = sup_tr.get_value()  # 0..2pi
            # Left: tangent line + outward normal
            n_l = np.array([math.cos(s), math.sin(s), 0.0])
            t_l = np.array([-math.sin(s), math.cos(s), 0.0])
            x0_l = lc + n_l * 1.05
            ln_l = Line(x0_l - t_l * 1.25, x0_l + t_l * 1.25, color=MINT, stroke_width=4.0)
            arr_l = Arrow(x0_l, x0_l + n_l * 0.72, buff=0, color=GOLD, stroke_width=4.2)
            # Right: fan normal angle between +28 deg and +152 deg at v_top!
            ang_r = math.pi / 2.0 + 0.92 * math.sin(s * 1.5)
            n_r = np.array([math.cos(ang_r), math.sin(ang_r), 0.0])
            t_r = np.array([-math.sin(ang_r), math.cos(ang_r), 0.0])
            ln_r = Line(v_top - t_r * 1.25, v_top + t_r * 1.25, color=GOLD, stroke_width=4.0)
            arr_r = Arrow(v_top, v_top + n_r * 0.72, buff=0, color=PINK, stroke_width=4.2)
            return VGroup(ln_l, arr_l, Dot(x0_l, color=WHITE, radius=0.08), ln_r, arr_r, Dot(v_top, color=WHITE, radius=0.08))

        sup_dyn = always_redraw(make_sup_duo)
        self.add(sup_dyn)
        self.play(sup_tr.animate.set_value(2.0 * math.pi), run_time=22.0, rate_func=linear)
        self.play(sup_tr.animate.set_value(3.0 * math.pi), run_time=11.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(sup_dyn)
        self.play(FadeOut(Group(cap4, card4, c_sm, c_poly, l_t, r_t)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Siêu phẳng phân tách & Siêu phẳng hỗ trợ", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Phân tách: C, D lồi rời nhau ⇒ ∃ a ≠ 0, b: aᵀx ≤ b ≤ aᵀy.", CYAN, 21),
            ("2. Phân tách chặt: thêm C, D đóng & 1 tập bị chặn ⇒ aᵀx < b < aᵀy.", GOLD, 21),
            ("3. Hỗ trợ: ∀ x₀ ∈ ∂C của tập lồi C, ∃ a ≠ 0: aᵀx ≤ aᵀx₀ (∀x ∈ C).", MINT, 21),
            ("4. Ứng dụng: Biên cực đại SVM, Bổ đề Farkas & Đối ngẫu mạnh Slater.", PINK, 21),
            ("• Bài học 02-05 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
