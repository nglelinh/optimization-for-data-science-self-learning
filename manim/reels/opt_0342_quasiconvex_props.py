"""Manim 3D-neon reel (>= 3 min): Basic Properties of Quasiconvex Functions — Modified Jensen, 3 Shapes & Plateau Pitfall.
Lesson: 03-04-02 Basic Properties of Quasiconvex Functions (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-04-02 ────────────────────────────────
X_L, Y_R = 1.0, math.exp(2.0)
Z_MID = 0.5 * (X_L + Y_R)
assert abs(Y_R - 7.389056) < 1e-4
assert abs(Z_MID - 4.194528) < 1e-4
assert abs(math.log(Z_MID) - 1.433781) < 1e-4
assert math.log(Z_MID) > 1.0  # fails standard Jensen
assert math.log(Z_MID) <= 2.0  # passes modified Jensen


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


class OptQuasiconvexProps(Scene):
    def construct(self):
        stars = make_starfield(90, seed=342)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-04-02 TÍNH CHẤT HÀM GIẢ LỒI", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Bất Đẳng Thức Jensen Biến Đổi", size=41, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Trần Max · 3 Dạng 1D · Bẫy Vùng Bằng Phẳng", size=31, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~48s): Worked Example — Standard vs Modified Jensen on ln(x)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · ln(x) trên [1, e²]: trượt dây cung nhưng qua trần max!", color=MINT, size=20, y=4.08)
        card1 = badge_box([
            ("Thử x = 1 (f=0), y = e² ≈ 7.389 (f=2), trung điểm z = 4.195:", GOLD, 21),
            ("• f(z) = ln(4.195) ≈ 1.434.", WHITE, 21),
            ("• Jensen thường:  1.434 > 1.000 (trung bình) → VI PHẠM (không lồi ✗).", CORAL, 20),
            ("• Jensen biến đổi: 1.434 ≤ max(0, 2) = 2.000 → THỎA MÃN (giả lồi ✓).", MINT, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        def pt1(x, y):
            return np.array([-2.35 + x * 0.62, -1.25 + y * 1.65, 0.0])

        ax1_x = Arrow(pt1(0, 0), pt1(8.0, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -0.4), pt1(0, 2.5), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs1 = np.linspace(0.65, 7.6, 140)
        c_ln = VMobject(color=CYAN, stroke_width=4.6).set_points_smoothly([pt1(x, math.log(x)) for x in xs1])
        chord_std = Line(pt1(1.0, 0.0), pt1(Y_R, 2.0), color=CORAL, stroke_width=3.6)
        ceil_mod = Line(pt1(1.0, 2.0), pt1(Y_R, 2.0), color=MINT, stroke_width=4.0)
        l_std = Text("Dây cung (Jensen thường)", font=SANS, font_size=16, color=CORAL).move_to(pt1(4.9, 0.72))
        l_mod = Text("Trần max{f(x), f(y)} = 2", font=SANS, font_size=17, color=MINT).move_to(pt1(3.8, 2.25))
        base1 = VGroup(ax1_x, ax1_y, c_ln, chord_std, ceil_mod, l_std, l_mod)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        th_tr = ValueTracker(0.05)

        def make_mj_probe():
            th = th_tr.get_value()
            z = (1.0 - th) * 1.0 + th * Y_R
            fz = math.log(z)
            cz = 2.0 * th
            pf = pt1(z, fz)
            pc = pt1(z, cz)
            pm = pt1(z, 2.0)
            bar_fail = Line(pc, pf, color=CORAL, stroke_width=4.2)
            bar_ok = Line(pf, pm, color=MINT, stroke_width=3.6)
            df = Dot(pf, radius=0.10, color=GOLD if abs(th - 0.5) < 0.04 else CYAN)
            read = Text(f"z={z:.2f} · f(z)={fz:.3f} > {cz:.2f} (✗)  nhưng  ≤ 2.00 (✓)", font=SANS, font_size=18, color=MINT).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(bar_fail, bar_ok, df, read)

        mj_obj = always_redraw(make_mj_probe)
        self.add(mj_obj)
        self.play(th_tr.animate.set_value(0.5), run_time=12.0, rate_func=smooth)
        lmid = Text("1.434 ≤ 2.0 ✓", font=SANS, font_size=18, color=GOLD).next_to(pt1(Z_MID, math.log(Z_MID)), UP + LEFT, buff=0.10)
        self.play(FadeIn(lmid), run_time=0.8)
        self.wait(5.0)
        self.play(th_tr.animate.set_value(0.95), run_time=10.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.08), run_time=9.5, rate_func=smooth)
        self.play(th_tr.animate.set_value(0.5), run_time=6.0, rate_func=smooth)
        self.wait(1.5)

        self.remove(mj_obj)
        self.play(FadeOut(Group(cap1, card1, base1, lmid)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~44s): Three Continuous 1D Quasiconvex Shapes
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Đặc trưng 1D · Đúng 1 trong 3 dạng: Tăng · Giảm · Một Đáy c", color=CYAN, size=21, y=4.08)
        card2 = badge_box([
            ("Hàm liên tục f : ℝ → ℝ là giả lồi ⇔ thuộc 1 trong 3 dạng:", GOLD, 21),
            ("• (1) Không giảm trên toàn miền (vd: ln x, x³).", CYAN, 21),
            ("• (2) Không tăng trên toàn miền (vd: e⁻ˣ).", LAVENDER, 21),
            ("• (3) Giảm với t ≤ c rồi tăng với t ≥ c (đơn đỉnh tại đáy c!).", MINT, 21),
        ], y=-4.85, h=2.65, accent=CYAN)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        def pt2(x, y):
            return np.array([x * 1.15, -0.45 + y * 1.25, 0.0])

        ax2 = Arrow(pt2(-2.2, 0), pt2(2.2, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        self.play(Create(ax2), run_time=0.8)

        mode_tr = ValueTracker(0.0)  # 0=inc, 1=dec, 2=unimodal
        xs2 = np.linspace(-2.0, 2.0, 120)

        def make_3shapes():
            m = mode_tr.get_value()
            if m <= 1.0:
                # Blend non-decreasing (0.5*x + 0.15*x^3) -> non-increasing (-0.5*x - 0.15*x^3)
                w = m
                ys = (1.0 - w) * (0.45 * xs2 + 0.12 * xs2**3) + w * (-0.45 * xs2 - 0.12 * xs2**3)
                col = CYAN if w < 0.5 else LAVENDER
                st = "Dạng 1: Không giảm ✓" if w < 0.5 else "Dạng 2: Không tăng ✓"
                cx = -2.0 if w < 0.5 else 2.0
                cy = float(ys[0] if w < 0.5 else ys[-1])
            else:
                w = m - 1.0
                y_dec = -0.45 * xs2 - 0.12 * xs2**3
                y_uni = 0.65 * np.sqrt(np.abs(xs2 - 0.25)) - 0.6
                ys = (1.0 - w) * y_dec + w * y_uni
                col = MINT if w > 0.5 else LAVENDER
                st = "Dạng 3: Giảm tới c, rồi tăng ✓" if w > 0.5 else "Chuyển sang dạng 1 đáy..."
                cx = 0.25 * w + 2.0 * (1.0 - w)
                cy = float(np.interp(cx, xs2, ys))
            pts = [pt2(x, max(-1.2, min(2.3, y))) for x, y in zip(xs2, ys)]
            crv = VMobject(color=col, stroke_width=4.8).set_points_smoothly(pts)
            dc = Dot(pt2(cx, max(-1.2, min(2.3, cy))), radius=0.11, color=GOLD)
            read = Text(st, font=SANS, font_size=20, color=col).scale_to_fit_width(4.8).move_to([0, -2.25, 0])
            return VGroup(crv, dc, read)

        sh_obj = always_redraw(make_3shapes)
        self.add(sh_obj)
        self.wait(4.0)
        self.play(mode_tr.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(4.5)
        self.play(mode_tr.animate.set_value(2.0), run_time=12.0, rate_func=smooth)
        self.wait(7.5)

        self.remove(sh_obj)
        self.play(FadeOut(Group(cap2, card2, ax2)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~40s): Plateau Pitfall — Local Min != Global Min!
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Cảnh báo quan trọng · Vùng bằng phẳng tạo cực tiểu địa phương giả!", color=CORAL, size=20, y=4.08)
        card3 = badge_box([
            ("Khác biệt sống còn giữa Hàm Lồi và Hàm Giả Lồi:", GOLD, 22),
            ("• Hàm giả lồi có thể có đoạn phẳng ngang f(x) = 0 trên [1, 2]!", CORAL, 20),
            ("• Mọi điểm trong (1, 2) đều là CỰC TIỂU ĐỊA PHƯƠNG (∇f = 0)...", WHITE, 20),
            ("• ...nhưng đáy toàn cục thực sự lại ở x* = 0 với f(0) = −1!", MINT, 20),
        ], y=-4.85, h=2.65, accent=CORAL)

        def pt3(x, y):
            return np.array([-1.55 + x * 1.25, 0.25 + y * 1.45, 0.0])

        def f_plat(x):
            if x < 0.0:
                return x * x - 1.0
            if x < 1.0:
                return x * x - 1.0
            if x <= 2.0:
                return 0.0
            return (x - 2.0) ** 2

        ax3 = Arrow(pt3(-0.9, 0), pt3(3.3, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs3 = np.linspace(-0.7, 3.1, 180)
        c_pl = VMobject(color=LAVENDER, stroke_width=4.6).set_points_smoothly([pt3(x, f_plat(x)) for x in xs3])
        plat_hi = Line(pt3(1.0, 0.0), pt3(2.0, 0.0), color=CORAL, stroke_width=7.5)
        d_glob = Dot(pt3(0.0, -1.0), radius=0.11, color=MINT)
        l_glob = Text("Đáy toàn cục: f(0)=−1", font=SANS, font_size=17, color=MINT).next_to(d_glob, DOWN, buff=0.14)
        l_plat = Text("Bẫy phẳng [1,2]: f=0", font=SANS, font_size=17, color=CORAL).next_to(pt3(1.5, 0.0), UP, buff=0.18)
        base3 = VGroup(ax3, c_pl, plat_hi, d_glob, l_glob, l_plat)
        self.play(FadeIn(cap3), FadeIn(card3), FadeIn(base3), run_time=1.5)

        xp_tr = ValueTracker(2.9)

        def make_ball():
            x = xp_tr.get_value()
            y = f_plat(x)
            stuck = 1.0 <= x <= 2.0
            at_g = abs(x) < 0.08
            col = MINT if at_g else (CORAL if stuck else GOLD)
            p = pt3(x, y)
            dot = Dot(p, radius=0.12, color=col)
            ring = Circle(radius=0.22, color=col, stroke_width=2.8).move_to(p)
            st = "MẮC KẸT CỰC TIỂU ĐỊA PHƯƠNG!" if stuck else ("ĐẠT ĐÁY TOÀN CỤC ✓" if at_g else "Đang trượt xuống...")
            read = Text(f"x={x:.2f}, f(x)={y:+.2f}  ·  {st}", font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(dot, ring, read)

        ball_obj = always_redraw(make_ball)
        self.add(ball_obj)
        self.play(xp_tr.animate.set_value(1.5), run_time=10.5, rate_func=smooth)
        self.wait(4.5)
        self.play(xp_tr.animate.set_value(1.8), run_time=4.5, rate_func=smooth)
        self.play(xp_tr.animate.set_value(1.2), run_time=4.5, rate_func=smooth)
        self.play(xp_tr.animate.set_value(0.0), run_time=9.0, rate_func=smooth)
        self.wait(4.0)

        self.remove(ball_obj)
        self.play(FadeOut(Group(cap3, card3, base3)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~30s): Bump Height Test — Why Modified Jensen Forbids 2 Valleys
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Thử nghiệm đồi giữa · Vượt trần max{f(x), f(y)} là hỏng giả lồi!", color=GOLD, size=20, y=4.08)
        card4 = badge_box([
            ("Cơ chế ngăn chặn 2 thung lũng của Jensen biến đổi:", GOLD, 22),
            ("• Chỉ cần một đỉnh nhỏ nhô cao hơn max{f(x), f(y)} ở giữa [x, y]...", WHITE, 20),
            ("• ...ngay lập tức vi phạm f(θx+(1−θ)y) ≤ max{f(x), f(y)}!", CORAL, 20),
            ("• Nên mọi hàm giả lồi trên ℝ không bao giờ có hai thung lũng tách rời!", MINT, 20),
        ], y=-4.85, h=2.65, accent=GOLD)
        self.play(FadeIn(cap4), FadeIn(card4), run_time=1.4)

        h_tr = ValueTracker(-0.5)
        xs4 = np.linspace(-2.0, 2.0, 120)

        def make_bump():
            h = h_tr.get_value()
            # Curve with endpoints at (-1.5, 0.8), (1.5, 0.8), center bump height h
            ys = 0.35 * xs4**2 + h * np.exp(-2.2 * xs4**2)
            max_end = 0.35 * (1.5**2) + h * math.exp(-2.2 * 2.25)
            mid_v = h
            viol = mid_v > max_end
            col = CORAL if viol else MINT
            pts = [pt2(x, max(-1.0, min(2.3, y))) for x, y in zip(xs4, ys)]
            crv = VMobject(color=col, stroke_width=4.6).set_points_smoothly(pts)
            ceil_l = DashedLine(pt2(-1.5, max_end), pt2(1.5, max_end), color=GOLD, stroke_width=3.2)
            dm = Dot(pt2(0, mid_v), radius=0.105, color=col)
            st = "VƯỢT TRẦN → KHÔNG GIẢ LỒI ✗" if viol else "DƯỚI TRẦN → GIẢ LỒI ✓"
            read = Text(f"f(0)={mid_v:+.2f}  vs  max={max_end:.2f}   [{st}]", font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(crv, ceil_l, dm, read)

        bmp_obj = always_redraw(make_bump)
        self.add(bmp_obj)
        self.play(h_tr.animate.set_value(1.55), run_time=14.0, rate_func=smooth)
        self.wait(2.5)
        self.play(h_tr.animate.set_value(-0.3), run_time=9.5, rate_func=smooth)
        self.wait(1.5)

        self.remove(bmp_obj)
        self.play(FadeOut(Group(cap4, card4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Ba tính chất của Hàm Giả Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Jensen biến đổi: f(θx+(1−θ)y) ≤ max{f(x), f(y)} (nới từ trung bình).", MINT, 20),
            ("• Kiểm chứng ln x: 1.434 > 1.0 (trượt lồi) nhưng ≤ 2.0 (đạt giả lồi ✓).", CYAN, 20),
            ("• Đặc trưng 1D:    Chỉ không giảm, không tăng, hoặc đơn đỉnh tại mốc c.", GOLD, 20),
            ("• Cảnh báo:        Đoạn phẳng ngang tạo cực tiểu địa phương ≠ toàn cục!", CORAL, 20),
            ("• Bài học 03-04-02 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
