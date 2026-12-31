"""Manim 3D-neon reel (>= 3 min): Quasiconvex Overview — sqrt(|x|), Sublevel Sets & Bisection Method.
Lesson: 03-04 Quasiconvex Functions (optimization-for-data-science-self-learning).
"""
import math
import numpy as np
from manim import *
from topo_studio import (
    SERIF, SANS, CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY,
    make_starfield, gradient_serif, view_caption, make_projection_stage,
)

# ── Verified mathematics from lesson 03-04 ───────────────────────────────────
def f_sqrt_abs(x):
    return math.sqrt(abs(x))

assert abs(f_sqrt_abs(0.0) - 0.0) < 1e-9
assert abs(f_sqrt_abs(4.0) - 2.0) < 1e-9
assert abs(f_sqrt_abs(2.0) - math.sqrt(2.0)) < 1e-9
assert f_sqrt_abs(2.0) > 0.5 * (f_sqrt_abs(0.0) + f_sqrt_abs(4.0))  # 1.414 > 1.0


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


class OptQuasiconvexOverview(Scene):
    def construct(self):
        stars = make_starfield(90, seed=340)
        self.add(stars)

        tag = Text("CHƯƠNG 03 · 03-04 TỔNG QUAN HÀM GIẢ LỒI", font=SANS, font_size=21, color=TEAL).move_to([0, 6.75, 0])
        title = gradient_serif("Hàm Giả Lồi (Quasiconvex)", size=44, colors=(CYAN, LAVENDER, PINK), y=5.75)
        title2 = gradient_serif("Tập Mức Dưới Lồi · Thuật Toán Chia Đôi", size=33, colors=(GOLD, CORAL, PINK), y=4.95)
        stage = make_projection_stage(size=5.8, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        def pt1(x, y):
            return np.array([x * 0.56, -1.35 + y * 1.65, 0.0])

        ax1_x = Arrow(pt1(-4.6, 0), pt1(4.6, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        ax1_y = Arrow(pt1(0, -0.4), pt1(0, 2.55), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        xs1 = np.linspace(-4.3, 4.3, 200)
        c_sq = VMobject(color=CYAN, stroke_width=4.6).set_points_smoothly([pt1(x, math.sqrt(abs(x))) for x in xs1])
        g_sq = VMobject(color=CYAN, stroke_width=11.0, stroke_opacity=0.15).set_points_smoothly([pt1(x, math.sqrt(abs(x))) for x in xs1])
        lsq = Text("f(x) = √|x|", font=SANS, font_size=20, color=CYAN).move_to(pt1(-2.8, 2.25))
        base1 = VGroup(ax1_x, ax1_y, g_sq, c_sq, lsq)

        # ══════════════════════════════════════════════════════════════════
        # ACT 1 (~44s): Sublevel Set Scanner on f(x) = sqrt(|x|)
        # ══════════════════════════════════════════════════════════════════
        cap1 = view_caption("Ví dụ bài học · Mọi tập mức dưới S_α = [−α², α²] đều là tập lồi!", color=MINT, size=21, y=4.08)
        card1 = badge_box([
            ("Định nghĩa Hàm Giả lồi trên f(x) = √|x|:", GOLD, 22),
            ("• Với α < 0:  S_α = ∅  (tập rỗng — luôn lồi).", WHITE, 21),
            ("• Với α ≥ 0:  S_α = {x : √|x| ≤ α} = [−α², α²]  (đoạn đóng lồi!).", MINT, 21),
            ("• Quét mọi độ cao α: phần dưới nhát cắt KHÔNG BAO GIỜ bị tách đôi!", CYAN, 20),
        ], y=-4.85, h=2.65, accent=MINT)

        self.play(
            FadeIn(tag), FadeIn(title), FadeIn(title2), FadeIn(cap1),
            FadeIn(stage), FadeIn(base1), FadeIn(card1), run_time=2.2,
        )

        al_tr = ValueTracker(-0.2)

        def make_sublevel():
            a = al_tr.get_value()
            h_line = DashedLine(pt1(-4.4, a), pt1(4.4, a), color=GOLD, stroke_width=3.2)
            if a < 0:
                seg = Line(pt1(0, 0), pt1(0.001, 0), color=MINT, stroke_width=0.1, stroke_opacity=0.0)
                dl = Dot(pt1(0, 0), radius=0.001, color=MINT).set_opacity(0)
                dr = Dot(pt1(0, 0), radius=0.001, color=MINT).set_opacity(0)
                read = Text(f"α = {a:+.2f} < 0   ⇒   S_α = ∅  (tập lồi ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(5.15).move_to([0, -2.25, 0])
            else:
                r = min(4.3, a * a)
                seg = Line(pt1(-r, 0), pt1(r, 0), color=MINT, stroke_width=8.5)
                dl = Dot(pt1(-r, a), radius=0.09, color=GOLD)
                dr = Dot(pt1(r, a), radius=0.09, color=GOLD)
                read = Text(f"α = {a:.2f}  ⇒  S_α = [−{a*a:.2f}, +{a*a:.2f}]  (1 đoạn lồi ✓)", font=SANS, font_size=19, color=MINT).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(h_line, seg, dl, dr, read)

        sub_obj = always_redraw(make_sublevel)
        self.add(sub_obj)
        self.play(al_tr.animate.set_value(2.0), run_time=16.0, rate_func=smooth)
        self.wait(3.5)
        self.play(al_tr.animate.set_value(0.5), run_time=10.0, rate_func=smooth)
        self.play(al_tr.animate.set_value(1.85), run_time=9.0, rate_func=smooth)
        self.wait(2.5)

        self.remove(sub_obj)
        self.play(FadeOut(Group(cap1, card1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 2 (~42s): Why sqrt(|x|) is NOT Convex (Chord Test at x=0, y=4)
        # ══════════════════════════════════════════════════════════════════
        cap2 = view_caption("Kiểm chứng · √|x| KHÔNG LỒI (nhô lên trên dây cung tại z = 2)", color=CORAL, size=21, y=4.08)
        card2 = badge_box([
            ("Ví dụ bài học · Chọn x = 0, y = 4, θ = 0.5 (trung điểm z = 2):", GOLD, 21),
            ("• Giá trị hàm:     f(2) = √2 ≈ 1.414.", CORAL, 21),
            ("• Giá trị dây cung: 0.5·f(0) + 0.5·f(4) = 0.5(0) + 0.5(2) = 1.000.", GOLD, 21),
            ("• Vì 1.414 > 1.000 → VI PHẠM tính lồi, nhưng vẫn chỉ có 1 đáy x*=0!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=CORAL)
        self.play(FadeIn(cap2), FadeIn(card2), run_time=1.4)

        ch_line = Line(pt1(0, 0), pt1(4, 2), color=GOLD, stroke_width=4.0)
        d0 = Dot(pt1(0, 0), radius=0.09, color=GOLD)
        d4 = Dot(pt1(4, 2), radius=0.09, color=GOLD)
        self.play(Create(ch_line), FadeIn(d0), FadeIn(d4), run_time=1.4)

        th_q = ValueTracker(0.05)

        def make_bulge():
            th = th_q.get_value()
            z = 4.0 * th
            fz = math.sqrt(z)
            cz = 2.0 * th
            pf = pt1(z, fz)
            pc = pt1(z, cz)
            hit = abs(z - 2.0) < 0.08
            col = CORAL if fz > cz + 0.02 else GOLD
            bar = Line(pc, pf, color=col, stroke_width=4.8)
            df = Dot(pf, radius=0.10, color=CORAL)
            dc = Dot(pc, radius=0.09, color=GOLD)
            read = Text(f"z={z:.2f}  ·  f(z)={fz:.3f}  >  dây cung={cz:.3f}  [KHÔNG LỒI ✗]", font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(bar, df, dc, read)

        bulge_obj = always_redraw(make_bulge)
        self.add(bulge_obj)
        self.play(th_q.animate.set_value(0.5), run_time=10.5, rate_func=smooth)
        blbl = Text("1.414 > 1.0 ✗", font=SANS, font_size=18, color=CORAL).next_to(pt1(2.0, math.sqrt(2)), UP, buff=0.14)
        self.play(FadeIn(blbl), run_time=0.8)
        self.wait(4.5)
        self.play(th_q.animate.set_value(0.95), run_time=9.0, rate_func=smooth)
        self.play(th_q.animate.set_value(0.5), run_time=8.5, rate_func=smooth)
        self.wait(3.5)

        self.remove(bulge_obj)
        self.play(FadeOut(Group(cap2, card2, ch_line, d0, d4, blbl)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 3 (~42s): Bisection Method on Sublevel Sets S_t != empty
        # ══════════════════════════════════════════════════════════════════
        cap3 = view_caption("Giải tối ưu hàm giả lồi · Thuật toán Chia Đôi (Bisection)", color=LAVENDER, size=22, y=4.08)
        card3 = badge_box([
            ("Chặt đôi khoảng [l, u] chứa p* bằng bài toán khả thi lồi S_t ≠ ∅:", GOLD, 21),
            ("• Thử ngưỡng giữa t = (l + u)/2: kiểm tra ∃x sao cho f(x) ≤ t.", CYAN, 20),
            ("• Nếu S_t ≠ ∅ ⇒ hạ trần u := t;  nếu S_t = ∅ ⇒ nâng sàn l := t.", MINT, 20),
            ("• Đạt độ chính xác ε chỉ sau ⌈log₂((u − l)/ε)⌉ bước cực nhanh!", WHITE, 20),
        ], y=-4.85, h=2.65, accent=LAVENDER)
        self.play(FadeIn(cap3), FadeIn(card3), run_time=1.4)

        l_tr = ValueTracker(-0.4)
        u_tr = ValueTracker(2.2)

        def make_bisect():
            lv = l_tr.get_value()
            uv = u_tr.get_value()
            tv = 0.5 * (lv + uv)
            band = Rectangle(width=5.1, height=max(0.06, (uv - lv) * 1.65), fill_color=LAVENDER, fill_opacity=0.22, stroke_width=0).move_to([0, -1.35 + tv * 1.65, 0])
            lu = Line(pt1(-4.4, uv), pt1(4.4, uv), color=CYAN, stroke_width=3.2)
            ll = Line(pt1(-4.4, lv), pt1(4.4, lv), color=CORAL, stroke_width=3.2)
            lt = DashedLine(pt1(-4.4, tv), pt1(4.4, tv), color=GOLD, stroke_width=3.6)
            feas = tv >= 0.0
            st = "S_t ≠ ∅ → hạ u" if feas else "S_t = ∅ → nâng l"
            read = Text(f"[l, u] = [{lv:+.2f}, {uv:+.2f}]  ·  t = {tv:+.2f}  ({st})", font=SANS, font_size=19, color=MINT if feas else CORAL).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(band, lu, ll, lt, read)

        bi_obj = always_redraw(make_bisect)
        self.add(bi_obj)
        # 5 explicit bisection steps converging to p* = 0.0
        steps = [(-0.4, 0.9), (-0.4, 0.25), (-0.075, 0.25), (-0.075, 0.0875), (-0.075, 0.00625)]
        for nl, nu in steps:
            self.wait(2.2)
            self.play(l_tr.animate.set_value(nl), u_tr.animate.set_value(nu), run_time=4.8, rate_func=smooth)
        self.wait(3.8)

        self.remove(bi_obj)
        self.play(FadeOut(Group(cap3, card3, base1)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 4 (~34s): Counter-example — Twin Valleys g(x) = (x^2 - 1)^2
        # ══════════════════════════════════════════════════════════════════
        cap4 = view_caption("Phản ví dụ · Hai thung lũng g(x) = (x² − 1)² KHÔNG giả lồi!", color=CORAL, size=21, y=4.08)
        card4 = badge_box([
            ("Tại sao hàm hai đáy g(x) = (x² − 1)² thất bại?", GOLD, 22),
            ("• Khi α ≥ 1: S_α là một đoạn liền duy nhất.", WHITE, 21),
            ("• Khi 0 < α < 1: S_α BỊ XÉ THÀNH 2 ĐẢO RỜI RẠC quanh x = ±1!", CORAL, 21),
            ("• Hợp của 2 đoạn rời nhau KHÔNG LỒI → g không phải hàm giả lồi ✗", PINK, 20),
        ], y=-4.85, h=2.65, accent=CORAL)

        def pt4(x, y):
            return np.array([x * 1.35, -1.35 + y * 1.30, 0.0])

        xs4 = np.linspace(-1.58, 1.58, 160)
        c_dw = VMobject(color=CORAL, stroke_width=4.6).set_points_smoothly([pt4(x, (x * x - 1.0) ** 2) for x in xs4])
        ax4 = Arrow(pt4(-1.9, 0), pt4(1.9, 0), buff=0, color=WHITE, stroke_opacity=0.35, stroke_width=2.0)
        base4 = VGroup(ax4, c_dw)
        self.play(FadeIn(cap4), FadeIn(card4), FadeIn(base4), run_time=1.4)

        a4_tr = ValueTracker(1.55)

        def make_split():
            a = a4_tr.get_value()
            hl = DashedLine(pt4(-1.85, a), pt4(1.85, a), color=GOLD, stroke_width=3.2)
            r_out = math.sqrt(1.0 + math.sqrt(max(0.0, a)))
            if a >= 1.0:
                s1 = Line(pt4(-r_out, 0), pt4(r_out, 0), color=MINT, stroke_width=8.0)
                s2 = Line(pt4(0, 0), pt4(0.001, 0), color=MINT, stroke_width=0.1, stroke_opacity=0)
                col = MINT
                st = "1 đoạn liền"
            else:
                r_in = math.sqrt(max(0.0, 1.0 - math.sqrt(max(0.0, a))))
                s1 = Line(pt4(-r_out, 0), pt4(-r_in, 0), color=CORAL, stroke_width=8.5)
                s2 = Line(pt4(r_in, 0), pt4(r_out, 0), color=CORAL, stroke_width=8.5)
                col = CORAL
                st = "BỊ TÁCH 2 ĐẢO ✗ (KHÔNG LỒI!)"
            read = Text(f"α = {a:.2f}   ⇒   S_α: {st}", font=SANS, font_size=19, color=col).scale_to_fit_width(5.2).move_to([0, -2.25, 0])
            return VGroup(hl, s1, s2, read)

        sp_obj = always_redraw(make_split)
        self.add(sp_obj)
        self.play(a4_tr.animate.set_value(0.25), run_time=14.0, rate_func=smooth)
        self.wait(3.5)
        self.play(a4_tr.animate.set_value(1.45), run_time=8.5, rate_func=smooth)
        self.play(a4_tr.animate.set_value(0.35), run_time=5.5, rate_func=smooth)

        self.remove(sp_obj)
        self.play(FadeOut(Group(cap4, card4, base4)), run_time=1.0)

        # ══════════════════════════════════════════════════════════════════
        # ACT 5 (~24s): Closing Synthesis
        # ══════════════════════════════════════════════════════════════════
        cap5 = view_caption("Tóm tắt cốt lõi · Thế giới Hàm Giả Lồi", color=MINT, size=24, y=3.65)
        summary = badge_box([
            ("• Định nghĩa:     dom f lồi và mọi S_α = {x : f(x) ≤ α} đều lồi.", CYAN, 21),
            ("• Quan hệ bao:    Mọi hàm lồi đều giả lồi (vd √|x| giả lồi nhưng không lồi).", GOLD, 20),
            ("• Trực giác 1D:   Chỉ đơn điệu hoặc có 1 đáy duy nhất (unimodal).", MINT, 21),
            ("• Chia đôi:       Giải chính xác sau ⌈log₂((u−l)/ε)⌉ bài toán khả thi lồi!", LAVENDER, 20),
            ("• Bài học 03-04 · Tối ưu hóa cho Khoa học Dữ liệu.", WHITE, 20),
        ], y=0.2, w=8.2, h=4.6, accent=MINT)

        self.play(FadeOut(stage), FadeIn(cap5), FadeIn(summary, scale=0.95), run_time=2.0)
        self.wait(21.0)
        self.play(FadeOut(Group(tag, title, title2, cap5, summary)), run_time=1.2)
