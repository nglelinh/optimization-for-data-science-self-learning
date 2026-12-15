from manim import *
import numpy as np

# Cấu hình 9:16 (1080x1920)
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.background_color = "#0B1020"

# Bảng màu cho K = 4 lớp hành động trừu tượng (a1..a4)
C_A1 = "#38BDF8"   # Cyan (hành động chiếm thời lượng lớn)
C_A2 = "#A855F7"   # Tím (hành động thời lượng vừa)
C_A3 = "#F43F5E"   # Đỏ hồng (hành động ngắn / hiếm)
C_A4 = "#FACC15"   # Vàng (hành động vắng mặt trong video)
ACT_COLORS = [C_A1, C_A2, C_A3, C_A4]
ACT_LABELS = ["a₁", "a₂", "a₃", "a₄"]

C_PANEL = "#162038"
C_BORDER = "#334155"
C_MUTED = "#94A3B8"
C_TEXT = "#E2E8F0"
FONT_UI = "Inter"
FONT_MATH = "DejaVu Sans"


class ASOTDeepReel(Scene):
    def construct(self):
        self._t = 0.0
        self.N = 16
        self.K = 4

        # Header cố định (y in [5.8, 7.1]), vùng dưới y in [-8.0, -5.0] giữ sạch
        title = Text("ASOT", font=FONT_UI, weight=BOLD, font_size=64, color=WHITE)
        title.move_to(UP * 6.85)
        self.caption = Text(
            "Phân đoạn hành động không giám sát",
            font=FONT_UI, font_size=26, color=C_A1
        ).next_to(title, DOWN, buff=0.22)

        self.step_play(FadeIn(title, shift=UP * 0.25), FadeIn(self.caption), run_time=1.2)

        # =====================================================================
        # CẢNH 1 (0.0s - 29.0s): BÀI TOÁN KINH ĐIỂN (N KHUNG HÌNH, K HÀNH ĐỘNG)
        # =====================================================================
        frames = self._make_timeline(self.N, y=2.6)
        lbl_N = Text("N khung hình  [N]", font=FONT_UI, font_size=28, color=C_TEXT).next_to(frames, UP, buff=0.45)

        self.step_play(
            FadeIn(lbl_N),
            LaggedStart(*[FadeIn(f, scale=0.8) for f in frames], lag_ratio=0.04),
            run_time=2.2,
        )

        # Quét qua chuỗi khung hình
        scanner = Line(UP * 0.55, DOWN * 0.55, color=C_A4, stroke_width=4).move_to(frames[0])
        self.step_play(Create(scanner), run_time=0.4)
        self.step_play(scanner.animate.move_to(frames[-1]), run_time=3.2, rate_func=linear)
        self.step_play(FadeOut(scanner), run_time=0.4)

        # Hiển thị K = 4 lớp hành động mục tiêu
        action_badges = VGroup(*[
            self._action_badge(ACT_LABELS[j], ACT_COLORS[j]) for j in range(self.K)
        ]).arrange(RIGHT, buff=0.45).move_to(DOWN * 0.2)
        lbl_K = Text("K lớp hành động  [K]", font=FONT_UI, font_size=28, color=C_TEXT).next_to(action_badges, DOWN, buff=0.45)

        self.step_play(
            LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in action_badges], lag_ratio=0.12),
            FadeIn(lbl_K),
            run_time=2.0,
        )

        # Mũi tên hỏi chấm: không nhãn, không thứ tự
        q_arrows = VGroup(*[
            DashedLine(
                frames[idx].get_bottom() + DOWN * 0.1,
                action_badges[j].get_top() + UP * 0.1,
                color=C_MUTED, stroke_width=2,
            )
            for idx, j in [(2, 0), (6, 2), (10, 1), (13, 3)]
        ])
        q_marks = VGroup(*[
            Text("?", font=FONT_UI, weight=BOLD, font_size=32, color=C_A4).move_to(arr.get_center())
            for arr in q_arrows
        ])
        constraints_box = self._info_pill("Không nhãn  •  Không biết thứ tự  •  Có lặp / vắng mặt", y=-2.5)

        self.step_play(Create(q_arrows), FadeIn(q_marks, scale=1.2), run_time=1.8)
        self.step_play(FadeIn(constraints_box, shift=UP * 0.2), run_time=1.2)
        self.pad_to(29.0)

        # =====================================================================
        # CẢNH 2 (29.0s - 57.5s): MÔ HÌNH HÓA VẬN CHUYỂN TỐI ƯU (p, q, T)
        # =====================================================================
        self._set_caption("Mô hình hóa bằng Vận chuyển Tối ưu (OT)", C_A1)
        self.step_play(
            FadeOut(q_arrows), FadeOut(q_marks), FadeOut(constraints_box),
            FadeOut(lbl_N), FadeOut(lbl_K), FadeOut(action_badges),
            frames.animate.move_to(UP * 4.3).scale(0.92),
            run_time=1.6,
        )

        T_init = np.full((self.K, self.N), 0.25)
        mat_cells, mat_group = self._make_matrix_grid(T_init, center=UP * 1.1, cell_w=0.40, cell_h=0.52)

        row_lbls = VGroup(*[
            Text(ACT_LABELS[j], font=FONT_MATH, weight=BOLD, font_size=24, color=ACT_COLORS[j]).next_to(mat_cells[j][0], LEFT, buff=0.22)
            for j in range(self.K)
        ])
        lbl_T = Text("Tᵀ ∈ ℝ₊^(K×N)", font=FONT_MATH, font_size=28, color=WHITE)
        lbl_T.next_to(mat_group, UP, buff=0.35)

        eq_pq = Text(
            "p = (1/N)·1_N ,   q = (1/K)·1_K",
            font=FONT_MATH, font_size=28, color=C_TEXT
        ).move_to(DOWN * 1.65)
        eq_decode = Text(
            "j★(i) = argmax_j  T★[i, j]",
            font=FONT_MATH, weight=BOLD, font_size=30, color=C_A4
        ).move_to(DOWN * 2.85)

        self.step_play(FadeIn(mat_group), FadeIn(row_lbls), FadeIn(lbl_T), run_time=2.0)
        self.step_play(Write(eq_pq), run_time=1.8)

        col_i = 5
        col_box = SurroundingRectangle(
            VGroup(*[mat_cells[j][col_i] for j in range(self.K)]),
            color=C_A4, buff=0.04, stroke_width=3
        )
        soft_demo = [0.10, 0.72, 0.13, 0.05]
        self.step_play(
            Create(col_box),
            *[mat_cells[j][col_i].animate.set_fill(ACT_COLORS[j], opacity=0.15 + 0.85 * soft_demo[j]) for j in range(self.K)],
            run_time=1.8,
        )
        self.step_play(Write(eq_decode), run_time=1.5)
        self.step_play(
            frames[col_i].animate.set_fill(ACT_COLORS[1], opacity=0.95),
            Indicate(mat_cells[1][col_i], color=WHITE),
            run_time=1.4,
        )
        self.step_play(FadeOut(col_box), frames[col_i].animate.set_fill(C_PANEL, opacity=1.0), run_time=0.8)
        self.pad_to(57.5)

        # =====================================================================
        # CẢNH 3 (57.5s - 89.0s): THÀNH PHẦN 1 — KANTOROVICH OT (KOT)
        # =====================================================================
        self._set_caption("1. Khớp thị giác độc lập (Kantorovich OT)", C_A1)
        self.step_play(FadeOut(eq_pq), FadeOut(eq_decode), run_time=0.8)

        eq_ck = Text(
            "Cᵏ[i, j] = 1 − cos(xᵢ, aⱼ)",
            font=FONT_MATH, font_size=30, color=C_TEXT
        ).move_to(DOWN * 1.65)
        eq_kot = Text(
            "min_T  (1 − α) ⟨ Cᵏ, T ⟩",
            font=FONT_MATH, weight=BOLD, font_size=34, color=C_A1
        ).move_to(DOWN * 2.95)

        noisy_seq = [0, 1, 0, 2, 0, 0, 3, 1, 1, 0, 2, 1, 3, 2, 0, 1]
        T_kot = np.full((self.K, self.N), 0.05)
        for i, a in enumerate(noisy_seq):
            T_kot[a, i] = 0.85

        self.step_play(Write(eq_ck), run_time=2.0)
        self.step_play(Write(eq_kot), run_time=1.8)
        self.step_play(
            *self._recolor_matrix(mat_cells, T_kot),
            *[frames[i].animate.set_fill(ACT_COLORS[noisy_seq[i]], opacity=0.95) for i in range(self.N)],
            run_time=2.4,
        )

        jump_marks = VGroup(*[
            Triangle(color=C_A3, fill_color=C_A3, fill_opacity=1).scale(0.09).rotate(PI)
            .next_to(frames[i], UP, buff=0.08)
            for i in range(1, self.N) if noisy_seq[i] != noisy_seq[i - 1]
        ])
        warn_kot = self._info_pill("Khung hình độc lập → Nhiễu & nhảy nhãn liên tục!", y=-4.15, border=C_A3, txt_color=C_A4)
        self.step_play(LaggedStart(*[FadeIn(m, scale=1.3) for m in jump_marks], lag_ratio=0.08), FadeIn(warn_kot), run_time=2.0)
        self.pad_to(89.0)

        # =====================================================================
        # CẢNH 4 (89.0s - 117.5s): MA TRẬN CẤU TRÚC C^v VÀ C^a
        # =====================================================================
        self._set_caption("2. Tiên nghiệm cấu trúc (Gromov-Wasserstein)", C_A2)
        self.step_play(
            FadeOut(jump_marks), FadeOut(warn_kot), FadeOut(eq_ck), FadeOut(eq_kot),
            FadeOut(mat_group), FadeOut(row_lbls), FadeOut(lbl_T),
            run_time=1.2,
        )

        Cv = np.zeros((self.N, self.N))
        rad = 2
        for i in range(self.N):
            for k in range(self.N):
                if 1 <= abs(i - k) <= rad:
                    Cv[i, k] = 1.0
        cv_grid = self._make_square_heatmap(Cv, size=3.4, color=C_A2).move_to(LEFT * 2.1 + UP * 1.1)
        lbl_cv = Text("Cᵛ ∈ ℝ^(N×N)", font=FONT_MATH, weight=BOLD, font_size=26, color=C_A2).next_to(cv_grid, UP, buff=0.28)
        sub_cv = Text("1 ≤ |i−k| ≤ Nr ⇒ 1/r", font=FONT_MATH, font_size=21, color=C_TEXT).next_to(cv_grid, DOWN, buff=0.28)

        Ca = 1.0 - np.eye(self.K)
        ca_grid = self._make_square_heatmap(Ca, size=2.6, color=C_A3).move_to(RIGHT * 2.3 + UP * 1.1)
        lbl_ca = Text("Cᵃ ∈ ℝ^(K×K)", font=FONT_MATH, weight=BOLD, font_size=26, color=C_A3).next_to(ca_grid, UP, buff=0.28)
        sub_ca = Text("j ≠ l ⇒ 1 ,  j = l ⇒ 0", font=FONT_MATH, font_size=21, color=C_TEXT).next_to(ca_grid, DOWN, buff=0.28)

        note_struct = self._info_pill("Không cần biết thứ tự hành động trước như HMM", y=-2.5, border=C_A2, txt_color=C_TEXT)

        self.step_play(FadeIn(cv_grid), FadeIn(lbl_cv), Write(sub_cv), run_time=2.5)
        self.step_play(FadeIn(ca_grid), FadeIn(lbl_ca), Write(sub_ca), run_time=2.5)
        self.step_play(FadeIn(note_struct, shift=UP * 0.2), run_time=1.4)
        self.pad_to(117.5)

        # =====================================================================
        # CẢNH 5 (117.5s - 145.5s): PHẠT BẬC HAI GW & LÀM MƯỢT FGW
        # =====================================================================
        self._set_caption("Phạt chuyển nhãn đột ngột (Fused GW)", C_A2)
        self.step_play(
            FadeOut(cv_grid), FadeOut(lbl_cv), FadeOut(sub_cv),
            FadeOut(ca_grid), FadeOut(lbl_ca), FadeOut(sub_ca),
            FadeOut(note_struct),
            FadeIn(mat_group), FadeIn(row_lbls), FadeIn(lbl_T),
            run_time=1.4,
        )

        eq_fgw = Text(
            "(1 − α)⟨Cᵏ, T⟩ + α⟨Cᵛ T Cᵃ, T⟩",
            font=FONT_MATH, weight=BOLD, font_size=31, color=C_A2
        ).move_to(DOWN * 1.65)
        self.step_play(Write(eq_fgw), run_time=2.0)

        arc_bad = ArcBetweenPoints(frames[2].get_top(), frames[3].get_top(), angle=-PI / 1.8, color=C_A3, stroke_width=4)
        pen_bad = Text("|i−k| ≤ Nr, j ≠ l  ⇒  Phạt  Tᵢⱼ·Tₖₗ / r", font=FONT_MATH, font_size=25, color=C_A3).move_to(DOWN * 2.85)
        self.step_play(Create(arc_bad), Write(pen_bad), run_time=2.0)
        self.step_wait(2.0)

        pen_good = Text("j = l  ⇒  Phạt = 0  (Liền mạch!)", font=FONT_MATH, weight=BOLD, font_size=27, color="#34D399").move_to(DOWN * 2.85)
        balanced_seq = [0] * 4 + [1] * 4 + [2] * 4 + [3] * 4
        T_fgw = np.full((self.K, self.N), 0.03)
        for i, a in enumerate(balanced_seq):
            T_fgw[a, i] = 0.91

        self.step_play(
            FadeOut(arc_bad),
            Transform(pen_bad, pen_good),
            *self._recolor_matrix(mat_cells, T_fgw),
            *[frames[i].animate.set_fill(ACT_COLORS[balanced_seq[i]], opacity=0.95) for i in range(self.N)],
            run_time=2.6,
        )
        self.pad_to(145.5)

        # =====================================================================
        # CẢNH 6 (145.5s - 178.0s): UNBALANCED OT (NỚI LỎNG BẰNG KL)
        # =====================================================================
        self._set_caption("3. Nới lỏng cân bằng (Unbalanced OT)", C_A3)
        self.step_play(FadeOut(pen_bad), FadeOut(eq_fgw), run_time=0.8)

        bars, bar_lbls, q_line, bar_group = self._make_marginal_bars([0.25, 0.25, 0.25, 0.25], y=-2.45)
        lbl_bal = Text("Balanced OT: ép mọi hành động bằng 25%", font=FONT_UI, font_size=24, color=C_A4).move_to(DOWN * 1.45)

        self.step_play(FadeIn(bar_group), FadeIn(lbl_bal), run_time=1.8)
        self.step_wait(4.0)

        eq_kl = Text(
            "+ λ·KL(Tᵀ 1_N ‖ q),   T·1_K = p",
            font=FONT_MATH, weight=BOLD, font_size=27, color=C_A3
        ).move_to(DOWN * 1.45)

        unbal_seq = [0] * 8 + [1] * 6 + [2] * 2
        T_unbal = np.full((self.K, self.N), 0.02)
        for i, a in enumerate(unbal_seq):
            T_unbal[a, i] = 0.94
        T_unbal[3, :] = 0.0

        new_props = [8 / 16, 6 / 16, 2 / 16, 0.02]
        new_bars, new_bar_lbls, _, _ = self._make_marginal_bars(new_props, y=-2.45, pct_override=["50%", "37.5%", "12.5%", "0%"])

        self.step_play(FadeOut(lbl_bal), Write(eq_kl), run_time=2.0)
        self.step_play(
            *self._recolor_matrix(mat_cells, T_unbal),
            *[frames[i].animate.set_fill(ACT_COLORS[unbal_seq[i]], opacity=0.95) for i in range(self.N)],
            *[Transform(bars[j], new_bars[j]) for j in range(self.K)],
            *[Transform(bar_lbls[j], new_bar_lbls[j]) for j in range(self.K)],
            run_time=2.8,
        )

        a4_cross = Text("vắng mặt → 0%", font=FONT_UI, weight=BOLD, font_size=21, color=C_A4).move_to(np.array([2.55, -2.75, 0]))
        self.step_play(FadeIn(a4_cross, scale=1.1), run_time=1.0)
        self.pad_to(178.0)

        # =====================================================================
        # CẢNH 7 (178.0s - 210.0s): GIẢI THUẬT GPU — PROJECTED MIRROR DESCENT
        # =====================================================================
        self._set_caption("Giải thuật Projected Mirror Descent (GPU)", C_A1)
        self.step_play(
            FadeOut(bar_group), FadeOut(eq_kl), FadeOut(a4_cross),
            FadeOut(mat_group), FadeOut(row_lbls), FadeOut(lbl_T),
            run_time=1.2,
        )

        eq_full = Text(
            "min_T  F_FUGW(T) − ε·H(T)",
            font=FONT_MATH, weight=BOLD, font_size=33, color=WHITE
        ).move_to(UP * 2.55)

        step1_box = self._algo_card("1. Gradient tuyến tính hóa", "G⁽ᵗ⁾ = (1−α)Cᵏ + 2α Cᵛ T⁽ᵗ⁾ Cᵃ", C_A1, y=0.9)
        step2_box = self._algo_card("2. Chiếu KL (Sinkhorn-like)", "T⁽ᵗ⁺¹⁾ = Π_KL( T⁽ᵗ⁾ ⊙ exp(−τ G⁽ᵗ⁾) )", C_A2, y=-0.85)
        arrow_down = Arrow(step1_box.get_bottom(), step2_box.get_top(), buff=0.08, color=C_TEXT, stroke_width=3)

        self.step_play(Write(eq_full), run_time=2.0)
        self.step_play(FadeIn(step1_box, shift=UP * 0.2), run_time=1.6)
        self.step_play(Create(arrow_down), FadeIn(step2_box, shift=UP * 0.2), run_time=1.8)

        axes = Axes(
            x_range=[0, 20, 5], y_range=[0, 1.1, 0.5],
            x_length=6.8, y_length=2.1,
            axis_config={"color": C_MUTED, "include_tip": False},
        ).move_to(DOWN * 3.25)
        x_lbl = Text("Vòng lặp t", font=FONT_UI, font_size=20, color=C_MUTED).next_to(axes.x_axis, DOWN, buff=0.15)
        y_lbl = Text("Hàm mục tiêu", font=FONT_UI, font_size=20, color=C_MUTED).next_to(axes.y_axis, UP, buff=0.1)

        t_tracker = ValueTracker(0.05)
        curve = always_redraw(lambda: axes.plot(
            lambda x: 0.14 + 0.88 * np.exp(-0.24 * x),
            x_range=[0, max(0.05, t_tracker.get_value())],
            color=C_A4, stroke_width=4,
        ))
        iter_lbl = always_redraw(lambda: Text(
            f"t = {int(t_tracker.get_value()):02d}",
            font=FONT_UI, weight=BOLD, font_size=24, color=C_A4
        ).move_to(axes.c2p(16, 0.85)))

        self.step_play(Create(axes), FadeIn(x_lbl), FadeIn(y_lbl), run_time=1.5)
        self.add(curve, iter_lbl)
        self.step_play(t_tracker.animate.set_value(20.0), run_time=4.5, rate_func=smooth)
        self.pad_to(210.0)

        # =====================================================================
        # CẢNH 8 (210.0s - 240.0s): TỔNG KẾT 3 TRỤ CỘT & SELF-TRAINING
        # =====================================================================
        self._set_caption("Tổng kết: 3 trụ cột của ASOT", C_A4)
        self.remove(curve, iter_lbl)
        self.step_play(
            FadeOut(eq_full), FadeOut(step1_box), FadeOut(step2_box),
            FadeOut(arrow_down), FadeOut(axes), FadeOut(x_lbl), FadeOut(y_lbl),
            run_time=1.2,
        )

        p1 = self._pillar_card("1. Kantorovich OT", "Giữ độ khớp đặc trưng thị giác", C_A1, y=2.1)
        p2 = self._pillar_card("2. Gromov-Wasserstein", "Liền mạch thời gian, không cần thứ tự", C_A2, y=0.55)
        p3 = self._pillar_card("3. Unbalanced KL", "Xử lý thời lượng lệch & hành động vắng", C_A3, y=-1.0)

        loop_box = self._info_pill("T★ → Nhãn giả → Tự huấn luyện bộ mã hóa X", y=-2.85, border=C_A4, txt_color=WHITE)
        bench_txt = Text("Breakfast  •  50-Salads  •  Desktop Assembly", font=FONT_UI, font_size=24, color=C_MUTED).move_to(DOWN * 3.85)

        self.step_play(FadeIn(p1, shift=RIGHT * 0.3), run_time=1.5)
        self.step_play(FadeIn(p2, shift=RIGHT * 0.3), run_time=1.5)
        self.step_play(FadeIn(p3, shift=RIGHT * 0.3), run_time=1.5)
        self.step_play(FadeIn(loop_box, scale=0.95), FadeIn(bench_txt), run_time=1.8)
        self.pad_to(240.0)

    # -----------------------------------------------------------------
    # HELPER METHODS
    # -----------------------------------------------------------------
    def step_play(self, *anims, run_time=1.0, **kwargs):
        self.play(*anims, run_time=run_time, **kwargs)
        self._t += run_time

    def step_wait(self, duration):
        if duration > 0:
            self.wait(duration)
            self._t += duration

    def pad_to(self, target_sec):
        rem = target_sec - self._t
        if rem > 0.02:
            self.wait(rem)
            self._t += rem

    def _set_caption(self, text, color):
        new_cap = Text(text, font=FONT_UI, font_size=26, color=color).move_to(self.caption)
        self.step_play(Transform(self.caption, new_cap), run_time=0.6)

    def _make_timeline(self, n, y):
        return VGroup(*[
            RoundedRectangle(
                corner_radius=0.05, width=0.40, height=0.72,
                fill_color=C_PANEL, fill_opacity=1.0,
                stroke_color=C_BORDER, stroke_width=1.4,
            )
            for _ in range(n)
        ]).arrange(RIGHT, buff=0.06).move_to(UP * y)

    def _action_badge(self, label, color):
        box = RoundedRectangle(corner_radius=0.14, width=1.45, height=0.85, fill_color=C_PANEL, fill_opacity=1, stroke_color=color, stroke_width=2.5)
        txt = Text(label, font=FONT_MATH, weight=BOLD, font_size=34, color=color).move_to(box)
        return VGroup(box, txt)

    def _info_pill(self, text, y, border=C_BORDER, txt_color=C_TEXT):
        txt = Text(text, font=FONT_UI, font_size=22, color=txt_color)
        box = RoundedRectangle(
            corner_radius=0.18, width=min(8.3, txt.width + 0.65), height=0.78,
            fill_color=C_PANEL, fill_opacity=0.95, stroke_color=border, stroke_width=2,
        )
        txt.move_to(box)
        return VGroup(box, txt).move_to(UP * y)

    def _make_matrix_grid(self, vals, center, cell_w=0.40, cell_h=0.52):
        rows, cols = vals.shape
        cells = []
        group = VGroup()
        for r in range(rows):
            row_cells = []
            for c in range(cols):
                v = float(vals[r, c])
                rect = Rectangle(
                    width=cell_w, height=cell_h,
                    fill_color=ACT_COLORS[r], fill_opacity=0.10 + 0.85 * v,
                    stroke_color=C_BORDER, stroke_width=1.0,
                )
                row_cells.append(rect)
                group.add(rect)
            cells.append(row_cells)
        group.arrange_in_grid(rows=rows, cols=cols, buff=0.06).move_to(center)
        return cells, group

    def _recolor_matrix(self, cells, vals):
        anims = []
        rows, cols = vals.shape
        for r in range(rows):
            for c in range(cols):
                v = float(vals[r, c])
                anims.append(cells[r][c].animate.set_fill(ACT_COLORS[r], opacity=0.06 + 0.90 * v))
        return anims

    def _make_square_heatmap(self, mat, size, color):
        n = mat.shape[0]
        cell_sz = size / n
        g = VGroup()
        for r in range(n):
            for c in range(n):
                v = float(mat[r, c])
                sq = Square(
                    side_length=cell_sz,
                    fill_color=color if v > 0 else C_PANEL,
                    fill_opacity=0.90 if v > 0 else 0.85,
                    stroke_color="#0B1020", stroke_width=0.8,
                )
                g.add(sq)
        g.arrange_in_grid(rows=n, cols=n, buff=0.0)
        border = SurroundingRectangle(g, color=color, buff=0.02, stroke_width=2)
        return VGroup(g, border)

    def _make_marginal_bars(self, props, y, pct_override=None):
        scale_h = 3.0
        base_y = y - 1.55
        bars = VGroup()
        lbls = VGroup()
        xs = [-2.55, -0.85, 0.85, 2.55]
        for j, p in enumerate(props):
            h = max(0.06, p * scale_h)
            rect = Rectangle(width=0.95, height=h, fill_color=ACT_COLORS[j], fill_opacity=0.9, stroke_width=0)
            rect.move_to(np.array([xs[j], base_y + h / 2, 0]))
            pct_str = pct_override[j] if pct_override else f"{int(round(p * 100))}%"
            lbl = Text(f"{ACT_LABELS[j]}: {pct_str}", font=FONT_UI, font_size=21, color=C_TEXT).next_to(rect, DOWN, buff=0.18)
            bars.add(rect)
            lbls.add(lbl)
        q_y = base_y + 0.25 * scale_h
        q_line = DashedLine(np.array([-3.35, q_y, 0]), np.array([3.35, q_y, 0]), color=C_MUTED, stroke_width=2)
        q_tag = Text("q = 1/K", font=FONT_MATH, font_size=19, color=C_MUTED).next_to(q_line, RIGHT, buff=0.08)
        return bars, lbls, q_line, VGroup(bars, lbls, q_line, q_tag)

    def _algo_card(self, title_str, eq_str, color, y):
        box = RoundedRectangle(corner_radius=0.18, width=8.0, height=1.35, fill_color=C_PANEL, fill_opacity=0.95, stroke_color=color, stroke_width=2)
        t = Text(title_str, font=FONT_UI, weight=BOLD, font_size=23, color=color).move_to(box.get_top() + DOWN * 0.30)
        eq = Text(eq_str, font=FONT_MATH, font_size=24, color=WHITE).move_to(box.get_bottom() + UP * 0.44)
        return VGroup(box, t, eq).move_to(UP * y)

    def _pillar_card(self, title_str, desc_str, color, y):
        box = RoundedRectangle(corner_radius=0.18, width=7.8, height=1.2, fill_color=C_PANEL, fill_opacity=0.95, stroke_color=color, stroke_width=2.2)
        t = Text(title_str, font=FONT_UI, weight=BOLD, font_size=26, color=color).move_to(box.get_left() + RIGHT * 0.35 + UP * 0.24, aligned_edge=LEFT)
        d = Text(desc_str, font=FONT_UI, font_size=22, color=C_TEXT).move_to(box.get_left() + RIGHT * 0.35 + DOWN * 0.24, aligned_edge=LEFT)
        return VGroup(box, t, d).move_to(UP * y)
