"""Manim 3D-neon reel (>= 3 min): Classic Convex Sets Gallery — Testing x=(0.5,0.5) in 4 Sets.
Lesson: 02-02 Some important examples (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-02 ───────────────────────────────────
X_PT = np.array([0.5, 0.5])
N2 = float(np.linalg.norm(X_PT, 2))        # sqrt(0.5) ~ 0.7071 < 1 (strictly inside B2)
N1 = float(np.linalg.norm(X_PT, 1))        # 1.0 (on boundary of B1)
SUM_X = float(np.sum(X_PT))                # 1.0 (on Delta_2)
HS_VAL = float(2.0 * X_PT[0] + X_PT[1])   # 1.5 > 1 (outside H^-)
assert abs(N2 - math.sqrt(0.5)) < 1e-9 and N2 < 1.0
assert abs(N1 - 1.0) < 1e-9
assert abs(SUM_X - 1.0) < 1e-9
assert abs(HS_VAL - 1.5) < 1e-9 and HS_VAL > 1.0



def stage_txt(s, col=GOLD, sz=19, y=2.85, max_w=5.25):
    t = Text(s, font=SANS, font_size=sz, color=col)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t.move_to([0, y, 0])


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


class OptCh02Examples(Scene):
    def construct(self):
        stars = make_starfield(90, seed=220)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · KHO TẬP LỒI KINH ĐIỂN", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bốn Họ Gạch Xây Tập Lồi", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Một điểm x · Bốn miền khả thi", size=40, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        O = np.array([0.0, 0.35, 0.0])
        sc = 1.65

        def pt(x, y):
            return O + np.array([x * sc, y * sc, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~54s): Fixed Point x = (0.5, 0.5) Tested Against 4 Classic Sets!
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · Đặt x = (0.5, 0.5)ᵀ vào 4 tập lồi mẫu", color=GOLD, size=23, y=4.05)
        card1 = badge_box([
            ("Cùng tọa độ x = (0.5, 0.5)ᵀ nhưng trạng thái khả thi thay đổi hẳn:", GOLD, 20),
            ("1. Hình cầu Euclid B₂:  ‖x‖₂ = √0.5 ≈ 0.707 < 1  → BÊN TRONG!", MINT, 20),
            ("2. Hình cầu ℓ₁ (B₁):  ‖x‖₁ = 1.0  → NGAY TRÊN BIÊN!", GOLD, 20),
            ("3. Đơn hình Δ₂ (thuộc ✓)   |   4. Nửa KG 2x₁+x₂ ≤ 1: 1.5 > 1 (NGOÀI ✗)", CORAL, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        ax_x = Arrow(pt(-1.45, 0), pt(1.5, 0), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        ax_y = Arrow(pt(0, -1.45), pt(0, 1.5), buff=0, color=WHITE, stroke_opacity=0.38, stroke_width=2.0)
        dx = Dot(pt(0.5, 0.5), radius=0.115, color=GOLD)
        rx = Circle(radius=0.22, color=GOLD, stroke_width=2.8).move_to(pt(0.5, 0.5))
        lx = Text("x = (0.5, 0.5)", font=SANS, font_size=19, color=GOLD).next_to(dx, UR, buff=0.14)
        self.play(Create(ax_x), Create(ax_y), FadeIn(dx), FadeIn(rx), FadeIn(lx), run_time=1.8)

        # Stage 1.1: Euclidean unit ball B2
        b2 = Circle(radius=1.0 * sc, color=MINT, fill_color=MINT, fill_opacity=0.20, stroke_width=3.8).move_to(O)
        t1 = Text("1. B₂ (‖x‖₂ ≤ 1):  0.707 < 1 ⇒ BÊN TRONG ✓", font=SANS, font_size=21, color=MINT).move_to([0, 2.85, 0])
        self.play(GrowFromCenter(b2), FadeIn(t1), run_time=2.2)
        self.play(rx.animate.scale(1.35), run_time=2.5, rate_func=there_and_back)
        self.wait(6.5)

        # Stage 1.2: Morph B2 -> L1 diamond B1
        b1 = Polygon(pt(1, 0), pt(0, 1), pt(-1, 0), pt(0, -1), color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=3.8)
        t2 = Text("2. B₁ (‖x‖₁ ≤ 1):  0.5 + 0.5 = 1 ⇒ TRÊN BIÊN!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.85, 0])
        self.play(Transform(b2, b1), ReplacementTransform(t1, t2), run_time=2.5)
        self.play(rx.animate.scale(1.4), run_time=2.5, rate_func=there_and_back)
        self.wait(6.5)

        # Stage 1.3: Morph into Probability Simplex Delta_2
        d2 = Line(pt(1, 0), pt(0, 1), color=CYAN, stroke_width=7.0)
        d2_ends = VGroup(Dot(pt(1, 0), radius=0.08, color=CYAN), Dot(pt(0, 1), radius=0.08, color=CYAN))
        t3 = Text("3. Đơn hình Δ₂ (x ≥ 0, x₁+x₂=1):  50%–50% ✓", font=SANS, font_size=21, color=CYAN).move_to([0, 2.85, 0])
        self.play(FadeOut(b2), Create(d2), FadeIn(d2_ends), ReplacementTransform(t2, t3), run_time=2.5)
        self.play(rx.animate.scale(1.35), run_time=2.5, rate_func=there_and_back)
        self.wait(6.5)

        # Stage 1.4: Halfspace H^- = {2x1 + x2 <= 1} -> x=(0.5,0.5) is OUTSIDE!
        hs_poly = Polygon(pt(-1.3, 1.4), pt(-0.2, 1.4), pt(1.2, -1.4), pt(-1.3, -1.4), fill_color=CORAL, fill_opacity=0.20, stroke_width=0)
        hs_line = Line(pt(-0.2, 1.4), pt(1.2, -1.4), color=CORAL, stroke_width=4.0)
        t4 = Text("4. H⁻ (2x₁+x₂ ≤ 1):  1.5 > 1 ⇒ NGOÀI MIỀN ✗", font=SANS, font_size=21, color=CORAL).move_to([0, 2.85, 0])
        self.play(FadeOut(d2), FadeOut(d2_ends), FadeIn(hs_poly), Create(hs_line), ReplacementTransform(t3, t4), run_time=2.5)
        self.play(rx.animate.set_color(CORAL).scale(1.45), run_time=2.5, rate_func=there_and_back)
        self.wait(8.5)

        self.play(FadeOut(Group(cap1, card1, ax_x, ax_y, dx, rx, lx, hs_poly, hs_line, t4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~38s): Linear Family (LP) — Halfspaces Carving a Polyhedron
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Nhóm 1 · Tuyến tính (LP): Siêu phẳng, Nửa không gian & Đa diện", color=CYAN, size=22, y=4.05)
        card2 = badge_box([
            ("Tập khả thi của mọi bài toán Quy hoạch tuyến tính (LP):", GOLD, 21),
            ("• Đa diện P = {x : Ax ⪯ b, Cx = d} = giao hữu hạn các nửa không gian.", CYAN, 20),
            ("• Đỉnh đa diện là nơi nghiệm tối ưu LP luôn xuất hiện!", MINT, 21),
            ("• Đơn hình Δₙ = {x ≥ 0 : 1ᵀx = 1} mô tả phân phối xác suất.", WHITE, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        # Animate 5 cutting lines carving a pentagon!
        pent_pts = [O + np.array([1.7 * math.cos(k * TAU / 5 + 0.3), 1.7 * math.sin(k * TAU / 5 + 0.3), 0.0]) for k in range(5)]
        cuts = VGroup()
        for k in range(5):
            a_p, b_p = pent_pts[k], pent_pts[(k + 1) % 5]
            d_u = (b_p - a_p) / np.linalg.norm(b_p - a_p)
            cuts.add(Line(a_p - d_u * 0.65, b_p + d_u * 0.65, color=SKY, stroke_width=2.6, stroke_opacity=0.65))
        pent = Polygon(*pent_pts, color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=4.0)
        verts = VGroup(*[Dot(p, radius=0.095, color=GOLD) for p in pent_pts])

        for c_ln in cuts:
            self.play(Create(c_ln), run_time=1.6)
        self.play(FadeIn(pent), FadeIn(verts), run_time=2.0)

        # Animated objective vector sweeping around the pentagon vertices!
        sw_lp = ValueTracker(0.0)

        def make_lp_opt():
            ang = sw_lp.get_value()
            c_dir = np.array([math.cos(ang), math.sin(ang), 0.0])
            # Best vertex maximizing c_dir . (p - O)
            scores = [float(np.dot(p - O, c_dir)) for p in pent_pts]
            best_i = int(np.argmax(scores))
            bp = pent_pts[best_i]
            arr = Arrow(O, O + c_dir * 1.1, buff=0, color=GOLD, stroke_width=4.5)
            halo = Circle(radius=0.22, color=MINT, stroke_width=3.5).move_to(bp)
            txt = stage_txt(f"Đỉnh tối ưu LP: v_{best_i+1}", col=MINT, sz=21, y=2.85)
            return VGroup(arr, halo, txt)

        lp_obj = always_redraw(make_lp_opt)
        self.add(lp_obj)
        self.play(sw_lp.animate.set_value(TAU), run_time=24.0, rate_func=linear)
        self.wait(4.5)

        self.remove(lp_obj)
        self.play(FadeOut(Group(cap2, card2, cuts, pent, verts)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~38s): Quadratic & Norm Family (QP / Ridge / Lasso)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Nhóm 2 · Chuẩn & Bậc hai: Hình cầu ℓₚ (Lasso/Ridge) & Ellipsoid", color=GOLD, size=22, y=4.05)
        card3 = badge_box([
            ("Hình cầu chuẩn  Bₚ = {x : ‖x‖ₚ ≤ 1}  luôn lồi với mọi p ≥ 1:", GOLD, 21),
            ("• p = 1 (Hình thoi): góc nhọn tạo nghiệm thưa (Lasso).", MINT, 21),
            ("• p = 2 (Hình tròn): trơn đều mọi hướng (Ridge / Euclid).", CYAN, 21),
            ("• p → ∞ (Hình vuông): giới hạn biên độ từng tọa độ |xᵢ| ≤ 1.", LAVENDER, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        p_tr = ValueTracker(1.0)
        ths = np.linspace(0, TAU, 120)

        def make_p_ball():
            pv = p_tr.get_value()
            r_vals = (np.abs(np.cos(ths)) ** pv + np.abs(np.sin(ths)) ** pv) ** (-1.0 / pv)
            pts_b = [O + np.array([r * math.cos(t) * 1.75, r * math.sin(t) * 1.75, 0.0]) for r, t in zip(r_vals, ths)]
            col = MINT if pv < 1.3 else (CYAN if pv < 2.8 else LAVENDER)
            poly = Polygon(*pts_b, color=col, fill_color=col, fill_opacity=0.22, stroke_width=4.0)
            p_str = "∞" if pv > 12.0 else f"{pv:.2f}"
            lbl = Text(f"Hình cầu chuẩn ℓ_p  (p = {p_str})", font=SANS, font_size=22, color=col).move_to([0, 2.85, 0])
            return VGroup(poly, lbl)

        pb_obj = always_redraw(make_p_ball)
        self.add(pb_obj)
        self.wait(3.5)
        self.play(p_tr.animate.set_value(2.0), run_time=10.0, rate_func=smooth)
        self.wait(3.5)
        self.play(p_tr.animate.set_value(16.0), run_time=9.0, rate_func=smooth)
        self.wait(3.5)
        self.play(p_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(1.5)

        self.remove(pb_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~30s): Conic Hierarchy LP ⊂ SOCP ⊂ SDP (3D Rotating Cone)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Nhóm 3 · Phân cấp Tối ưu hóa Nón: LP ⊂ SOCP ⊂ SDP", color=PINK, size=23, y=4.05)
        card4 = badge_box([
            ("Mở rộng dần từ vector không âm lên nón bậc hai và ma trận PSD:", GOLD, 20),
            ("• LP:  x ∈ ℝ₊ⁿ   (nón góc phần tư dương).", CYAN, 21),
            ("• SOCP:  (x, t) ∈ Qⁿ⁺¹  với ‖x‖₂ ≤ t  (nón bậc hai).", LAVENDER, 21),
            ("• SDP:  X ∈ S₊ⁿ  với X ⪰ 0  (nón ma trận bán xác định dương).", PINK, 21),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        # Nested growing concentric rings symbolizing LP ⊂ SOCP ⊂ SDP + rotating 3D cone
        c_sdp = Circle(radius=2.15, color=PINK, fill_color=PINK, fill_opacity=0.14, stroke_width=3.2).move_to(O)
        c_socp = Circle(radius=1.45, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.18, stroke_width=3.2).move_to(O)
        c_lp = Circle(radius=0.78, color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=3.2).move_to(O)
        l_lp = Text("LP (ℝ₊ⁿ)", font=SANS, font_size=19, color=WHITE).move_to(O)
        l_socp = Text("SOCP (‖x‖₂ ≤ t)", font=SANS, font_size=19, color=LAVENDER).move_to(O + UP * 1.12)
        l_sdp = Text("SDP (X ∈ S₊ⁿ)", font=SANS, font_size=20, color=PINK).move_to(O + UP * 1.80)
        self.play(GrowFromCenter(c_lp), FadeIn(l_lp), run_time=2.5)
        self.play(GrowFromCenter(c_socp), FadeIn(l_socp), run_time=2.5)
        self.play(GrowFromCenter(c_sdp), FadeIn(l_sdp), run_time=2.5)

        orb = ValueTracker(0.0)

        def make_orbiters():
            a = orb.get_value()
            d1 = Dot(O + np.array([0.78 * math.cos(a), 0.78 * math.sin(a), 0]), radius=0.08, color=CYAN)
            d2 = Dot(O + np.array([1.45 * math.cos(-a * 0.7), 1.45 * math.sin(-a * 0.7), 0]), radius=0.09, color=LAVENDER)
            d3 = Dot(O + np.array([2.15 * math.cos(a * 0.5), 2.15 * math.sin(a * 0.5), 0]), radius=0.10, color=PINK)
            return VGroup(d1, d2, d3)

        orb_obj = always_redraw(make_orbiters)
        self.add(orb_obj)
        self.play(orb.animate.set_value(3.0 * TAU), run_time=23.0, rate_func=linear)
        self.wait(2.5)
        self.remove(orb_obj)
        self.play(FadeOut(Group(cap4, card4, c_sdp, c_socp, c_lp, l_lp, l_socp, l_sdp)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bộ sưu tập Tập Lồi Kinh Điển", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("1. Tuyến tính (LP):  Siêu phẳng, Nửa không gian, Đa diện, Đơn hình.", CYAN, 21),
            ("2. Bậc hai & Chuẩn (QP):  Hình cầu Euclid, ℓ₁/ℓ∞, Ellipsoid.", GOLD, 21),
            ("3. Hình nón (Conic):  ℝ₊ⁿ (LP) ⊂ Nón chuẩn (SOCP) ⊂ S₊ⁿ (SDP).", PINK, 21),
            ("4. Nhận diện đúng khối gạch giúp chọn ngay bộ giải tối ưu nhất!", MINT, 21),
            ("• Bài học 02-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
