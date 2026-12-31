"""Manim 3D-neon reel (>= 3 min): Modern Deep Learning Applications of Convex Functions.
Lesson: 03-08 Ung dung va phat trien gan day (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-08 ───────────────────────────────────
# Worked example: z = (2, 1, 0)^T, true class y = 1 (e_1 = (1, 0, 0)^T)
Z0 = np.array([2.0, 1.0, 0.0])
EXP_Z = np.exp(Z0)
SUM_EXP = float(np.sum(EXP_Z))          # ~11.1073
P0 = EXP_Z / SUM_EXP                    # ~(0.6652, 0.2447, 0.0900)
L0 = -Z0[0] + math.log(SUM_EXP)         # ~0.4076
GRAD0 = P0 - np.array([1.0, 0.0, 0.0])  # ~(-0.3348, +0.2447, +0.0900)
assert abs(SUM_EXP - 11.1073379) < 1e-4
assert abs(L0 - 0.40760596) < 1e-4
assert np.allclose(P0, [0.66524096, 0.24472847, 0.09003057], atol=1e-4)
assert np.allclose(GRAD0, [-0.33475904, 0.24472847, 0.09003057], atol=1e-4)


def softmax(z):
    m = np.max(z)
    e = np.exp(z - m)
    return e / np.sum(e)


def badge_box(lines, y=-4.95, w=8.1, h=2.70, accent=CYAN):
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


class OptCh03Apps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=380)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · ỨNG DỤNG TRONG HỌC SÂU", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hàm Lồi Trong Học Sâu", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Cross-Entropy · Neural Collapse · CLIP", size=35, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.6, center_y=0.45, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(stage), run_time=1.8)

        O = np.array([0.0, 0.45, 0.0])

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Cross-Entropy, Softmax & Gradient on z = (2, 1, 0)^T
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học: z = (2, 1, 0)ᵀ → Softmax p & Gradient ∇L = p − e₁", color=CYAN, size=21, y=4.05)
        card1 = badge_box([
            ("Lớp cuối cùng của mạng sâu là bài toán LỒI theo logit z:", GOLD, 21),
            ("• z = (2, 1, 0)ᵀ ⇒ e²+e¹+e⁰ ≈ 11.107 ⇒ L(z) = −2 + ln(11.107) ≈ 0.408.", WHITE, 20),
            ("• Softmax: p ≈ (0.665, 0.245, 0.090) ⇒ ∇L = (−0.335, +0.245, +0.090).", CYAN, 20),
            ("• Hessian: diag(p)−ppᵀ có vᵀHv = Var_p(v) ≥ 0 ⇒ Cross-Entropy LỒI ✓!", MINT, 19),
        ], y=-4.95, h=2.70, accent=CYAN)
        self.play(FadeIn(cap1), FadeIn(card1), run_time=1.6)

        # Animate gradient descent steps from z0 = (2, 1, 0) along -grad
        step_tr = ValueTracker(0.0)
        bar_xs = [-1.65, 0.0, 1.65]
        bar_cols = [MINT, SKY, CORAL]
        bar_names = ["Lớp 1 (ĐÚNG)", "Lớp 2", "Lớp 3"]
        base_y = O[1] - 1.75

        def make_ce_bars():
            s = step_tr.get_value()
            # Smooth GD trajectory: z(s) = z0 + s * (+1.5, -1.0, -0.5)
            z = Z0 + s * np.array([1.8, -1.1, -0.7])
            p = softmax(z)
            m = float(np.max(z))
            loss = -z[0] + m + math.log(float(np.sum(np.exp(z - m))))
            g = VGroup()
            g.add(Line([bar_xs[0] - 0.85, base_y, 0], [bar_xs[2] + 0.85, base_y, 0], color=WHITE, stroke_opacity=0.4, stroke_width=2.0))
            for i in range(3):
                h = max(0.08, p[i] * 3.55)
                rect = RoundedRectangle(width=1.05, height=h, corner_radius=0.10, fill_color=bar_cols[i], fill_opacity=0.82, stroke_color=WHITE, stroke_width=1.8)
                rect.move_to([bar_xs[i], base_y + h / 2.0, 0])
                val_t = Text(f"p{i+1}={p[i]:.3f}", font=SANS, font_size=18, color=bar_cols[i]).move_to([bar_xs[i], base_y + h + 0.28, 0])
                nm_t = Text(bar_names[i], font=SANS, font_size=16, color=WHITE).move_to([bar_xs[i], base_y - 0.30, 0])
                g.add(rect, val_t, nm_t)
            read = Text(f"Bước GD={s:.2f} | z=({z[0]:.1f},{z[1]:.1f},{z[2]:.1f}) | Loss L(z)={loss:.3f} ↓", font=SANS, font_size=19, color=GOLD).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            g.add(read)
            return g

        ce_obj = always_redraw(make_ce_bars)
        self.add(ce_obj)
        self.wait(5.5)
        self.play(step_tr.animate.set_value(1.6), run_time=16.0, rate_func=smooth)
        self.wait(4.0)
        self.play(step_tr.animate.set_value(0.0), run_time=9.0, rate_func=smooth)
        self.wait(3.0)
        self.remove(ce_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~36s): Temperature Scaling z / T (1D Convex Calibration)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Temperature Scaling: Thay z → z/T — tối ưu lồi 1D hiệu chỉnh xác suất!", color=GOLD, size=21, y=4.05)
        card2 = badge_box([
            ("Hiệu chỉnh xác suất (Guo 2017 · Minderer et al., NeurIPS 2021):", GOLD, 20),
            ("• T nhỏ (< 0.6): mạng quá tự tin (overconfident), phân phối nhọn gắt.", CORAL, 20),
            ("• T lớn (> 2.0): phân phối phẳng dần về đều (1/3, 1/3, 1/3).", SKY, 20),
            ("• Vì Cross-Entropy lồi theo z/T, tìm nhiệt độ T* tối ưu là bài toán LỒI ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.6)

        temp_tr = ValueTracker(0.35)

        def make_temp_bars():
            T = temp_tr.get_value()
            p = softmax(Z0 / T)
            g = VGroup()
            g.add(Line([bar_xs[0] - 0.85, base_y, 0], [bar_xs[2] + 0.85, base_y, 0], color=WHITE, stroke_opacity=0.4, stroke_width=2.0))
            for i in range(3):
                h = max(0.08, p[i] * 3.55)
                rect = RoundedRectangle(width=1.05, height=h, corner_radius=0.10, fill_color=bar_cols[i], fill_opacity=0.80, stroke_color=GOLD, stroke_width=1.8)
                rect.move_to([bar_xs[i], base_y + h / 2.0, 0])
                val_t = Text(f"{p[i]*100:.1f}%", font=SANS, font_size=19, color=bar_cols[i]).move_to([bar_xs[i], base_y + h + 0.28, 0])
                g.add(rect, val_t)
            mood = "Quá tự tin!" if T < 0.65 else ("Cân bằng hiệu chỉnh ✓" if T < 1.55 else "Gần đều (mềm)")
            read = Text(f"Nhiệt độ T = {T:.2f}  |  p = softmax(z/T)  →  {mood}", font=SANS, font_size=19, color=GOLD).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            g.add(read)
            return g

        t_obj = always_redraw(make_temp_bars)
        self.add(t_obj)
        self.play(temp_tr.animate.set_value(2.80), run_time=15.0, rate_func=smooth)
        self.wait(3.0)
        self.play(temp_tr.animate.set_value(1.15), run_time=10.5, rate_func=smooth)
        self.wait(4.5)
        self.remove(t_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Neural Collapse (NC1-NC3 -> Simplex ETF Symmetry)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Neural Collapse: 3 cụm đặc trưng tự sụp về tam giác đều Simplex ETF!", color=LAVENDER, size=21, y=4.05)
        card3 = badge_box([
            ("Papyan, Han & Donoho (PNAS 2020) · Zhu et al. (NeurIPS 2021):", GOLD, 20),
            ("• NC1: Mọi mẫu cùng lớp co cụm về đúng tâm lớp (phương sai → 0).", CYAN, 20),
            ("• NC2: 3 tâm lớp xếp đối xứng cực đại góc 120° (Simplex ETF)!", LAVENDER, 20),
            ("• NC3: Trọng số phân loại thẳng hàng với tâm lớp — tối ưu biên lồi ✓!", MINT, 20),
        ], y=-4.95, h=2.70, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.6)

        rng = np.random.default_rng(380)
        # Initial messy cluster centers & 6 noisy points per class
        init_centers = [np.array([1.2, 0.7]), np.array([-0.8, 1.3]), np.array([-0.5, -1.1])]
        etf_angles = [math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3]
        etf_centers = [np.array([1.95 * math.cos(a), 1.95 * math.sin(a)]) for a in etf_angles]
        offsets = [rng.normal(0.0, 0.42, size=(6, 2)) for _ in range(3)]
        c_cols = [CYAN, GOLD, PINK]

        nc_tr = ValueTracker(0.0)
        unit_ring = Circle(radius=1.95, color=WHITE, stroke_opacity=0.22, stroke_width=1.8).move_to(O)
        self.play(FadeIn(unit_ring), run_time=0.8)

        def make_nc_frame():
            u = nc_tr.get_value()  # 0 -> 1 collapse
            g = VGroup()
            cur_c = []
            for c in range(3):
                cc = (1.0 - u) * init_centers[c] + u * etf_centers[c]
                cur_c.append(O + np.array([cc[0], cc[1], 0.0]))
                # Classifier weight arrow from origin to class mean
                g.add(Arrow(O, cur_c[-1], buff=0, color=c_cols[c], stroke_width=3.8, max_tip_length_to_length_ratio=0.18))
                # 6 feature dots collapsing onto cc
                for j in range(6):
                    pt_j = cc + (1.0 - 0.96 * u) * offsets[c][j]
                    g.add(Dot(O + np.array([pt_j[0], pt_j[1], 0.0]), radius=0.075, color=c_cols[c]))
            # Simplex ETF triangle edges fading in
            tri = Polygon(cur_c[0], cur_c[1], cur_c[2], color=LAVENDER, stroke_width=2.6, stroke_opacity=0.25 + 0.70 * u, fill_opacity=0.0)
            g.add(tri)
            st = "Giai đoạn đầu: cụm nhiễu lệch" if u < 0.35 else ("Simplex ETF 120° đối xứng cực đại ✓!" if u > 0.85 else "Đang sụp về tâm lớp (NC1–NC3)...")
            read = Text(f"Tiến độ huấn luyện: {int(u*100):3d}%  |  {st}", font=SANS, font_size=19, color=LAVENDER).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            g.add(read)
            return g

        nc_obj = always_redraw(make_nc_frame)
        self.add(nc_obj)
        self.wait(3.0)
        self.play(nc_tr.animate.set_value(1.0), run_time=17.0, rate_func=smooth)
        self.wait(5.5)
        self.play(nc_tr.animate.set_value(0.15), run_time=5.5, rate_func=smooth)
        self.play(nc_tr.animate.set_value(1.0), run_time=5.5, rate_func=smooth)
        self.remove(nc_obj)
        self.play(FadeOut(Group(cap3, card3, unit_ring)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): InfoNCE / CLIP Contrastive Loss (Alignment + Uniformity)
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("InfoNCE / CLIP: Kéo mẫu dương (Alignment) & Đẩy đều mẫu âm (Uniformity)", color=MINT, size=20, y=4.05)
        card4 = badge_box([
            ("Học tương phản tự giám sát (Wang & Isola, ICML 2020 · CLIP):", GOLD, 20),
            ("• InfoNCE = −uᵀv₊/τ + log(e^(uᵀv₊/τ) + Σ e^(uᵀvₖ/τ)) → LỒI theo u!", CYAN, 19),
            ("• Alignment: kéo mẫu dương v₊ sát vector neo u trên mặt cầu.", MINT, 20),
            ("• Uniformity: đẩy các mẫu âm v₁…v₅ tỏa đều quanh vòng tròn ✓!", PINK, 20),
        ], y=-4.95, h=2.70, accent=MINT)
        sphere = Circle(radius=1.95, color=TEAL, stroke_width=2.6, stroke_opacity=0.65).move_to(O)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(sphere), run_time=1.6)

        cl_tr = ValueTracker(0.0)
        # Anchor u at angle pi/2; positive v+ starts at pi/2 - 1.15 -> pi/2 - 0.08
        # 5 negatives start bunched near [0.2, 0.5, -0.3, -0.6, -1.1] -> evenly spaced away from pi/2
        neg_start = [0.25, -0.15, -0.55, -0.95, -1.35]
        neg_end = [math.pi / 2 + 1.05, math.pi / 2 + 2.05, math.pi / 2 + math.pi, math.pi / 2 - 2.05, math.pi / 2 - 1.05]

        def make_clip_frame():
            u = cl_tr.get_value()
            g = VGroup()
            p_anc = O + np.array([0.0, 1.95, 0.0])
            a_pos = (1.0 - u) * (math.pi / 2 - 1.15) + u * (math.pi / 2 - 0.10)
            p_pos = O + np.array([1.95 * math.cos(a_pos), 1.95 * math.sin(a_pos), 0.0])
            g.add(Arrow(O, p_anc, buff=0, color=GOLD, stroke_width=4.2, max_tip_length_to_length_ratio=0.18))
            g.add(Arrow(O, p_pos, buff=0, color=MINT, stroke_width=4.2, max_tip_length_to_length_ratio=0.18))
            g.add(Dot(p_anc, radius=0.10, color=GOLD))
            g.add(Dot(p_pos, radius=0.10, color=MINT))
            cos_pos = math.sin(a_pos)
            for k in range(5):
                ak = (1.0 - u) * neg_start[k] + u * neg_end[k]
                pk = O + np.array([1.95 * math.cos(ak), 1.95 * math.sin(ak), 0.0])
                g.add(Arrow(O, pk, buff=0, color=CORAL, stroke_width=2.6, stroke_opacity=0.75, max_tip_length_to_length_ratio=0.16))
                g.add(Dot(pk, radius=0.08, color=CORAL))
            read = Text(f"uᵀv₊ = {cos_pos:+.2f} ↑ (Alignment)  |  Mẫu âm tỏa đều (Uniformity ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(7.4).move_to([0, -2.95, 0])
            g.add(read)
            return g

        cl_obj = always_redraw(make_clip_frame)
        self.add(cl_obj)
        self.wait(3.0)
        self.play(cl_tr.animate.set_value(1.0), run_time=17.0, rate_func=smooth)
        self.wait(5.0)
        self.play(cl_tr.animate.set_value(0.1), run_time=5.0, rate_func=smooth)
        self.play(cl_tr.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.remove(cl_obj)
        self.play(FadeOut(Group(cap4, card4, sphere)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~30s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Điểm cốt lõi · Một khối xây dựng lồi chung: Log-Sum-Exp", color=MINT, size=22, y=3.65)
        summary = badge_box([
            ("1. Cross-Entropy:  L(z,y) = −z_y + log Σ e^(z_k)  (Lồi theo logit z!).", CYAN, 20),
            ("2. Temperature Scaling:  tối ưu 1D lồi hiệu chỉnh độ tự tin mạng sâu.", GOLD, 20),
            ("3. Neural Collapse:  đầu lồi dẫn đặc trưng sụp về Simplex ETF đối xứng.", LAVENDER, 20),
            ("4. InfoNCE / CLIP:  Log-Sum-Exp tạo Alignment + Uniformity trên mặt cầu.", MINT, 20),
            ("5. Luôn kiểm tra tính lồi theo đối số lớp cuối khi thiết kế hàm mất mát!", PINK, 20),
        ], y=0.20, w=8.2, h=4.9, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(26.5)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
