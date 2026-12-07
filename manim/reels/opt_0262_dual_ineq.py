"""Manim 3D-neon reel (>= 3 min): Dual Generalized Inequalities & Pareto Scalarization.
Lesson: 02-06-02 Dual generalized inequalities (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02-06-02 ───────────────────────────────
# 4 design points p1=(1,4), p2=(2,2), p3=(4,1), p4=(3,3)
P_PTS = {
    "p₁": np.array([1.0, 4.0]),
    "p₂": np.array([2.0, 2.0]),
    "p₃": np.array([4.0, 1.0]),
    "p₄": np.array([3.0, 3.0]),
}
L1 = np.array([1.0, 1.0])  # -> [5, 4, 5, 6] => p2
L2 = np.array([3.0, 1.0])  # -> [7, 8, 13, 12] => p1
L3 = np.array([1.0, 3.0])  # -> [13, 8, 7, 12] => p3
assert [float(L1 @ P_PTS[k]) for k in ("p₁", "p₂", "p₃", "p₄")] == [5.0, 4.0, 5.0, 6.0]
assert [float(L2 @ P_PTS[k]) for k in ("p₁", "p₂", "p₃", "p₄")] == [7.0, 8.0, 13.0, 12.0]
assert [float(L3 @ P_PTS[k]) for k in ("p₁", "p₂", "p₃", "p₄")] == [13.0, 8.0, 7.0, 12.0]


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


class OptDualGenIneq(Scene):
    def construct(self):
        stars = make_starfield(90, seed=262)
        self.add(stars)

        tag = Text("CHƯƠNG 2 · VÔ HƯỚNG HÓA & PARETO", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bất đẳng thức tổng quát đối ngẫu", size=39, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Vô hướng hóa λᵀx & Biên sản xuất tối ưu", size=32, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        orig = np.array([0.0, 0.35, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~41s): Minimum Element via Strict Supporting Hyperplanes (∀λ ≻_{K*} 0)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Đặc trưng phần tử Tối tiểu (Minimum) qua mọi λ ≻_K* 0", color=CYAN, size=22, y=4.05)
        card1 = badge_box([
            ("x là phần tử TỐI TIỂU của S theo ⪯_K khi và chỉ khi:", GOLD, 21),
            ("• Với MỌI λ ≻_K* 0, x là nghiệm DUY NHẤT của min_{z∈S} λᵀz!", CYAN, 20),
            ("• Hình học: mọi siêu phẳng pháp tuyến λ > 0 chỉ chạm S tại đúng x.", MINT, 20),
            ("• Tính chất mạnh này KHÔNG đòi hỏi tập S phải lồi!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), FadeIn(cap1), FadeIn(card1), run_time=1.8)

        # Draw a set S with unique minimum x_min at bottom-left corner
        xmin = orig + np.array([-1.05, -1.05, 0])
        s_poly = Polygon(
            xmin,
            orig + np.array([1.25, -0.65, 0]),
            orig + np.array([1.55, 1.35, 0]),
            orig + np.array([-0.55, 1.25, 0]),
            color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=3.2,
        )
        d_xmin = Dot(xmin, radius=0.11, color=GOLD)
        lbl_xm = Text("x_min", font=SANS, font_size=21, color=GOLD).next_to(d_xmin, DL, buff=0.12)
        self.play(FadeIn(s_poly), FadeIn(d_xmin), FadeIn(lbl_xm), run_time=1.8)

        # Rotate lambda across the entire open first quadrant (8 deg to 82 deg) — stays pinned at x_min!
        ang_m = ValueTracker(math.radians(8.0))

        def make_min_sweep():
            a = ang_m.get_value()
            lv = np.array([math.cos(a), math.sin(a), 0.0])
            tv = np.array([-math.sin(a), math.cos(a), 0.0])
            hp = Line(xmin - tv * 1.9, xmin + tv * 1.9, color=GOLD, stroke_width=4.0)
            arr = Arrow(xmin, xmin + lv * 1.45, buff=0, color=MINT, stroke_width=4.8)
            txt = Text(f"λ = ({lv[0]:.2f}, {lv[1]:.2f}) ≻ 0  ⇒  argmin duy nhất = x_min ✓",
                       font=SANS, font_size=19, color=MINT).move_to([0, 2.95, 0])
            return VGroup(hp, arr, txt)

        min_dyn = always_redraw(make_min_sweep)
        self.add(min_dyn)
        self.play(ang_m.animate.set_value(math.radians(82.0)), run_time=13.5, rate_func=smooth)
        self.play(ang_m.animate.set_value(math.radians(8.0)), run_time=10.5, rate_func=smooth)
        self.play(ang_m.animate.set_value(math.radians(45.0)), run_time=7.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(min_dyn)
        self.play(FadeOut(Group(cap1, card1, s_poly, d_xmin, lbl_xm)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~48s): Exact Lesson 4-Point Scalarization Worked Example!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Tìm biên Pareto của 4 phương án (Ví dụ bài học)", color=GOLD, size=23, y=4.05)
        card2 = badge_box([
            ("4 phương án: p₁=(1,4),  p₂=(2,2),  p₃=(4,1),  p₄=(3,3):", GOLD, 20),
            ("• λ = (1,1) ⇒ [5, 4, 5, 6] → chọn p₂=(2,2)!", MINT, 20),
            ("• λ = (3,1) → chọn p₁=(1,4)  |  λ = (1,3) → chọn p₃=(4,1)!", CYAN, 20),
            ("• p₄=(3,3) bị p₂=(2,2) thống trị (p₂ ≺ p₄) ⇒ KHÔNG bao giờ Pareto!", CORAL, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt_p(x1, x2):
            return np.array([-2.25 + x1 * 0.94, -2.05 + x2 * 0.94, 0.0])

        ax1 = Arrow(pt_p(0, 0), pt_p(4.6, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax2 = Arrow(pt_p(0, 0), pt_p(0, 4.45), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        l_f1 = Text("f₁", font=SANS, font_size=20, color=WHITE).next_to(ax1.get_end(), RIGHT, buff=0.08)
        l_f2 = Text("f₂", font=SANS, font_size=20, color=WHITE).next_to(ax2.get_end(), LEFT, buff=0.10)

        # Dominated cone from p2 = (2, 2) showing p4 = (3, 3) is strictly inside!
        dom_box = Polygon(pt_p(2, 2), pt_p(4.5, 2), pt_p(4.5, 4.4), pt_p(2, 4.4),
                          color=CORAL, fill_color=CORAL, fill_opacity=0.12, stroke_width=1.8)
        par_chain = VMobject(color=MINT, stroke_width=3.2, stroke_opacity=0.75).set_points_as_corners([
            pt_p(1, 4), pt_p(2, 2), pt_p(4, 1)
        ])

        dots_g = VGroup()
        for name, vec in P_PTS.items():
            col = CORAL if name == "p₄" else MINT
            pos = pt_p(vec[0], vec[1])
            dots_g.add(Dot(pos, radius=0.11, color=col))
            dots_g.add(Text(f"{name}({int(vec[0])},{int(vec[1])})", font=SANS, font_size=18, color=col).next_to(pos, UR, buff=0.08))

        self.play(Create(ax1), Create(ax2), FadeIn(l_f1), FadeIn(l_f2), FadeIn(dom_box), Create(par_chain), FadeIn(dots_g), run_time=2.5)

        # Sweep level line lam^T x = c for the 3 exact lesson lambdas!
        phi_e = ValueTracker(math.atan2(1.0, 1.0))
        c_e = ValueTracker(1.2)

        def make_level_sweep():
            phi = phi_e.get_value()
            cval = c_e.get_value()
            lv = np.array([math.cos(phi), math.sin(phi)])
            if abs(phi - math.atan2(1.0, 1.0)) < 0.12:
                l_show = np.array([1.0, 1.0])
            elif abs(phi - math.atan2(1.0, 3.0)) < 0.12:
                l_show = np.array([3.0, 1.0])
            elif abs(phi - math.atan2(3.0, 1.0)) < 0.12:
                l_show = np.array([1.0, 3.0])
            else:
                l_show = lv * 2.0
            ctr_m = cval * lv
            tang_m = np.array([-lv[1], lv[0]])
            p_a = pt_p(*(ctr_m - 2.1 * tang_m))
            p_b = pt_p(*(ctr_m + 2.1 * tang_m))
            ln = Line(p_a, p_b, color=GOLD, stroke_width=4.2)
            scores = {k: float(l_show @ v) for k, v in P_PTS.items()}
            best_k = min(scores, key=scores.get)
            b_pos = pt_p(*P_PTS[best_k])
            ring = Circle(radius=0.22, color=GOLD, stroke_width=3.5).move_to(b_pos)
            txt = Text(
                f"λ = ({l_show[0]:.1f}, {l_show[1]:.1f}) ⇒ min tại {best_k} (λᵀx = {scores[best_k]:.1f})",
                font=SANS, font_size=19, color=GOLD,
            ).move_to([0, 2.95, 0])
            return VGroup(ln, ring, txt)

        lvl_dyn = always_redraw(make_level_sweep)
        self.add(lvl_dyn)

        # 1) lambda = (1, 1) -> hits p2=(2,2) at c = 4/sqrt(2) = 2.828
        self.play(c_e.animate.set_value(4.0 / math.sqrt(2.0)), run_time=8.0, rate_func=smooth)
        self.wait(3.0)
        # 2) lambda = (3, 1) -> hits p1=(1,4) at c = 7/sqrt(10) = 2.214
        self.play(phi_e.animate.set_value(math.atan2(1.0, 3.0)), c_e.animate.set_value(1.0), run_time=3.0)
        self.play(c_e.animate.set_value(7.0 / math.sqrt(10.0)), run_time=8.0, rate_func=smooth)
        self.wait(3.0)
        # 3) lambda = (1, 3) -> hits p3=(4,1) at c = 7/sqrt(10) = 2.214
        self.play(phi_e.animate.set_value(math.atan2(3.0, 1.0)), c_e.animate.set_value(1.0), run_time=3.0)
        self.play(c_e.animate.set_value(7.0 / math.sqrt(10.0)), run_time=7.0, rate_func=smooth)
        self.wait(5.0)

        self.remove(lvl_dyn)
        self.play(FadeOut(Group(cap2, card2, ax1, ax2, l_f1, l_f2, dom_box, par_chain, dots_g)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Non-Convex Pareto Dent Pitfall (Supporting Line Skips!)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Bẫy tập không lồi: Vô hướng hóa bỏ sót vùng lõm!", color=CORAL, size=22, y=4.05)
        card3 = badge_box([
            ("Khi tập S KHÔNG LỒI, chiều ngược của vô hướng hóa thất bại:", GOLD, 21),
            ("• Vùng lõm (màu hồng) vẫn gồm toàn các điểm cực tiểu Pareto!", PINK, 20),
            ("• Nhưng mọi đường thẳng λᵀx = c (λ ≻ 0) đều chạm hai mỏm ngoài trước!", CORAL, 20),
            ("⇒ Chỉ khi S LỒI ta mới quét đủ biên Pareto bằng vô hướng hóa!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        p_tl = orig + np.array([-1.55, 1.35, 0])
        p_dent = orig + np.array([-0.15, -0.15, 0])
        p_br = orig + np.array([1.35, -1.55, 0])
        p_tr = orig + np.array([1.75, 1.65, 0])
        nc_poly = Polygon(p_tl, p_dent, p_br, p_tr, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.2)
        dent_seg = VMobject(color=PINK, stroke_width=5.5).set_points_as_corners([p_tl, p_dent, p_br])
        d_dent = Dot(p_dent, radius=0.11, color=CORAL)
        lbl_dent = Text("Bị bỏ sót! (Vùng lõm)", font=SANS, font_size=19, color=CORAL).next_to(d_dent, UR, buff=0.14)
        self.play(FadeIn(nc_poly), Create(dent_seg), FadeIn(d_dent), FadeIn(lbl_dent), run_time=2.2)

        nc_tr = ValueTracker(0.15)

        def make_nc_skip():
            phi = nc_tr.get_value()
            lv = np.array([math.cos(phi), math.sin(phi), 0.0])
            tv = np.array([-math.sin(phi), math.cos(phi), 0.0])
            cand = [p_tl, p_dent, p_br]
            best = min(cand, key=lambda q: float(np.dot(lv[:2], q[:2])))
            ln = Line(best - tv * 2.1, best + tv * 2.1, color=GOLD, stroke_width=4.2)
            dot_b = Dot(best, radius=0.12, color=GOLD)
            txt = Text(
                f"λ = ({lv[0]:.2f}, {lv[1]:.2f}): Đường thẳng nhảy cóc qua vùng lõm!",
                font=SANS, font_size=19, color=CORAL,
            ).move_to([0, 2.95, 0])
            return VGroup(ln, dot_b, txt)

        nc_dyn = always_redraw(make_nc_skip)
        self.add(nc_dyn)
        self.play(nc_tr.animate.set_value(math.pi / 2.0 - 0.15), run_time=14.0, rate_func=smooth)
        self.play(nc_tr.animate.set_value(0.15), run_time=11.0, rate_func=smooth)
        self.play(nc_tr.animate.set_value(math.pi / 4.0), run_time=7.5, rate_func=smooth)
        self.wait(3.0)

        self.remove(nc_dyn)
        self.play(FadeOut(Group(cap3, card3, nc_poly, dent_seg, d_dent, lbl_dent)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~40s): Efficient Production Frontier (Biên sản xuất tối ưu)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Ứng dụng: Biên sản xuất hiệu quả & Đơn giá tài nguyên", color=MINT, size=22, y=4.05)
        card4 = badge_box([
            ("Bài toán sản xuất dùng 2 tài nguyên (x₁: lao động, x₂: điện năng):", GOLD, 20),
            ("• Tổng chi phí: λᵀx = λ₁x₁ + λ₂x₂ với đơn giá dương λ₁, λ₂ > 0.", CYAN, 20),
            ("• Đổi tỷ giá λ₁/λ₂ ⇒ điểm tối ưu trượt dọc Biên sản xuất hiệu quả!", MINT, 20),
            ("• Mọi điểm bên trong P đều lãng phí tài nguyên (không tối ưu Pareto).", WHITE, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        def pt_pr(x1, x2):
            return np.array([-2.2 + x1 * 0.94, -2.0 + x2 * 0.94, 0.0])

        ax_p1 = Arrow(pt_pr(0, 0), pt_pr(4.6, 0), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        ax_p2 = Arrow(pt_pr(0, 0), pt_pr(0, 4.4), buff=0, color=WHITE, stroke_opacity=0.45, stroke_width=2.0)
        l_p1 = Text("Lao động x₁", font=SANS, font_size=18, color=WHITE).next_to(ax_p1.get_end(), DOWN, buff=0.14)
        l_p2 = Text("Điện x₂", font=SANS, font_size=18, color=WHITE).next_to(ax_p2.get_end(), RIGHT, buff=0.10)

        xs_pr = np.linspace(0.55, 4.2, 60)
        k_pr = 2.2
        fr_pts = [pt_pr(x, k_pr / x) for x in xs_pr]
        p_reg = Polygon(*(fr_pts + [pt_pr(4.2, 4.2), pt_pr(0.55, 4.2)]),
                        color=MINT, fill_color=MINT, fill_opacity=0.18, stroke_width=0)
        fr_crv = VMobject(color=MINT, stroke_width=5.0).set_points_smoothly(fr_pts)
        lbl_p = Text("Tập sản xuất khả thi P", font=SANS, font_size=20, color=MINT).move_to(pt_pr(2.8, 3.1))
        self.play(Create(ax_p1), Create(ax_p2), FadeIn(l_p1), FadeIn(l_p2), FadeIn(p_reg), Create(fr_crv), FadeIn(lbl_p), run_time=2.2)

        r_tr = ValueTracker(0.25)

        def make_prod_opt():
            rv = r_tr.get_value()
            x1s = math.sqrt(k_pr / rv)
            x2s = math.sqrt(k_pr * rv)
            pos = pt_pr(x1s, x2s)
            dv = np.array([1.0, -rv, 0.0])
            dv = dv / (np.linalg.norm(dv) + 1e-9)
            ln = Line(pos - dv * 1.8, pos + dv * 1.8, color=GOLD, stroke_width=4.0)
            nv = np.array([rv, 1.0, 0.0])
            nv = nv / (np.linalg.norm(nv) + 1e-9)
            arr = Arrow(pos, pos + nv * 1.1, buff=0, color=PINK, stroke_width=4.5)
            d = Dot(pos, radius=0.11, color=WHITE)
            txt = Text(f"Tỷ giá λ₁/λ₂ = {rv:.2f}  ⇒  Tối ưu x* = ({x1s:.2f}, {x2s:.2f})",
                       font=SANS, font_size=19, color=GOLD).move_to([0, 2.95, 0])
            return VGroup(ln, arr, d, txt)

        pr_dyn = always_redraw(make_prod_opt)
        self.add(pr_dyn)
        self.play(r_tr.animate.set_value(3.8), run_time=14.0, rate_func=smooth)
        self.play(r_tr.animate.set_value(0.35), run_time=10.0, rate_func=smooth)
        self.play(r_tr.animate.set_value(1.0), run_time=7.5, rate_func=smooth)
        self.wait(3.0)

        self.remove(pr_dyn)
        self.play(FadeOut(Group(cap4, card4, ax_p1, ax_p2, l_p1, l_p2, p_reg, fr_crv, lbl_p)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~22s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt · Bất đẳng thức đối ngẫu & Vô hướng hóa", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Đối ngẫu: x ⪯_K y  ⇔  λᵀx ≤ λᵀy với mọi λ ⪰_K* 0.", CYAN, 21),
            ("2. Phần tử Tối tiểu: nghiệm duy nhất của min λᵀz với MỌI λ ≻_K* 0.", GOLD, 21),
            ("3. Phần tử Cực tiểu (Pareto): cực tiểu hóa λᵀz với MỘT λ ≻_K* 0.", MINT, 21),
            ("4. Chiều ngược chỉ đủ khi S lồi (tập không lồi có thể bị bỏ sót vùng lõm!).", CORAL, 20),
            ("• Bài học 02-06-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.7, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(18.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
