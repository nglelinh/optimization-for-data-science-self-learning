"""Manim 3D-neon reel (>= 3 min): Topology in Real Analysis for Optimization.
Lesson: 00-03-02 Tôpô trong Giải tích thực (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 00-03-02 ────────────────────────────────
# Open disk S = {x in R^2 : ||x||_2 < 2}, p = (3, 0)
# Sequence x^(k) = (2 - 1/k, 0) in S => f(x^(k)) = ||x^(k) - p||_2 = 1 + 1/k -> 1
P_TARGET = np.array([3.0, 0.0])
R_DISK = 2.0
for k in (1, 2, 5, 10, 100):
    xk = np.array([R_DISK - 1.0 / k, 0.0])
    assert np.linalg.norm(xk) < R_DISK
    fk = float(np.linalg.norm(xk - P_TARGET))
    assert abs(fk - (1.0 + 1.0 / k)) < 1e-9
X_STAR = np.array([2.0, 0.0])
assert abs(float(np.linalg.norm(X_STAR - P_TARGET)) - 1.0) < 1e-9

# Portfolio simplex S = {w >= 0 : w1 + w2 = 1}, Sigma = [[0.09, 0.02], [0.02, 0.04]]
SIGMA = np.array([[0.09, 0.02], [0.02, 0.04]])
# min w^T Sigma w s.t. w1 + w2 = 1 => w* = Sigma^-1 1 / (1^T Sigma^-1 1)
ONES = np.array([1.0, 1.0])
W_STAR = np.linalg.solve(SIGMA, ONES)
W_STAR = W_STAR / float(ONES @ W_STAR)
assert np.all(W_STAR > 0) and abs(float(np.sum(W_STAR)) - 1.0) < 1e-9
RISK_STAR = float(W_STAR @ SIGMA @ W_STAR)
assert abs(W_STAR[0] - 0.2222222222) < 1e-6


def stage_text(txt, color, size=20, max_w=5.25):
    t = Text(txt, font=SANS, font_size=size, color=color)
    if t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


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


class OptRealTopology(Scene):
    def construct(self):
        stars = make_starfield(90, seed=302)
        self.add(stars)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): Open Balls B(x, ε) — Interior vs Boundary vs Exterior
        # ══════════════════════════════════════════════════════════════════
        tag = Text("CHƯƠNG 0 · TÔPÔ TRONG GIẢI TÍCH THỰC", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Tôpô trong Giải tích thực", size=46, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tập mở, Đóng, Biên & Compact", size=42, colors=(GOLD, CORAL, PINK), y=4.95)
        cap1 = view_caption("Hình cầu mở B(x, ε): Điểm trong vs Điểm biên ∂S", color=SKY, size=25, y=4.05)

        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1), FadeIn(stage), run_time=1.8)

        orig = np.array([-0.55, 0.35, 0.0])
        sc = 0.88  # radius 2 -> 1.76
        open_fill = Circle(radius=R_DISK * sc, fill_color=CYAN, fill_opacity=0.18, stroke_width=0).move_to(orig)
        open_edge = DashedVMobject(Circle(radius=R_DISK * sc, color=CYAN, stroke_width=3.2).move_to(orig), num_dashes=36)
        s_lbl = Text("S = {x : ‖x‖₂ < 2}", font=SANS, font_size=21, color=CYAN).move_to(orig + UP * 1.15)
        b_lbl = Text("Biên ∂S: ‖x‖₂ = 2", font=SANS, font_size=19, color=GOLD).move_to(orig + DOWN * 2.15)

        card1 = badge_box([
            ("Quả cầu mở B(x, ε) = {y : ‖y − x‖₂ < ε}:", GOLD, 23),
            ("• Điểm trong (int S): luôn có quả cầu nhỏ B(x, ε) ⊂ S.", MINT, 21),
            ("• Điểm biên (∂S): MỌI quả cầu đều cắt cả S lẫn Sᶜ!", CORAL, 21),
            ("• S mở ⇔ không chứa điểm biên (vẽ bằng đường đứt nét).", CYAN, 21),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(FadeIn(open_fill), Create(open_edge), FadeIn(s_lbl), FadeIn(b_lbl), FadeIn(card1), run_time=2.2)

        # Animate probe x moving from (0, 0) to (1.55, 0) -> shrinking safety ball -> then (2.0, 0) on boundary!
        x_tr = ValueTracker(0.0)
        eps_tr = ValueTracker(0.75)

        def make_probe():
            xv = x_tr.get_value()
            ev = eps_tr.get_value()
            pos = orig + np.array([xv * sc, 0.0, 0.0])
            on_bdry = abs(xv - 2.0) < 0.08
            col = CORAL if on_bdry else MINT
            g = VGroup()
            g.add(Circle(radius=ev * sc, color=col, fill_color=col, fill_opacity=0.20, stroke_width=3.0).move_to(pos))
            g.add(Dot(pos, radius=0.085, color=WHITE))
            if on_bdry:
                st = f"x ∈ ∂S (biên) · ε = {ev:.2f}: cắt cả S và Sᶜ!"
            else:
                st = f"x ∈ int(S) · ε = {ev:.2f} ⇒ B(x, ε) ⊂ S"
            g.add(stage_text(st, col, size=20).move_to([0, 2.95, 0]))
            return g

        pr_dyn = always_redraw(make_probe)
        self.add(pr_dyn)
        self.wait(2.5)
        self.play(x_tr.animate.set_value(1.55), eps_tr.animate.set_value(0.38), run_time=6.5, rate_func=smooth)
        self.wait(3.5)
        self.play(x_tr.animate.set_value(2.0), eps_tr.animate.set_value(0.55), run_time=5.0, rate_func=smooth)
        self.wait(3.0)
        # Shrink epsilon at boundary: still intersects both S and S^c!
        self.play(eps_tr.animate.set_value(0.18), run_time=5.0, rate_func=smooth)
        self.wait(3.5)
        self.play(eps_tr.animate.set_value(0.45), run_time=3.0, rate_func=smooth)
        self.wait(3.0)

        self.remove(pr_dyn)
        self.play(FadeOut(Group(cap1, card1, s_lbl, b_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Worked Projection p = (3, 0) onto Open S vs Closed cl(S)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Phần 1 · Chiếu p = (3, 0) lên đĩa mở S vs bao đóng cl(S)", color=GOLD, size=24, y=4.05)
        card2 = badge_box([
            ("Ví dụ bài học:  min f(x) = ‖x − (3, 0)‖₂  với S = {‖x‖₂ < 2}", GOLD, 22),
            ("• Dãy x⁽ᵏ⁾ = (2 − 1/k, 0) ∈ S:  f(x⁽ᵏ⁾) = 1 + 1/k → 1.", CYAN, 21),
            ("• Trên tập mở S: inf = 1, KHÔNG có nghiệm vì (2, 0) ∉ S!", CORAL, 21),
            ("• Trên bao đóng compact cl(S): ĐẠT CỰC TIỂU x* = (2, 0), f = 1!", MINT, 21),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        p_pos = orig + np.array([3.0 * sc, 0.0, 0.0])
        p_dot = Dot(p_pos, radius=0.10, color=PINK)
        p_lbl = Text("p(3, 0)", font=SANS, font_size=20, color=PINK).next_to(p_dot, UP, buff=0.16)
        hole = Circle(radius=0.12, color=CORAL, fill_color="#071f24", fill_opacity=1.0, stroke_width=3.2).move_to(orig + np.array([2.0 * sc, 0.0, 0.0]))
        hole_lbl = Text("(2, 0) ∉ S", font=SANS, font_size=19, color=CORAL).next_to(hole, DOWN, buff=0.22)

        self.play(GrowFromCenter(p_dot), FadeIn(p_lbl), Create(hole), FadeIn(hole_lbl), run_time=1.8)

        # Animate k sweeping from 1 to 20
        k_tr = ValueTracker(1.0)

        def make_seq():
            kv = k_tr.get_value()
            xv = 2.0 - 1.0 / kv
            pos = orig + np.array([xv * sc, 0.0, 0.0])
            dist = 1.0 + 1.0 / kv
            g = VGroup()
            g.add(Line(pos, p_pos, color=GOLD, stroke_width=4.0))
            g.add(Dot(pos, radius=0.09, color=GOLD))
            st = f"k = {int(round(kv))}  ·  x⁽ᵏ⁾ = ({xv:.3f}, 0)  ·  f(x⁽ᵏ⁾) = {dist:.3f}"
            g.add(stage_text(st, GOLD, size=20).move_to([0, 2.95, 0]))
            return g

        seq_dyn = always_redraw(make_seq)
        self.add(seq_dyn)
        self.play(k_tr.animate.set_value(25.0), run_time=12.0, rate_func=smooth)
        self.wait(4.0)

        # Now seal the boundary -> compact cl(S) -> x* = (2, 0) locks in!
        self.remove(seq_dyn)
        solid_edge = Circle(radius=R_DISK * sc, color=MINT, stroke_width=4.2).move_to(orig)
        star_dot = Dot(orig + np.array([2.0 * sc, 0.0, 0.0]), radius=0.11, color=MINT)
        opt_seg = Line(orig + np.array([2.0 * sc, 0.0, 0.0]), p_pos, color=MINT, stroke_width=4.5)
        star_lbl = Text("x* = (2, 0) ∈ cl(S)", font=SANS, font_size=19, color=MINT).next_to(star_dot, DOWN, buff=0.22)
        ok_top = stage_text("Đóng biên ∂S ⇒ cl(S) compact ⇒ Đạt cực tiểu f(x*) = 1.00!", MINT, size=20).move_to([0, 2.95, 0])

        self.play(
            ReplacementTransform(open_edge, solid_edge),
            ReplacementTransform(hole, star_dot),
            ReplacementTransform(hole_lbl, star_lbl),
            Create(opt_seg),
            FadeIn(ok_top),
            run_time=2.5,
        )
        self.wait(20.5)

        self.play(FadeOut(Group(cap2, card2, open_fill, solid_edge, p_dot, p_lbl, star_dot, star_lbl, opt_seg, ok_top)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Heine–Borel & Extreme Value Theorem (3 Live Cases)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Phần 2 · Heine–Borel & Định lý Giá trị Cực trị (Weierstrass)", color=LAVENDER, size=23, y=4.05)
        card3 = badge_box([
            ("Trong ℝⁿ:  Compact  ⇔  Vừa ĐÓNG vừa BỊ CHẶN", GOLD, 23),
            ("• [a, b] (compact): hàm liên tục luôn ĐẠT cả min và max!", MINT, 21),
            ("• (0, 1) (không đóng): f(x) = x tiến về 0 nhưng KHÔNG đạt min.", CORAL, 21),
            ("• [0, ∞) (không bị chặn): f(x) = e⁻ˣ → 0, không có điểm cực tiểu!", PINK, 21),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.3)

        # Draw 3 clean horizontal mini-panels stacked inside the stage
        # Panel 1 (top, y=1.9): Compact [a, b] with f(x) attaining min & max
        # Panel 2 (mid, y=0.2): Open (0, 1) with f(x)=x missing endpoints
        # Panel 3 (bot, y=-1.5): Unbounded [0, inf) with f(x)=e^-x decaying
        def mini_panel(yc, lbl, col, curve_fn, x_rng, open_l=False, open_r=False, arrow_r=False):
            g = VGroup()
            g.add(Text(lbl, font=SANS, font_size=19, color=col).move_to([0, yc + 0.72, 0]))
            x0, x1 = -2.25, 2.25
            base = Line([x0, yc - 0.35, 0], [x1, yc - 0.35, 0], color=WHITE, stroke_opacity=0.35, stroke_width=1.8)
            g.add(base)
            xs = np.linspace(x_rng[0], x_rng[1], 60)
            pts = [np.array([x0 + (t - x_rng[0]) / (x_rng[1] - x_rng[0]) * (x1 - x0), yc - 0.35 + curve_fn(t) * 0.75, 0]) for t in xs]
            g.add(VMobject(color=col, stroke_width=3.6).set_points_smoothly(pts))
            if open_l:
                g.add(Circle(radius=0.09, color=col, fill_color="#071f24", fill_opacity=1.0, stroke_width=2.6).move_to(pts[0]))
            else:
                g.add(Dot(pts[0], radius=0.085, color=col))
            if arrow_r:
                g.add(Arrow(pts[-5], pts[-1] + RIGHT * 0.2, buff=0, color=col, stroke_width=3.0))
            elif open_r:
                g.add(Circle(radius=0.09, color=col, fill_color="#071f24", fill_opacity=1.0, stroke_width=2.6).move_to(pts[-1]))
            else:
                g.add(Dot(pts[-1], radius=0.085, color=col))
            return g, pts

        p1, pts1 = mini_panel(1.95, "1. Compact [a, b]: Đạt min & max!", MINT, lambda t: 0.45 + 0.42 * math.sin(1.8 * t), (0.0, 3.0))
        p2, pts2 = mini_panel(0.25, "2. Không đóng (0, 1): f(x) = x thiếu biên!", CORAL, lambda t: t, (0.0, 1.0), open_l=True, open_r=True)
        p3, pts3 = mini_panel(-1.45, "3. Không bị chặn [0, ∞): f(x) = e⁻ˣ → 0!", PINK, lambda t: math.exp(-0.9 * t), (0.0, 4.0), arrow_r=True)

        self.play(FadeIn(p1), run_time=2.5)
        dot1 = Dot(pts1[0], radius=0.10, color=GOLD)
        path1 = VMobject().set_points_smoothly(pts1)
        self.add(dot1)
        self.play(MoveAlongPath(dot1, path1), run_time=5.5, rate_func=smooth)
        self.wait(2.0)

        self.play(FadeIn(p2), run_time=2.5)
        dot2 = Dot(pts2[-2], radius=0.10, color=GOLD)
        path2 = VMobject().set_points_smoothly(list(reversed(pts2[2:])))
        self.add(dot2)
        self.play(MoveAlongPath(dot2, path2), run_time=5.0, rate_func=smooth)
        self.wait(2.0)

        self.play(FadeIn(p3), run_time=2.5)
        dot3 = Dot(pts3[0], radius=0.10, color=GOLD)
        path3 = VMobject().set_points_smoothly(pts3)
        self.add(dot3)
        self.play(MoveAlongPath(dot3, path3), run_time=5.5, rate_func=smooth)
        self.wait(10.0)

        self.play(FadeOut(Group(cap3, card3, p1, p2, p3, dot1, dot2, dot3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): Portfolio Optimization on the Compact Simplex
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phần 3 · Ứng dụng: Danh mục đầu tư trên đơn hình compact", color=MINT, size=23, y=4.05)
        card4 = badge_box([
            ("min wᵀΣw  với đơn hình  S = {w ≥ 0, w₁ + w₂ = 1}", GOLD, 22),
            ("• S đóng (giao các tập đóng) và bị chặn (0 ≤ wᵢ ≤ 1) ⇒ COMPACT!", CYAN, 20),
            ("• Hàm rủi ro wᵀΣw liên tục ⇒ Weierstrass đảm bảo CÓ NGHIỆM!", MINT, 20),
            (f"• Tiếp điểm tối ưu: w* = ({W_STAR[0]:.2f}, {W_STAR[1]:.2f}) trên đoạn thẳng S!", WHITE, 21),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.3)

        # 2D axes for w1, w2 in [-0.1, 1.35]
        def ptw(w1, w2):
            return np.array([-0.45 + w1 * 1.85, -0.35 + w2 * 1.85, 0.0])

        wx = Arrow(ptw(-1.1, 0), ptw(1.45, 0), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        wy = Arrow(ptw(0, -1.1), ptw(0, 1.45), buff=0, color=WHITE, stroke_opacity=0.5, stroke_width=2.0)
        lx = Text("w₁", font=SANS, font_size=20, color=WHITE).next_to(wx.get_end(), DOWN, buff=0.12)
        ly = Text("w₂", font=SANS, font_size=20, color=WHITE).next_to(wy.get_end(), LEFT, buff=0.12)

        # Compact simplex segment from (1, 0) to (0, 1)
        simp = Line(ptw(1, 0), ptw(0, 1), color=MINT, stroke_width=6.0)
        e_a = Dot(ptw(1, 0), radius=0.09, color=MINT)
        e_b = Dot(ptw(0, 1), radius=0.09, color=MINT)
        lbl_s = Text("Đơn hình S (compact)", font=SANS, font_size=18, color=MINT).move_to(ptw(1.05, 0.42))

        self.play(Create(wx), Create(wy), FadeIn(lx), FadeIn(ly), Create(simp), FadeIn(e_a), FadeIn(e_b), FadeIn(lbl_s), run_time=2.2)

        # Expanding risk ellipse w^T Sigma w = c until tangent to simplex at W_STAR
        evals, evecs = np.linalg.eigh(SIGMA)
        ths = np.linspace(0, 2 * math.pi, 90)
        c_tr = ValueTracker(0.004)

        def make_risk_ellipse():
            cv = c_tr.get_value()
            y0 = np.sqrt(cv / evals[0]) * np.cos(ths)
            y1 = np.sqrt(cv / evals[1]) * np.sin(ths)
            xy = (evecs @ np.stack([y0, y1], axis=0)).T
            pts = [ptw(q[0], q[1]) for q in xy]
            hit = abs(cv - RISK_STAR) < 0.0018
            col = GOLD if hit else CORAL
            g = VGroup()
            g.add(VMobject(color=col, stroke_width=3.8, fill_color=col, fill_opacity=0.12).set_points_smoothly(pts))
            st = f"Rủi ro wᵀΣw = {cv:.4f}" + ("  ★ TIẾP XÚC TẠI w*!" if hit else "")
            g.add(stage_text(st, col, size=20).move_to([0, 2.95, 0]))
            return g

        ell_dyn = always_redraw(make_risk_ellipse)
        self.add(ell_dyn)
        self.play(c_tr.animate.set_value(RISK_STAR), run_time=11.0, rate_func=smooth)

        w_dot = Dot(ptw(W_STAR[0], W_STAR[1]), radius=0.11, color=GOLD)
        w_ring = Circle(radius=0.22, color=GOLD, stroke_width=3.2).move_to(ptw(W_STAR[0], W_STAR[1]))
        w_lbl = Text(f"w*({W_STAR[0]:.2f}, {W_STAR[1]:.2f})", font=SANS, font_size=18, color=GOLD).next_to(w_dot, UR, buff=0.16)
        self.play(GrowFromCenter(w_dot), Create(w_ring), FadeIn(w_lbl), run_time=1.8)
        self.wait(20.5)

        self.remove(ell_dyn)
        self.play(FadeOut(Group(cap4, card4, wx, wy, lx, ly, simp, e_a, e_b, lbl_s, w_dot, w_ring, w_lbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Tôpô thực & Sự tồn tại nghiệm", color=MINT, size=25, y=3.65)
        summary = badge_box([
            ("1. Hình cầu mở B(x, ε) phân định phần trong int(S) và biên ∂S.", CYAN, 22),
            ("2. Tập đóng chứa mọi giới hạn dãy hội tụ x⁽ᵏ⁾ → x* ∈ S.", GOLD, 22),
            ("3. Heine–Borel: trong ℝⁿ, Compact ⇔ Đóng + Bị chặn.", LAVENDER, 22),
            ("4. Weierstrass: hàm liên tục trên tập compact LUÔN có min & max!", MINT, 21),
            ("• Bài học 00-03-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 21),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
