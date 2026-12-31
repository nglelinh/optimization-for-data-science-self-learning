# Kịch bản thuyết minh — Địa hình không lồi $F(u, v) = \frac{1}{2}(uv - 1)^2$

- **Video:** `opt-2800-nonconvex-saddle-3d.mp4` (1080×1920, 30 fps, 12,0 giây, không âm thanh mặc định)
- **Bài học:** `28-00 Phong cảnh không lồi cho học sâu`
- **Mô hình toán học:** Mạng tuyến tính 2 lớp $F(u, v) = \frac{1}{2}(uv - 1)^2$ trên $[-2{,}15,\; 2{,}15]^2$ (cắt đỉnh hiển thị tại $F = 3{,}2$). Điểm yên ngựa chặt tại $(0, 0)$ với trị riêng Hessian $\lambda_1 = +1, \lambda_2 = -1$. Dòng hạ gradient $\dot{w} = -\nabla F(w)$ xuất phát từ $(1{,}24;\; -1{,}21)$ bảo toàn bất biến $u^2 - v^2 = 0{,}0735$, đi sát yên ngựa $(0, 0)$ rồi trượt về thung lũng cực tiểu toàn cục $uv = 1$ tại $(1{,}019;\; 0{,}981)$ với $F = 0$.

| Bắt đầu | Kết thúc | Lời thuyết minh | Hình ảnh |
|---|---|---|---|
| 00:00 | 00:04 | Xét hàm mất mát không lồi của mạng tuyến tính hai lớp: F(u, v) bằng một phần hai của uv trừ một tất cả bình phương. Địa hình có hai sườn núi dốc đối xứng và một điểm yên ngựa ngay tại gốc tọa độ. | Cảnh rộng quét đám mây điểm phát sáng từ trái sang phải (cắt đỉnh tại F = 3,2), hiện hai thung lũng xanh đậm uv = 1 và điểm yên ngựa (0, 0); vật sáng bắt đầu hạ gradient từ sườn đỏ cam. |
| 00:04 | 00:08 | Khi tiến gần điểm yên ngựa (0, 0), gradient nhỏ dần khiến quỹ đạo chậm lại. Nhưng nhờ trị riêng âm λ₂ bằng trừ một, chỉ cần lệch nhẹ khỏi phương ổn định, hạ gradient sẽ bẻ hướng thoát khỏi yên ngựa. | Cảnh gần bám theo vật di chuyển và vệt sáng cam uốn cong sát điểm yên ngựa (0, 0), hiện công thức trị riêng λ₁ = +1, λ₂ = −1. |
| 00:08 | 00:12 | Không có bất kỳ cực tiểu địa phương xấu nào: quỹ đạo tiếp tục trượt mượt mà xuống thung lũng hyperbol uv = 1, nơi hàm mất mát đạt cực tiểu toàn cục bằng không. | Cảnh cao kết luận bao quát toàn bộ đường cam từ sườn cao vòng qua yên ngựa (0, 0) và dừng gọn tại đáy toàn cục uv = 1. |
