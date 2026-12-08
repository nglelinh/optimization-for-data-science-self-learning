"""Vietnamese narration scripts for the final 12 silent videos (10 short r_*.py + 2 gradient reels)."""

VO_SCRIPTS = {
    "subgradient-fan_vi.mp4": [
        ("s1", 0.8, 18.0, "Với hàm không trơn có góc nhọn như trị tuyệt đối, tại điểm gãy không có duy nhất một tiếp tuyến mà có cả một quạt dưới gradient."),
        ("s2", 19.5, 42.0, "Mọi độ dốc nằm giữa hai nhánh trái phải đều là dưới gradient hợp lệ, và tại điểm cực tiểu, số không nằm gọn trong quạt này."),
        ("s3", 43.5, 68.0, "Khi chạy phương pháp dưới gradient, hàm mục tiêu có thể tăng nhẹ ở vài bước nên ta cần lưu giá trị tốt nhất đã đi qua."),
        ("s4", 69.5, 89.5, "Tóm lại: thay đạo hàm bằng dưới gradient và chọn kích thước bước giảm dần để hội tụ về đáy góc nhọn."),
    ],
    "prox-shrink_vi.mp4": [
        ("s1", 0.8, 17.5, "Khi hàm mục tiêu gồm một phần trơn cộng với chuẩn L một có góc nhọn, ta không cần làm trơn mà dùng toán tử cận kề proximal."),
        ("s2", 19.0, 44.0, "Toán tử proximal biến bài toán thành ngưỡng mềm: những tọa độ nhỏ hơn ngưỡng bị kéo về đúng không, tạo nghiệm thưa tự nhiên."),
        ("s3", 45.5, 68.0, "Kết hợp một bước gradient trên phần trơn rồi co ngưỡng mềm ta có thuật toán ISTA, hội tụ mượt hơn nhiều so với dưới gradient."),
        ("s4", 69.5, 86.0, "Ghi nhớ: chia đôi phần trơn và phần không trơn để vừa bước nhanh vừa giữ được độ thưa chính xác."),
    ],
    "polyak-step_vi.mp4": [
        ("s1", 0.8, 19.0, "Với hàm không trơn, chọn bước cố định dễ dao động quanh đáy, còn bước giảm dần lại bò quá chậm."),
        ("s2", 20.5, 44.0, "Nếu biết trước giá trị tối ưu f sao, công thức bước Polyak tự động chia khoảng cách f trừ f sao cho bình phương chuẩn dưới gradient."),
        ("s3", 45.5, 70.0, "Nhìn quỹ đạo thực tế: bước Polyak tự co ngắn khi tiến sát đáy, giảm sai số nhanh và ổn định hơn hẳn."),
        ("s4", 71.5, 90.5, "Tóm lại: bước Polyak là thước đo thích nghi tự nhiên mỗi khi ta biết hoặc ước lượng được giá trị đáy f sao."),
    ],
    "frank-wolfe_vi.mp4": [
        ("s1", 0.6, 16.5, "Khi tập ràng buộc là đa giác hay tập phức tạp, phép chiếu trực giao ở mỗi bước có thể rất tốn kém."),
        ("s2", 18.0, 38.0, "Thuật toán Frank Wolfe thay phép chiếu bằng cách giải một bài toán tuyến tính để tìm đỉnh cực trị theo hướng trừ gradient."),
        ("s3", 39.5, 58.0, "Sau đó chỉ việc trượt một bước nhỏ trên đoạn thẳng nối điểm hiện tại với đỉnh đó nên luôn nằm trong tập lồi."),
        ("s4", 59.5, 74.2, "Ưu điểm lớn nhất: không cần phép chiếu và nghiệm tự nhiên thưa theo tổ hợp ít đỉnh."),
    ],
    "matrix-game_vi.mp4": [
        ("s1", 0.8, 18.5, "Trong trò chơi ma trận hai người, người chơi hàng muốn tối thiểu hóa tổn thất lớn nhất, còn người chơi cột muốn tối đa hóa."),
        ("s2", 20.0, 44.0, "Trên đơn hình xác suất, hai đường bao trên và dưới cắt nhau đúng tại điểm cân bằng minimax."),
        ("s3", 45.5, 68.0, "Khi hai bên luân phiên cập nhật chiến lược theo phản hồi tốt nhất, tần suất trung bình hội tụ dần về điểm yên ngựa."),
        ("s4", 69.5, 87.8, "Nhờ đối ngẫu mạnh của quy hoạch tuyến tính, giá trị minimax bằng đúng maximin tại điểm cân bằng."),
    ],
    "dual-lower-bound_vi.mp4": [
        ("s1", 0.6, 17.0, "Để chứng minh một nghiệm là tối ưu hay gần tối ưu, ta cần một cận dưới đáng tin cậy cho bài toán gốc."),
        ("s2", 18.5, 39.0, "Bằng cách cộng các ràng buộc với nhân tử không âm vào hàm Lagrange, hàm đối ngẫu g luôn là hàm lõm và cho cận dưới."),
        ("s3", 40.5, 58.0, "Đi lên theo gradient của hàm đối ngẫu giúp nâng cận dưới tiến sát về giá trị tối ưu gốc."),
        ("s4", 59.5, 74.5, "Khoảng cách giữa giá trị gốc và đối ngẫu là thước đo trực tiếp cho chất lượng nghiệm."),
    ],
    "lasso-dual_vi.mp4": [
        ("s1", 0.7, 18.0, "Bài toán hồi quy Lasso dùng chuẩn L một để chọn đặc trưng thưa, nhưng lại không trơn ở gốc tọa độ."),
        ("s2", 19.5, 42.0, "Khi chuyển sang bài toán đối ngẫu, ta thu được bài chiếu một điểm lên khối đa diện hộp trơn tru."),
        ("s3", 43.5, 65.0, "Mỗi lần điều chỉnh tham số lam đa, hình hộp đối ngẫu co giãn và các mặt tiếp xúc chỉ ra biến nào bị triệt tiêu về không."),
        ("s4", 66.5, 83.2, "Cặp nghiệm gốc và đối ngẫu khép kín khoảng cách đối ngẫu về không để xác nhận tối ưu toàn cục."),
    ],
    "central-path_vi.mp4": [
        ("s1", 0.8, 19.0, "Thay vì bò dọc theo các cạnh đa giác như đơn hình, phương pháp điểm trong đi xuyên qua phần ruột của vùng khả thi."),
        ("s2", 20.5, 44.0, "Hàm rào logarit đẩy nghiệm tránh xa biên, tạo nên một đường cong mượt gọi là đường trung tâm."),
        ("s3", 45.5, 69.0, "Khi tăng dần hệ số t tiến ra vô cực, đường trung tâm dẫn thẳng đến đỉnh tối ưu với cận sai số chính xác."),
        ("s4", 70.5, 88.5, "Kết hợp bước Newton với hàm rào logarit cho phép giải quy hoạch lồi quy mô lớn chỉ trong vài chục vòng."),
    ],
    "prox-newton_vi.mp4": [
        ("s1", 0.6, 17.0, "Khi bài toán vừa có hàm mất mát cong lệch, vừa có thành phần chuẩn L một không trơn, phương pháp bậc nhất hội tụ chậm."),
        ("s2", 18.5, 39.0, "Proximal Newton giữ nguyên phần không trơn và thay phần trơn bằng xấp xỉ bậc hai dùng ma trận Hessian."),
        ("s3", 40.5, 58.0, "Mỗi bước giải bài toán con bậc hai giúp uốn hướng đi thẳng về đáy thung lũng thay vì chạy zíc zắc."),
        ("s4", 59.5, 75.2, "Nhờ vậy tốc độ hội tụ gần nghiệm nhanh hơn vượt trội so với proximal gradient."),
    ],
    "coordinate-descent_vi.mp4": [
        ("s1", 0.8, 18.5, "Thay vì cập nhật toàn bộ hàng triệu biến cùng lúc, hạ bậc theo tọa độ chỉ tối ưu từng biến một và giữ các biến khác cố định."),
        ("s2", 20.0, 43.5, "Trên đồ thị đường mức, đường đi giống những bậc thang vuông góc luân phiên theo trục ngang và trục dọc tiến về đáy."),
        ("s3", 45.0, 68.0, "Phương pháp này cực kỳ hiệu quả cho hàm tách được như Lasso; nhưng nếu hai biến tương quan mạnh trên đường chéo, đường đi sẽ bò chậm."),
        ("s4", 69.5, 87.0, "Tóm lại: đơn giản, không cần chọn bước phức tạp và rất mạnh trên dữ liệu thưa chiều cao."),
    ],
    "gradient-ascent-mountain-3d.mp4": [
        ("s1", 1.5, 36.0, "Hãy nhìn ngọn núi ba chiều trước mặt: mỗi điểm x y trên bản đồ có một độ cao h x y. Ta đang đứng ở chấm vàng và muốn tìm hướng leo lên nhanh nhất."),
        ("s2", 38.0, 82.0, "Nếu cắt ngang ngọn núi ở cùng một độ cao, ta thu được các đường mức. Chỗ các đường mức nằm sát nhau là sườn rất dốc, còn chỗ thưa nhau là sườn thoai thoải."),
        ("s3", 84.0, 128.0, "Bây giờ hãy đặt một mũi tên độ dài một đơn vị và xoay đủ một vòng quanh điểm xuất phát: có hướng đi xuống âm, có hướng đi ngang bằng không, và có một hướng vọt lên dương cao nhất."),
        ("s4", 130.0, 168.0, "Hướng tăng nhanh nhất đó chính là vector gradient, luôn cắt vuông góc với đường mức và chỉ thẳng lên đỉnh."),
        ("s5", 170.0, 198.0, "Ghi nhớ nhé: đường mức giúp đọc độ dốc địa hình, còn gradient chỉ chính xác hướng leo dốc nhanh nhất tại mọi điểm."),
    ],
    "gradient-steepest-ascent.mp4": [
        ("s1", 1.5, 35.0, "Một quả bóng đang đứng trên sườn đồi ba chiều có hai đỉnh, và phía dưới là bản đồ đường mức hai chiều tương ứng."),
        ("s2", 37.0, 78.0, "Khi xoay mũi tên hướng u quanh quả bóng, thanh đo bên phải cho thấy đạo hàm theo hướng thay đổi liên tục: dương khi leo lên, âm khi tụt xuống, và bằng không khi đi dọc đường mức."),
        ("s3", 80.0, 122.0, "Giá trị lớn nhất đạt được đúng khi u trùng phương với vector gradient, với độ dốc bằng độ lớn chuẩn của gradient nhân cos an pha."),
        ("s4", 124.0, 158.0, "Vẽ trường vector gradient khắp mặt phẳng, mũi tên nào cũng vuông góc với đường mức và hướng về phía đỉnh cao."),
        ("s5", 160.0, 181.0, "Thả quả bóng đi từng bước nhỏ theo gradient, nó leo thẳng theo đường dốc nhất lên tới đỉnh cao."),
    ],
}
