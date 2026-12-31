"""Manim 3D-neon reel (>= 3 min): Power Cones — Second-Order Cone, Normal Cone & PSD Cone S₊².
Lesson: 02-02-02 Convex cone examples (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage, rot_matrix,
)

# ── Verified mathematics from lesson 02-02-02 ────────────────────────────────
A_PSD = np.array([[4.0, 2.0], [2.0, 1.0]])
B_PSD = np.array([[1.0, 0.0], [0.0, 4.0]])
C_PSD = A_PSD + B_PSD  # [[5, 2], [2, 5]]
EIG_A = np.sort(np.linalg.eigvalsh(A_PSD))  # [0, 5] -> on boundary of S_+^2
EIG_B = np.sort(np.linalg.eigvalsh(B_PSD))  # [1, 4] -> strictly inside S_+^2
EIG_C = np.sort(np.linalg.eigvalsh(C_PSD))  # [3, 7] -> strictly inside S_+^2
assert np.allclose(EIG_A, [0.0, 5.0]) and abs(np.linalg.det(A_PSD)) < 1e-9
assert np.allclose(EIG_B, [1.0, 4.0])
assert np.allclose(EIG_C, [3.0, 7.0]) and abs(np.linalg.det(C_PSD) - 21.0) < 1e-9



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


class OptConeExamples(Scene):
    def construct(self):
        stars = make_starfield(90, seed=222)
        self.add(stars)

        tag = Text("CHƯƠNG 02 · VÍ DỤ VỀ HÌNH NÓN LỒI", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bộ Ba Hình Nón Quyền Lực", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Nón Chuẩn · Nón Pháp Tuyến · Nón S₊ⁿ", size=36, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~42s): Second-Order Cone (Ice-Cream Cone) {(x, t) : ‖x‖₂ ≤ t}
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Phần 1 · Hình nón chuẩn / Nón bậc hai (SOC): ‖x‖₂ ≤ t", color=CYAN, size=23, y=4.05)
        card1 = badge_box([
            ("Nón kem (Ice-Cream Cone)  Qⁿ⁺¹ = {(x, t) ∈ ℝⁿ⁺¹ : ‖x‖₂ ≤ t}:", GOLD, 20),
            ("• Ở mỗi độ cao t ≥ 0, mặt cắt ngang là hình cầu Euclid bán kính t!", CYAN, 20),
            ("• Dùng mô tả ràng buộc phương sai rủi ro & tối ưu bền vững (SOCP).", MINT, 20),
            ("• Mọi tia từ đỉnh (0, 0) lên trên đều nằm trọn trong hình nón!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), FadeIn(card1), run_time=2.0)

        az1 = ValueTracker(0.0)
        h_tr = ValueTracker(0.25)
        ths = np.linspace(0, TAU, 56)

        def make_soc():
            R = rot_matrix(0.42, az1.get_value())
            hv = h_tr.get_value()  # 0.25..2.1

            def pr(v):
                rv = R @ v
                return np.array([rv[0] * 0.96, 0.35 + rv[1] * 0.96, 0.0])

            # Base wireframe rings at t = 0.7, 1.4, 2.1
            rings = []
            for tv, col in [(0.7, SKY), (1.4, CYAN), (2.1, LAVENDER)]:
                pts = [pr(np.array([tv * 0.72 * math.cos(a), tv * 0.72 * math.sin(a), tv - 1.1])) for a in ths]
                rings.append(VMobject(color=col, stroke_width=2.6, stroke_opacity=0.65).set_points_smoothly(pts))
            # Live rising slicing disk at height hv
            s_pts = [pr(np.array([hv * 0.72 * math.cos(a), hv * 0.72 * math.sin(a), hv - 1.1])) for a in ths]
            slice_disk = Polygon(*s_pts, color=GOLD, fill_color=GOLD, fill_opacity=0.28, stroke_width=4.0)
            apex = pr(np.array([0.0, 0.0, -1.1]))
            gens = [Line(apex, pr(np.array([2.1 * 0.72 * math.cos(k * PI / 3), 2.1 * 0.72 * math.sin(k * PI / 3), 1.0])), color=CYAN, stroke_opacity=0.45, stroke_width=2.0) for k in range(6)]
            lbl = stage_txt(f"Mặt cắt t = {hv:.2f}:  hình cầu ‖x‖₂ ≤ {hv:.2f}", col=GOLD, sz=21, y=2.85)
            return VGroup(*rings, *gens, slice_disk, Dot(apex, radius=0.09, color=WHITE), lbl)

        soc_obj = always_redraw(make_soc)
        self.add(soc_obj)
        self.play(az1.animate.set_value(PI), h_tr.animate.set_value(2.1), run_time=16.0, rate_func=smooth)
        self.play(az1.animate.set_value(2.2 * PI), h_tr.animate.set_value(0.5), run_time=12.0, rate_func=smooth)
        self.play(az1.animate.set_value(3.0 * PI), h_tr.animate.set_value(1.7), run_time=8.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(soc_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Normal Cone N_C(x) — Interior vs Edge vs Sharp Vertex!
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 2 · Hình nón pháp tuyến N_C(x) = {g : gᵀ(y − x) ≤ 0 ∀y ∈ C}", color=MINT, size=21, y=4.05)
        card2 = badge_box([
            ("Hình dạng N_C(x) thay đổi ngoạn mục theo vị trí điểm x ∈ C:", GOLD, 21),
            ("• Phần trong:  N_C(x) = {0}  (chỉ có vector không).", SKY, 21),
            ("• Biên trơn (cạnh):  1 tia pháp tuyến ngoài duy nhất!", MINT, 21),
            ("• Đỉnh nhọn:  cả hình quạt rộng! Tối ưu ⇔ −∇f(x*) ∈ N_C(x*).", PINK, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.5)

        # Draw a convex square C centered at [-0.3, 0.1] with side 2.2
        sq_c = Square(side_length=2.2, color=CYAN, fill_color=CYAN, fill_opacity=0.20, stroke_width=3.8).move_to([-0.3, 0.1, 0])
        c_lbl = Text("Tập lồi C", font=SANS, font_size=21, color=CYAN).move_to([-0.3, 0.1, 0])
        self.play(Create(sq_c), FadeIn(c_lbl), run_time=1.8)

        # Phase 0..1: interior -> edge -> top-right vertex (fan opens!)
        nc_tr = ValueTracker(0.0)

        def make_normal_cone():
            s = nc_tr.get_value()  # 0: interior (-0.3,0.1), 1: right edge (0.8, 0.1), 2: top-right corner (0.8, 1.2)
            if s <= 1.0:
                px = -0.3 + 1.1 * s
                py = 0.1
                fan_op = 0.0
                ray_len = 0.05 if s < 0.92 else 1.45
                ang_span = 0.0
                msg = "1. Điểm trong: N_C(x) = {0}" if s < 0.92 else "2. Điểm biên trơn: 1 tia pháp tuyến duy nhất!"
                col = SKY if s < 0.92 else MINT
            else:
                u = min(1.0, s - 1.0)
                px = 0.8
                py = 0.1 + 1.1 * u
                at_corner = u > 0.92
                fan_op = 0.28 if at_corner else 0.0
                ray_len = 1.45
                ang_span = (PI / 2.0) if at_corner else 0.0
                msg = "3. Đỉnh nhọn: N_C(x) mở thành HÌNH QUẠT 90°! (−∇f ∈ N_C)" if at_corner else "Di chuyển dọc biên tới đỉnh nhọn..."
                col = PINK if at_corner else MINT
            p = np.array([px, py, 0.0])
            # Fixed child count: fan polygon + 2 boundary rays + middle ray + dot + label
            fan_poly = Polygon(p, p + RIGHT * 1.45, p + np.array([1.45, 1.45, 0.0]), p + UP * 1.45, fill_color=PINK, fill_opacity=fan_op, stroke_width=0)
            r1 = Arrow(p, p + RIGHT * ray_len, buff=0, color=col, stroke_width=4.5)
            r2 = Arrow(p, p + (UP * ray_len if ang_span > 0.1 else RIGHT * ray_len), buff=0, color=col, stroke_width=4.5)
            r3 = Arrow(p, p + (np.array([1.05, 1.05, 0.0]) if ang_span > 0.1 else RIGHT * ray_len), buff=0, color=GOLD, stroke_width=4.0)
            dot = Dot(p, radius=0.11, color=WHITE)
            txt = stage_txt(msg, col=col, sz=19, y=2.85)
            return VGroup(fan_poly, r1, r2, r3, dot, txt)

        nc_obj = always_redraw(make_normal_cone)
        self.add(nc_obj)
        self.wait(4.0)
        self.play(nc_tr.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        self.wait(7.0)
        self.play(nc_tr.animate.set_value(2.0), run_time=9.0, rate_func=smooth)
        self.wait(9.5)

        self.remove(nc_obj)
        self.play(FadeOut(Group(cap2, card2, sq_c, c_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~48s): Positive Semidefinite Cone S₊² — Worked Example A + B = C!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 3 · Nón PSD S₊² (xz ≥ y²) & Ví dụ A + B = C", color=PINK, size=23, y=4.05)
        card3 = badge_box([
            ("X = [[x, y], [y, z]] ∈ S₊²  ⇔  x ≥ 0, z ≥ 0, xz ≥ y² (mọi λᵢ ≥ 0):", GOLD, 20),
            ("• A = [[4,2],[2,1]]:  λ = {5, 0}, det = 0  →  TRÊN BIÊN S₊²!", CORAL, 20),
            ("• B = [[1,0],[0,4]]:  λ = {1, 4} > 0  →  BÊN TRONG S₊²!", CYAN, 20),
            ("• C = A + B = [[5,2],[2,5]]:  tr=10, det=21 ⇒ λ = {7, 3} > 0 (TRONG S₊² ✓)", MINT, 19),
        ], y=-4.85, h=2.65, accent=PINK)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.5)

        # In (u, v, w) coords where u=(x+z)/2 (axis along cone), v=(x-z)/2, w=y:
        # xz >= y^2 <=> u^2 - v^2 >= w^2 <=> sqrt(v^2 + w^2) <= u! (Exact 3D circular cone!)
        # Map A=(4,2,1) -> u=2.5, v=1.5, w=2.0 (sqrt(1.5^2+2^2)=2.5 == u -> ON BOUNDARY!)
        # Map B=(1,0,4) -> u=2.5, v=-1.5, w=0.0 (sqrt(1.5^2+0)=1.5 < 2.5 -> STRICTLY INSIDE!)
        # Map C=(5,2,5) -> u=5.0, v=0.0, w=2.0 (sqrt(0+4)=2.0 < 5.0 -> DEEP INSIDE!)
        pA3 = np.array([1.5, 2.0, 2.5]) * 0.36
        pB3 = np.array([-1.5, 0.0, 2.5]) * 0.36
        pC3 = np.array([0.0, 2.0, 5.0]) * 0.36

        az3 = ValueTracker(0.3)
        sum_tr = ValueTracker(0.0)  # 0 -> show A, B; 1 -> show C = A + B!

        def make_psd_cone():
            R = rot_matrix(0.42, az3.get_value())
            sv = sum_tr.get_value()

            def pr(v):
                rv = R @ (v - np.array([0.0, 0.0, 1.05]))
                return np.array([rv[0] * 1.15, 0.35 + rv[1] * 1.15, 0.0])

            # Cone boundary sqrt(v^2 + w^2) = u for u in [0, 2.0]
            rings = []
            for uv, col in [(0.9, CORAL), (1.45, PINK), (2.0, LAVENDER)]:
                pts = [pr(np.array([uv * math.cos(a), uv * math.sin(a), uv])) for a in ths]
                rings.append(VMobject(color=col, stroke_width=2.6, stroke_opacity=0.60).set_points_smoothly(pts))
            apex = pr(np.zeros(3))
            gens = [Line(apex, pr(np.array([2.0 * math.cos(k * PI / 3), 2.0 * math.sin(k * PI / 3), 2.0])), color=PINK, stroke_opacity=0.45, stroke_width=2.0) for k in range(6)]

            pA = pr(pA3)
            pB = pr(pB3)
            pC_cur = pr(pA3 + sv * pB3)
            vA = Arrow(apex, pA, buff=0, color=CORAL, stroke_width=4.2)
            vB = Arrow(apex, pB, buff=0, color=CYAN, stroke_width=4.2)
            vC = Arrow(apex, pC_cur, buff=0, color=MINT, stroke_width=5.0, stroke_opacity=0.35 + 0.65 * sv)
            dA = Dot(pA, radius=0.10, color=CORAL)
            dB = Dot(pB, radius=0.10, color=CYAN)
            dC = Dot(pC_cur, radius=0.115, color=MINT if sv > 0.8 else GOLD)
            lA = Text("A (biên: λ=5,0)", font=SANS, font_size=17, color=CORAL).next_to(dA, RIGHT, buff=0.10)
            lB = Text("B (trong: λ=1,4)", font=SANS, font_size=17, color=CYAN).next_to(dB, LEFT, buff=0.10)
            lC = Text("C=A+B (λ=7,3 ✓)" if sv > 0.85 else "Cộng A + B ...", font=SANS, font_size=18, color=MINT).move_to([0, 2.85, 0])
            return VGroup(*rings, *gens, vA, vB, vC, dA, dB, dC, lA, lB, lC)

        psd_obj = always_redraw(make_psd_cone)
        self.add(psd_obj)
        self.play(az3.animate.set_value(0.3 + PI), run_time=12.0, rate_func=linear)
        self.play(sum_tr.animate.set_value(1.0), az3.animate.set_value(0.3 + 2.0 * PI), run_time=14.0, rate_func=smooth)
        self.play(az3.animate.set_value(0.3 + 3.2 * PI), run_time=15.0, rate_func=linear)
        self.wait(4.5)

        self.remove(psd_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~28s): Why S₊ⁿ is Convex — Intersection of Infinite Halfspaces!
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 4 · Vì sao S₊ⁿ lồi? Giao của vô số nửa không gian tuyến tính!", color=GOLD, size=22, y=4.05)
        card4 = badge_box([
            ("Định nghĩa tương đương:  X ∈ S₊ⁿ  ⇔  zᵀ X z ≥ 0  với mọi z ∈ ℝⁿ:", GOLD, 20),
            ("• Với mỗi vector z cố định, zᵀ X z ≥ 0 là MỘT NỬA KHÔNG GIAN theo X!", CYAN, 20),
            ("• Giao của vô số nửa không gian lồi luôn là một TẬP LỒI đóng!", MINT, 20),
            ("• Quy hoạch bán xác định (SDP) giải được trong thời gian đa thức!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.5)

        # Visual: rotating tangent hyperplanes z^T X z = 0 enveloping a smooth convex cone cross-section!
        C0 = np.array([0.0, 0.35, 0.0])
        disk = Circle(radius=1.45, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=3.5).move_to(C0)
        self.play(GrowFromCenter(disk), run_time=1.5)

        env_tr = ValueTracker(0.0)

        def make_envelop():
            a = env_tr.get_value()
            # 6 rotating tangent lines touching the circle
            lns = []
            for k in range(6):
                ak = a + k * TAU / 6.0
                n_u = np.array([math.cos(ak), math.sin(ak), 0.0])
                t_u = np.array([-math.sin(ak), math.cos(ak), 0.0])
                p0 = C0 + n_u * 1.45
                lns.append(Line(p0 - t_u * 1.5, p0 + t_u * 1.5, color=GOLD if k == 0 else SKY, stroke_width=3.2 if k == 0 else 2.2, stroke_opacity=0.9 if k == 0 else 0.55))
            txt = Text("⋂ {X : zᵀ X z ≥ 0} = S₊ⁿ (Giao vô hạn nửa không gian)", font=SANS, font_size=19, color=GOLD).move_to([0, 2.85, 0])
            return VGroup(*lns, txt)

        env_obj = always_redraw(make_envelop)
        self.add(env_obj)
        self.play(env_tr.animate.set_value(2.0 * TAU), run_time=24.0, rate_func=linear)
        self.wait(2.5)
        self.remove(env_obj)
        self.play(FadeOut(Group(cap4, card4, disk)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Bộ Ba Hình Nón Lồi", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Hình nón chuẩn (SOC):  {(x, t) : ‖x‖₂ ≤ t}  (nền tảng SOCP).", CYAN, 21),
            ("2. Hình nón pháp tuyến N_C(x):  gᵀ(y−x) ≤ 0 ∀y ∈ C  (tối ưu −∇f ∈ N_C).", MINT, 20),
            ("3. Hình nón PSD S₊ⁿ:  X = Xᵀ ⪰ 0  (mọi λᵢ ≥ 0, nền tảng SDP).", PINK, 21),
            ("4. A, B ∈ S₊ⁿ ⇒ θ₁A + θ₂B ∈ S₊ⁿ  (vì giao vô số nửa không gian).", GOLD, 20),
            ("• Bài học 02-02-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(20.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
