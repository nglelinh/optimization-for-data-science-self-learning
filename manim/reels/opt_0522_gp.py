"""Manim 3D-neon reel (>= 3 min): Geometric Programming (GP) — Posynomials, Log Transform & AM-GM Box.
Lesson: 05-02-02 Geometric Programming (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
    rot_matrix,
)

# ── Verified mathematics from lesson 05-02-02 ────────────────────────────────
# Open-top box: max w*h*d  s.t.  w*d + 2*w*h + 2*h*d <= 12,  w, h, d > 0
# By AM-GM: 12 >= 3 * (4 * (w*h*d)^2)^(1/3) -> V = w*h*d <= 4
# Optimal: w* = 2, d* = 2, h* = 1, V* = 4, area = 2*2 + 2*2*1 + 2*1*2 = 12
w_star, d_star, h_star = 2.0, 2.0, 1.0
assert w_star * d_star + 2 * w_star * h_star + 2 * h_star * d_star == 12.0
assert w_star * d_star * h_star == 4.0
# Log-sum-exp at y* = (log 2, log 1, log 2):
lse_val = math.log((1 / 12) * math.exp(math.log(2) + math.log(2)) + (1 / 6) * math.exp(math.log(2)) + (1 / 6) * math.exp(math.log(2)))
assert abs(lse_val) < 1e-12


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


class OptGeomProg(Scene):
    def construct(self):
        stars = make_starfield(90, seed=522)
        self.add(stars)

        tag = Text("CHƯƠNG 05 · BÀI 05-02-02", font=SANS, font_size=22, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Quy Hoạch Hình Học (GP)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Đơn Thức Dương · Đổi Biến Log-Sum-Exp", size=30, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~40s): 3D Open-Top Box Morphing Under Area <= 12
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · Hộp không nắp thể tích cực đại (S ≤ 12)", color=CYAN, size=22, y=4.08)
        card1 = badge_box([
            ("Bài toán thiết kế hộp:  max w·h·d   s.t.   wd + 2wh + 2hd ≤ 12:", GOLD, 20),
            ("• Biến đổi kích thước (w, d, h) sao cho tổng diện tích luôn = 12.", WHITE, 20),
            ("• Hộp quá dẹt hoặc quá cao đều làm thể tích V = w·h·d giảm mạnh!", CORAL, 20),
            ("• Cân bằng tối ưu: w* = 2, d* = 2, h* = 1  ⇒  V* = 4 ✓", MINT, 20),
        ], y=-4.85, h=2.65, accent=CYAN)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(card1), run_time=2.2,
        )

        # Sweep w (= d) from 0.85 to 3.10 with h = (12 - w^2)/(4w), while rotating 3D box
        w_tr = ValueTracker(0.90)
        az_tr = ValueTracker(0.55)

        def make_box_3d():
            w = w_tr.get_value()
            d = w
            h = max(0.15, (12.0 - w * d) / (2.0 * (w + d)))
            vol = w * d * h
            at_opt = abs(w - 2.0) < 0.08
            col = GOLD if at_opt else CYAN
            az = az_tr.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            hw, hd, hh = w * 0.42, d * 0.42, h * 0.42
            corners = np.array([
                [-hw, -hd, -hh], [hw, -hd, -hh], [hw, hd, -hh], [-hw, hd, -hh],
                [-hw, -hd, hh], [hw, -hd, hh], [hw, hd, hh], [-hw, hd, hh],
            ])
            rot = corners @ R.T
            p2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
            g = VGroup()
            # Base rectangle filled
            g.add(Polygon(p2[0], p2[1], p2[2], p2[3], fill_color=TEAL, fill_opacity=0.28, stroke_color=col, stroke_width=3.2))
            # 4 vertical edges + top rim (open top)
            for i in range(4):
                g.add(Line(p2[i], p2[i + 4], color=col, stroke_width=3.2))
                g.add(Line(p2[4 + i], p2[4 + (i + 1) % 4], color=col, stroke_width=3.2))
            g.add(fit_readout(f"w=d={w:.2f}, h={h:.2f}  ·  V = {vol:.3f}  {'✓ MAX=4' if at_opt else ''}", col))
            return g

        box_obj = always_redraw(make_box_3d)
        self.add(box_obj)
        self.play(
            w_tr.animate.set_value(3.05),
            az_tr.animate.set_value(0.55 + 2.0 * math.pi),
            run_time=15.0, rate_func=smooth,
        )
        self.play(
            w_tr.animate.set_value(2.00),
            az_tr.animate.set_value(0.55 + 3.5 * math.pi),
            run_time=11.0, rate_func=smooth,
        )
        self.wait(3.5)
        self.play(
            w_tr.animate.set_value(1.30),
            az_tr.animate.set_value(0.55 + 4.2 * math.pi),
            run_time=4.0, rate_func=smooth,
        )
        self.play(
            w_tr.animate.set_value(2.00),
            az_tr.animate.set_value(0.55 + 5.0 * math.pi),
            run_time=4.5, rate_func=smooth,
        )
        self.wait(1.0)
        self.remove(box_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Log Transform x = exp(y) (Non-Convex -> Convex LSE)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Bước 2 · Phép đổi biến logarit y = log(x): Phi lồi → Lồi!", color=GOLD, size=22, y=4.08)
        card2 = badge_box([
            ("Đặt w = eʸ¹, h = eʸ², d = eʸ³  (mọi biến gốc dương chặt):", GOLD, 20),
            ("• Đơn thức dương  c·xᵃ  →  hàm mũ lồi  eᵃᵀʸ⁺ᵇ.", CYAN, 20),
            ("• Đa thức dương ≤ 1  →  Log-Sum-Exp:  log(∑ eᵃₖᵀʸ⁺ᵇₖ) ≤ 0 (LỒI!).", MINT, 19),
            ("• Ràng buộc đẳng thức phải là Monomial (để log ra affine aᵀy + b = 0).", LAVENDER, 19),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        # Morph boundary of (1/12)*w*d + (1/6)*w + (1/6)*d = 1 (at h=1) from (w,d) space to (y1,y3)=(log w, log d) space
        morph_tr = ValueTracker(0.0)

        def make_morph():
            lam = morph_tr.get_value()
            # Curve w*d + 2*w + 2*d = 12 => d = (12 - 2w)/(w + 2) for w in [0.4, 4.5]
            ws = np.linspace(0.45, 4.5, 45)
            ds = (12.0 - 2.0 * ws) / (ws + 2.0)
            pts = []
            for w, d in zip(ws, ds):
                # Original coords mapped to stage: (w-2)*0.75, (d-2)*0.75
                ox, oy = (w - 2.0) * 0.75, (d - 2.0) * 0.75
                # Log coords mapped to stage: (log(w) - log(2))*1.6, (log(d) - log(2))*1.6
                lx, ly = (math.log(w) - math.log(2.0)) * 1.6, (math.log(d) - math.log(2.0)) * 1.6
                px = (1 - lam) * ox + lam * lx
                py = 0.35 + (1 - lam) * oy + lam * ly
                if abs(px) <= 2.65 and -2.2 <= py <= 2.9:
                    pts.append(np.array([px, py, 0.0]))
            col = MINT if lam > 0.7 else (CORAL if lam < 0.3 else CYAN)
            curve = VMobject(color=col, stroke_width=4.0).set_points_smoothly(pts)
            dp = Dot([0, 0.35, 0], radius=0.11, color=GOLD)
            lbl = Text("(w*,d*)=(2,2)" if lam < 0.5 else "(y₁*,y₃*)=(ln2,ln2)", font=SANS, font_size=16, color=GOLD).next_to(dp, UP + RIGHT, buff=0.10)
            status = "MIỀN GỐC (w, d) · PHI LỒI" if lam < 0.3 else ("MIỀN LOG (y₁, y₃) · LỒI 100% ✓" if lam > 0.7 else "ĐANG BIẾN ĐỔI y = log(x)...")
            read = fit_readout(f"λ = {lam:.2f}  ·  {status}", col)
            return VGroup(curve, dp, lbl, read)

        morph_obj = always_redraw(make_morph)
        self.add(morph_obj)
        self.wait(2.5)
        self.play(morph_tr.animate.set_value(1.0), run_time=14.0, rate_func=smooth)
        self.wait(5.0)
        self.play(morph_tr.animate.set_value(0.0), run_time=8.0, rate_func=smooth)
        self.play(morph_tr.animate.set_value(1.0), run_time=8.5, rate_func=smooth)
        self.wait(2.5)
        self.remove(morph_obj)
        self.play(FadeOut(Group(cap2, card2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): AM-GM Balance of the 3 Area Terms (wd, 2wh, 2hd)
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Bước 3 · Cân bằng AM-GM:  wd = 2wh = 2hd = 4", color=MINT, size=22, y=4.08)
        card3 = badge_box([
            ("Bất đẳng thức AM-GM cho 3 đơn thức diện tích dương:", GOLD, 21),
            ("• 12 ≥ wd + 2wh + 2hd ≥ 3·∛(4·(whd)²)  ⇒  V = whd ≤ 4.", CYAN, 20),
            ("• Dấu bằng xảy ra khi 3 số hạng BẰNG NHAU: wd = 2wh = 2hd = 4.", MINT, 20),
            ("• Khôi phục nghiệm: h* = 4/(wd) = 1,  w* = 2,  d* = 2.", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=MINT)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        bal_tr = ValueTracker(0.35)

        def make_amgm_bars():
            r = bal_tr.get_value()  # r in [0.25, 0.85], optimal at 0.50? Let's parameterize w = 1.1 + 1.8*r
            w = 1.0 + 2.0 * r  # r=0.5 -> w=2.0
            d = w
            h = (12.0 - w * d) / (2.0 * (w + d))
            t1 = w * d
            t2 = 2.0 * w * h
            t3 = 2.0 * h * d
            vol = w * d * h
            at_opt = abs(w - 2.0) < 0.08
            col = GOLD if at_opt else CYAN
            xs = [-1.55, 0.0, 1.55]
            vals = [t1, t2, t3]
            names = ["wd", "2wh", "2hd"]
            cols = [CYAN, MINT, LAVENDER]
            g = VGroup()
            y0 = -1.25
            for cx, val, nm, bc in zip(xs, vals, names, cols):
                bh = max(0.15, (val / 8.0) * 3.0)
                rect = Rectangle(width=0.95, height=bh, fill_color=bc, fill_opacity=0.65, stroke_color=bc, stroke_width=2.5).move_to([cx, y0 + bh / 2.0, 0])
                tl = Text(f"{nm}={val:.2f}", font=SANS, font_size=16, color=WHITE).next_to(rect, UP, buff=0.08)
                g.add(rect, tl)
            g.add(fit_readout(f"Tổng = 12.00  ·  Thể tích V = {vol:.3f}  {'✓ CÂN BẰNG 4=4=4' if at_opt else ''}", col))
            return g

        bar_obj = always_redraw(make_amgm_bars)
        self.add(bar_obj)
        self.play(bal_tr.animate.set_value(0.90), run_time=13.5, rate_func=smooth)
        self.play(bal_tr.animate.set_value(0.50), run_time=11.0, rate_func=smooth)
        self.wait(4.5)
        self.play(bal_tr.animate.set_value(0.15), run_time=5.0, rate_func=smooth)
        self.play(bal_tr.animate.set_value(0.50), run_time=5.0, rate_func=smooth)
        self.wait(1.5)
        self.remove(bar_obj)
        self.play(FadeOut(Group(cap3, card3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~38s): 3D Neon Log-Sum-Exp Convex Surface
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Bản đồ 3D · Mặt lồi Log-Sum-Exp trong không gian logarit", color=LAVENDER, size=22, y=4.08)
        card4 = badge_box([
            ("Tại sao Log-Sum-Exp là trái tim của GP?", GOLD, 21),
            ("• f̃(y) = log(∑ exp(aₖᵀy + bₖ)) luôn trơn và lồi trên toàn ℝⁿ.", CYAN, 20),
            ("• Thiết kế mạch VLSI, định cỡ ống dẫn, điều khiển công suất RF.", MINT, 20),
            ("• CVXPY hỗ trợ GP trực tiếp qua tham số gp=True!", LAVENDER, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        az_tr2 = ValueTracker(0.25)
        th_r = np.linspace(0, 2 * math.pi, 44, endpoint=False)
        lse_rings = [
            np.column_stack([
                r * np.cos(th_r),
                r * np.sin(th_r),
                np.full_like(th_r, 0.45 * r * r - 1.1),
            ])
            for r in (0.6, 1.2, 1.8)
        ]

        def make_lse_3d():
            az = az_tr2.get_value()
            R = rot_matrix(elev=1.08, azim=az)
            g = VGroup()
            for pts3, col in zip(lse_rings, (MINT, CYAN, LAVENDER)):
                rot = pts3 @ R.T
                pts2 = [np.array([p[0] * 0.92, 0.35 + p[1] * 0.92, 0.0]) for p in rot]
                pts2.append(pts2[0])
                g.add(VMobject(color=col, stroke_width=3.5, stroke_opacity=0.82).set_points_smoothly(pts2))
            orot = np.array([0.0, 0.0, -1.1]) @ R.T
            op2 = np.array([orot[0] * 0.92, 0.35 + orot[1] * 0.92, 0.0])
            g.add(Dot(op2, radius=0.12, color=GOLD))
            g.add(Circle(radius=0.24, color=GOLD, stroke_width=2.5).move_to(op2))
            return g

        lse_3d = always_redraw(make_lse_3d)
        self.add(lse_3d)
        self.play(az_tr2.animate.set_value(0.25 + 4.0 * math.pi), run_time=31.0, rate_func=linear)
        self.wait(3.6)
        self.remove(lse_3d)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Quy hoạch Hình học (GP)", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Monomial: c·x₁ᵃ¹⋯xₙᵃⁿ (c>0);  Posynomial: tổng các monomial.", GOLD, 20),
            ("• Dạng chuẩn GP:  min f₀(x)  s.t.  fᵢ(x) ≤ 1 (posyn.),  hⱼ(x) = 1 (monom.).", CYAN, 19),
            ("• Đổi biến yᵢ = log(xᵢ): biến đổi tương đương sang bài toán LỒI.", MINT, 20),
            ("• Ví dụ hộp 05-02-02:  w* = 2, d* = 2, h* = 1  ⇒  V* = 4.", LAVENDER, 20),
            ("• Bài học 05-02-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
