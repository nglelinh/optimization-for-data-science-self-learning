"""Manim 3D-neon reel (>= 3 min): Chapter 02 Overview — Convex Sets, L-shape Counterexample & Epigraph.
Lesson: 02 Convex Sets (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 02_Convex_sets.md ─────────────────────
# Unit square C = [0, 1]^2 (convex) vs L-shape S = [0, 2]^2 \ (1, 2]^2 (non-convex)
X_L = np.array([0.5, 1.8])
Y_L = np.array([1.8, 0.5])
Z_L = 0.5 * X_L + 0.5 * Y_L
assert np.allclose(Z_L, np.array([1.15, 1.15]))
assert Z_L[0] > 1.0 and Z_L[1] > 1.0  # lies in missing corner (1, 2]^2 -> outside S!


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


class OptCh02Overview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=200)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · TẬP LỒI TRONG TỐI ƯU HÓA", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tập Lồi & Hình Học Không Gian", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Toàn cảnh Chương 02", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Line-of-Sight Room — Square C=[0,1]² vs L-shape S
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Trực giác căn phòng: Đường thẳng nối x, y có chạm tường?", color=SKY, size=24, y=4.05)
        card1 = badge_box([
            ("Ví dụ bài học: Hình vuông C = [0, 1]² vs Hình chữ L  S", GOLD, 22),
            ("• Trái (C = [0,1]²): mọi đoạn nối x, y đều nằm trọn trong C → LỒI!", MINT, 21),
            ("• Phải (S = [0,2]² \\ (1,2]²): x = (0.5, 1.8), y = (1.8, 0.5) ∈ S", WHITE, 20),
            ("• Trung điểm z = (1.15, 1.15) rơi vào góc khuyết → KHÔNG LỒI!", CORAL, 21),
        ], y=-4.85, h=2.65, accent=GOLD)

        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        # Left room: C = [0, 1]^2 mapped to [-2.55, -0.35] x [-0.85, 1.35]
        l_orig = np.array([-2.55, -0.85, 0.0])
        l_sc = 2.2
        sq_pts = [l_orig, l_orig + RIGHT * l_sc, l_orig + RIGHT * l_sc + UP * l_sc, l_orig + UP * l_sc]
        sq_poly = Polygon(*sq_pts, color=MINT, fill_color=MINT, fill_opacity=0.18, stroke_width=3.2)
        sq_lbl = Text("C = [0, 1]² (Lồi)", font=SANS, font_size=17, color=MINT).move_to([-1.45, 2.05, 0])

        # Right room: S = [0, 2]^2 \ (1, 2]^2 mapped to [0.35, 2.55] x [-0.85, 1.35]
        r_orig = np.array([0.35, -0.85, 0.0])
        r_sc = 1.1
        l_pts = [
            r_orig + np.array([0, 0, 0]) * r_sc,
            r_orig + np.array([2, 0, 0]) * r_sc,
            r_orig + np.array([2, 1, 0]) * r_sc,
            r_orig + np.array([1, 1, 0]) * r_sc,
            r_orig + np.array([1, 2, 0]) * r_sc,
            r_orig + np.array([0, 2, 0]) * r_sc,
        ]
        l_poly = Polygon(*l_pts, color=CORAL, fill_color=CORAL, fill_opacity=0.18, stroke_width=3.2)
        miss_box = DashedVMobject(
            Square(side_length=1.0 * r_sc, color=PINK, stroke_width=2.0, stroke_opacity=0.65).move_to(r_orig + np.array([1.5, 1.5, 0]) * r_sc),
            num_dashes=16,
        )
        l_lbl = Text("Hình chữ L: S (Không lồi)", font=SANS, font_size=16, color=CORAL).move_to([1.45, 2.05, 0])

        self.play(Create(sq_poly), FadeIn(sq_lbl), Create(l_poly), Create(miss_box), FadeIn(l_lbl), run_time=2.2)

        # Sweep pairs inside C continuously (fixed child structure in always_redraw!)
        t_sw = ValueTracker(0.0)

        def make_sight_sweep():
            t = t_sw.get_value()
            # Left: two points orbiting inside [0.12, 0.88]^2
            p1 = l_orig + np.array([0.5 + 0.36 * math.cos(t), 0.5 + 0.36 * math.sin(t * 1.3), 0.0]) * l_sc
            p2 = l_orig + np.array([0.5 - 0.36 * math.sin(t * 0.9), 0.5 - 0.36 * math.cos(t * 1.1), 0.0]) * l_sc
            pm = 0.5 * (p1 + p2)
            seg_l = Line(p1, p2, color=MINT, stroke_width=4.0)
            d1 = Dot(p1, radius=0.075, color=WHITE)
            d2 = Dot(p2, radius=0.075, color=WHITE)
            dm = Dot(pm, radius=0.07, color=GOLD)

            # Right: move from safe pair to exact counterexample (0.5, 1.8) and (1.8, 0.5)
            u = min(1.0, max(0.0, t / (2.0 * math.pi)))
            rx = np.array([0.5, 0.4 + 1.4 * u])
            ry = np.array([0.4 + 1.4 * u, 0.5])
            rz = 0.5 * (rx + ry)
            outside = (rz[0] > 1.0) and (rz[1] > 1.0)
            col_r = CORAL if outside else SKY
            rp1 = r_orig + np.array([rx[0], rx[1], 0.0]) * r_sc
            rp2 = r_orig + np.array([ry[0], ry[1], 0.0]) * r_sc
            rpm = r_orig + np.array([rz[0], rz[1], 0.0]) * r_sc
            seg_r = Line(rp1, rp2, color=col_r, stroke_width=4.0)
            rd1 = Dot(rp1, radius=0.075, color=WHITE)
            rd2 = Dot(rp2, radius=0.075, color=WHITE)
            rdm = Dot(rpm, radius=0.085, color=CORAL if outside else GOLD)
            status = f"z = ({rz[0]:.2f}, {rz[1]:.2f}) ∉ S!" if outside else f"z = ({rz[0]:.2f}, {rz[1]:.2f}) ∈ S"
            st_txt = Text(status, font=SANS, font_size=16, color=col_r).move_to([1.45, -1.55, 0])
            ok_txt = Text("Mọi đoạn đều ∈ C", font=SANS, font_size=16, color=MINT).move_to([-1.45, -1.55, 0])
            return VGroup(seg_l, d1, d2, dm, seg_r, rd1, rd2, rdm, st_txt, ok_txt)

        sw_obj = always_redraw(make_sight_sweep)
        self.add(sw_obj)
        self.play(t_sw.animate.set_value(2.0 * math.pi), run_time=14.0, rate_func=linear)
        self.wait(4.0)
        # Highlight exact counterexample callout
        ex_lbl = Text("x=(0.5,1.8), y=(1.8,0.5) ⇒ z=(1.15,1.15) ∉ S", font=SANS, font_size=18, color=GOLD).scale_to_fit_width(5.2).move_to([0, 2.85, 0])
        self.play(FadeIn(ex_lbl), run_time=1.0)
        self.play(t_sw.animate.set_value(4.0 * math.pi), run_time=14.0, rate_func=linear)
        self.wait(4.5)

        self.remove(sw_obj)
        self.play(FadeOut(Group(cap1, card1, sq_poly, sq_lbl, l_poly, miss_box, l_lbl, ex_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Branch 1 & 2 — Weight Hierarchy & Classic Gallery
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Nhánh 1 & 2 · Phân cấp trọng số θᵢ & Kho tập lồi kinh điển", color=CYAN, size=24, y=4.05)
        card2 = badge_box([
            ("Từ một công thức  θ₁x₁ + θ₂x₂  sinh ra 3 họ hình học:", GOLD, 22),
            ("• Đường thẳng (Tập Affine):  θ₁ + θ₂ = 1  (θᵢ tự do)", SKY, 21),
            ("• Đoạn thẳng (Tập Lồi):  θ₁ + θ₂ = 1,  θᵢ ≥ 0", MINT, 21),
            ("• Chùm tia (Hình Nón Lồi):  θ₁, θ₂ ≥ 0  (không cần tổng = 1)", LAVENDER, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        # Continuous morphing showcase inside stage: Line -> Segment -> Cone -> Polytope -> Ellipsoid -> PSD Cone
        c0 = np.array([0.0, 0.35, 0.0])
        pA = c0 + np.array([-1.2, 0.4, 0.0])
        pB = c0 + np.array([1.2, -0.4, 0.0])
        # Phase tracker 0 -> 3
        ph = ValueTracker(0.0)

        def make_hierarchy():
            v = ph.get_value()
            # Interpolate line half-extension from 2.4 -> 1.0 -> cone rays
            if v < 1.0:
                ext = 2.5 - 1.5 * v
                s = Line(c0 + np.array([-ext, ext / 3.0, 0]), c0 + np.array([ext, -ext / 3.0, 0]), color=SKY, stroke_width=5.0)
                cone_f = Polygon(c0, c0 + RIGHT * 0.01, c0 + UP * 0.01, fill_color=LAVENDER, fill_opacity=0.0, stroke_width=0)
                lbl = "Tập Affine: đường thẳng vô hạn (θ ∈ ℝ)" if v < 0.5 else "Thu hẹp dần về đoạn thẳng..."
                col = SKY
            elif v < 2.0:
                u = v - 1.0
                s = Line(pA, pB, color=MINT, stroke_width=6.0)
                cone_f = Polygon(c0, c0 + RIGHT * 0.01, c0 + UP * 0.01, fill_color=LAVENDER, fill_opacity=0.0, stroke_width=0)
                lbl = "Tập Lồi: chỉ giữ đoạn thẳng (0 ≤ θ ≤ 1)"
                col = MINT
            else:
                u = min(1.0, v - 2.0)
                s = Line(pA, pB, color=MINT, stroke_width=3.5, stroke_opacity=0.45)
                orig_c = c0 + np.array([-1.6, -1.5, 0.0])
                r1 = orig_c + np.array([3.6 * u, 1.1 * u, 0.0])
                r2 = orig_c + np.array([1.4 * u, 3.3 * u, 0.0])
                cone_f = Polygon(orig_c, r1, r2, fill_color=LAVENDER, fill_opacity=0.28 * u, stroke_color=LAVENDER, stroke_width=3.2)
                lbl = "Hình Nón Lồi: chùm tia từ gốc (θ₁, θ₂ ≥ 0)"
                col = LAVENDER
            dA = Dot(pA, radius=0.09, color=GOLD)
            dB = Dot(pB, radius=0.09, color=GOLD)
            txt = Text(lbl, font=SANS, font_size=18, color=col)
            if txt.width > 5.2: txt.scale_to_fit_width(5.2)
            txt.move_to([0, 2.85, 0])
            return VGroup(cone_f, s, dA, dB, txt)

        hier_obj = always_redraw(make_hierarchy)
        self.add(hier_obj)
        self.wait(2.5)
        self.play(ph.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(3.0)
        self.play(ph.animate.set_value(2.0), run_time=5.0, rate_func=smooth)
        self.wait(3.0)
        self.play(ph.animate.set_value(3.0), run_time=6.0, rate_func=smooth)
        self.wait(3.5)
        self.remove(hier_obj)

        # Quick animated trio of classic sets: Polytope (LP) | Ellipsoid (QP/SOCP) | Norm Cone (SDP/SOCP)
        g_lp = VGroup(
            RegularPolygon(5, radius=0.72, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.0).move_to([-1.8, 0.45, 0]),
            Text("Đa diện (LP)", font=SANS, font_size=19, color=CYAN).move_to([-1.8, -0.65, 0]),
        )
        g_qp = VGroup(
            Ellipse(width=1.55, height=0.95, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=3.0).rotate(0.4).move_to([0.0, 0.45, 0]),
            Text("Ellipsoid (QP)", font=SANS, font_size=19, color=GOLD).move_to([0.0, -0.65, 0]),
        )
        g_sdp = VGroup(
            Polygon([1.8, -0.25, 0], [1.15, 1.15, 0], [2.45, 1.15, 0], color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3.0),
            Ellipse(width=1.30, height=0.34, color=PINK, stroke_width=2.6).move_to([1.8, 1.15, 0]),
            Text("Nón S₊ⁿ (SDP)", font=SANS, font_size=19, color=PINK).move_to([1.8, -0.65, 0]),
        )
        self.play(FadeIn(g_lp, shift=UP * 0.3), FadeIn(g_qp, shift=UP * 0.3), FadeIn(g_sdp, shift=UP * 0.3), run_time=2.0)
        self.play(
            Rotate(g_lp[0], angle=TAU / 5, run_time=6.0, rate_func=smooth),
            Rotate(g_qp[0], angle=PI, run_time=6.0, rate_func=smooth),
            g_sdp.animate.scale(1.06),
        )
        self.wait(3.0)
        self.play(FadeOut(Group(cap2, card2, g_lp, g_qp, g_sdp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Epigraph — Why Convex Sets Define Convex Functions
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Mối liên kết vàng · Epigraph (Trên đồ thị) của hàm số", color=GOLD, size=24, y=4.05)
        card3 = badge_box([
            ("Hàm f lồi  ⇔  tập trên đồ thị  epi(f) = {(x, t) : t ≥ f(x)}  là TẬP LỒI!", GOLD, 21),
            ("• Trái (Parabol f(x) = x²): mọi dây cung nằm gọn trong vùng epi(f).", MINT, 21),
            ("• Phải (Hàm hai đáy): dây cung cắt xuyên ra ngoài vùng epi(g)!", CORAL, 21),
            ("• Nhờ đó, bài toán kiểm tra hàm lồi quy về hình học tập lồi!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        xs = np.linspace(-1.15, 1.15, 50)
        # Left: f(x) = 1.1 * x^2
        lc_o = np.array([-1.45, -0.75, 0.0])
        l_curve_pts = [lc_o + np.array([x, 1.25 * x * x, 0.0]) for x in xs]
        l_epi_pts = [lc_o + np.array([-1.15, 2.15, 0.0])] + l_curve_pts + [lc_o + np.array([1.15, 2.15, 0.0])]
        l_epi = Polygon(*l_epi_pts, fill_color=MINT, fill_opacity=0.22, stroke_width=0)
        l_crv = VMobject(color=MINT, stroke_width=4.0).set_points_smoothly(l_curve_pts)
        l_t = Text("epi(f) LỒI", font=SANS, font_size=21, color=MINT).move_to([-1.45, 2.05, 0])

        # Right: double-well g(x) = 1.15 * x^4 - 1.35 * x^2 + 0.55
        rc_o = np.array([1.45, -0.75, 0.0])
        r_curve_pts = [rc_o + np.array([x, 1.15 * (x ** 4) - 1.35 * (x ** 2) + 0.55, 0.0]) for x in xs]
        r_epi_pts = [rc_o + np.array([-1.15, 2.15, 0.0])] + r_curve_pts + [rc_o + np.array([1.15, 2.15, 0.0])]
        r_epi = Polygon(*r_epi_pts, fill_color=CORAL, fill_opacity=0.22, stroke_width=0)
        r_crv = VMobject(color=CORAL, stroke_width=4.0).set_points_smoothly(r_curve_pts)
        r_t = Text("epi(g) KHÔNG LỒI", font=SANS, font_size=21, color=CORAL).move_to([1.45, 2.05, 0])

        self.play(FadeIn(l_epi), Create(l_crv), FadeIn(l_t), FadeIn(r_epi), Create(r_crv), FadeIn(r_t), run_time=2.5)

        ch_tr = ValueTracker(0.2)

        def make_chords():
            s = ch_tr.get_value()
            x1 = -0.95 * math.cos(s)
            x2 = 0.95 * math.cos(s * 0.7 + 0.4)
            if abs(x2 - x1) < 0.4:
                x2 = -x1
            # Left chord
            lp1 = lc_o + np.array([x1, 1.25 * x1 * x1 + 0.15, 0.0])
            lp2 = lc_o + np.array([x2, 1.25 * x2 * x2 + 0.15, 0.0])
            l_ch = Line(lp1, lp2, color=GOLD, stroke_width=4.0)
            ld1, ld2 = Dot(lp1, radius=0.07, color=WHITE), Dot(lp2, radius=0.07, color=WHITE)

            # Right chord fixed across the hump (-0.85 to +0.85), sliding vertically down
            rx1, rx2 = -0.82, 0.82
            ry = 1.15 * (rx1 ** 4) - 1.35 * (rx1 ** 2) + 0.55 + 0.05 + 0.55 * (1.0 - math.sin(s * 0.5) ** 2)
            rp1 = rc_o + np.array([rx1, ry, 0.0])
            rp2 = rc_o + np.array([rx2, ry, 0.0])
            dip = ry < 0.55
            r_ch = Line(rp1, rp2, color=PINK if dip else SKY, stroke_width=4.5)
            rd1, rd2 = Dot(rp1, radius=0.07, color=WHITE), Dot(rp2, radius=0.07, color=WHITE)
            rm = Dot(0.5 * (rp1 + rp2), radius=0.085, color=CORAL if dip else GOLD)
            note = Text("Dây cung rơi ngoài epi(g)!" if dip else "Đang hạ dây cung...", font=SANS, font_size=16, color=PINK if dip else SKY).move_to([1.45, -1.55, 0])
            return VGroup(l_ch, ld1, ld2, r_ch, rd1, rd2, rm, note)

        ch_obj = always_redraw(make_chords)
        self.add(ch_obj)
        self.play(ch_tr.animate.set_value(3.2 * math.pi), run_time=26.0, rate_func=linear)
        self.wait(10.0)

        self.remove(ch_obj)
        self.play(FadeOut(Group(cap3, card3, l_epi, l_crv, l_t, r_epi, r_crv, r_t)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Branch 3 & 4 — Operations & Separating Hyperplane Preview
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Nhánh 3 & 4 · Bảo toàn tính lồi & Siêu phẳng phân tách", color=MINT, size=24, y=4.05)
        card4 = badge_box([
            ("Hai công cụ mạnh nhất ở nửa sau Chương 02:", GOLD, 22),
            ("• Giao của các tập lồi LUÔN lồi (tạo nên miền khả thi phức tạp).", CYAN, 21),
            ("• Ảnh affine Ax + b luôn giữ nguyên tính lồi.", MINT, 21),
            ("• Hai tập lồi rời nhau luôn tách được bằng siêu phẳng aᵀx = b!", PINK, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        # Two disks moving together (intersection glow) then separating (separating hyperplane appears!)
        sep_tr = ValueTracker(0.0)

        def make_ops_sep():
            s = sep_tr.get_value()  # 0..1 overlapping, 1..2 separating
            dx = 0.65 + 1.15 * s
            cL = Circle(radius=1.15, color=CYAN, fill_color=CYAN, fill_opacity=0.20, stroke_width=3.2).move_to([-dx, 0.35, 0])
            cR = Circle(radius=1.15, color=GOLD, fill_color=GOLD, fill_opacity=0.20, stroke_width=3.2).move_to([dx, 0.35, 0])
            disjoint = dx > 1.22
            sep_line = Line([0, -1.75, 0], [0, 2.45, 0], color=PINK, stroke_width=4.5, stroke_opacity=1.0 if disjoint else 0.0)
            msg = "Rời nhau ⇒ Tồn tại siêu phẳng phân tách aᵀx = b!" if disjoint else "Giao hai tập lồi C₁ ∩ C₂ luôn LỒI!"
            col = PINK if disjoint else MINT
            txt = Text(msg, font=SANS, font_size=18, color=col)
            if txt.width > 5.2: txt.scale_to_fit_width(5.2)
            txt.move_to([0, 2.85, 0])
            return VGroup(cL, cR, sep_line, txt)

        ops_obj = always_redraw(make_ops_sep)
        self.add(ops_obj)
        self.wait(2.5)
        self.play(sep_tr.animate.set_value(0.2), run_time=5.0, rate_func=smooth)
        self.wait(4.0)
        self.play(sep_tr.animate.set_value(0.85), run_time=8.0, rate_func=smooth)
        self.wait(6.0)
        self.play(sep_tr.animate.set_value(0.0), run_time=5.0, rate_func=smooth)
        self.wait(1.0)

        self.remove(ops_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis & Formal Definition
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Chương 02: Tập Lồi", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Định nghĩa:  C lồi ⇔ ∀x, y ∈ C, θ ∈ [0,1]:  θx + (1−θ)y ∈ C.", GOLD, 21),
            ("2. Chỉ cần 1 đoạn cắt ra ngoài (như hình chữ L) ⇒ KHÔNG lồi.", CORAL, 21),
            ("3. Bốn nhánh: Phân cấp tổ hợp · Tập kinh điển · Bảo toàn · Phân tách.", CYAN, 20),
            ("4. Epigraph epi(f) nối trực tiếp hình học tập lồi với hàm lồi.", MINT, 21),
            ("• Bài học 02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
