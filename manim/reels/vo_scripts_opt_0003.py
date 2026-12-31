"""Vietnamese narration script & VieNeu-TTS voiceover builder for opt_0003_gradient.py."""

# (segment_id, start_sec, max_end_sec, spoken_text)
# All math symbols written naturally in Vietnamese as spoken to a university student.
SEGMENTS = [
    (
        "s1_hook",
        1.2,
        30.5,
        "Chào bạn! Hãy tưởng tượng bạn đang đứng trên một sườn đồi paraboloid, "
        "với hàm độ cao f x y bằng x bình cộng hai y bình. "
        "Tại điểm p có tọa độ một một, độ cao đang là ba, tương ứng với đường mức màu vàng. "
        "Câu hỏi đặt ra là: giữa vô số hướng có thể bước đi, "
        "hướng nào làm hàm tăng nhanh nhất, và hướng nào giúp ta tụt dốc nhanh nhất? "
        "Câu trả lời nằm gọn trong vector gradient: hai, bốn, với độ lớn khoảng bốn phẩy bốn bảy."
    ),
    (
        "s2_sweep",
        33.0,
        79.5,
        "Bây giờ ta nhìn từ trên xuống và thử xoay một mũi tên hướng đơn vị u đủ ba trăm sáu mươi độ quanh điểm p. "
        "Tốc độ thay đổi theo hướng u chính là tích vô hướng giữa gradient và u, bằng chuẩn của gradient nhân cos góc theta. "
        "Khi u hướng về ba phần năm, bốn phần năm, gần trùng với gradient, độ dốc đạt dương bốn phẩy bốn. "
        "Xoay tới góc vuông chín mươi độ, u nằm dọc theo tiếp tuyến đường mức, nên độ dốc lập tức bằng không. "
        "Và khi quay ngược hẳn lại một trăm tám mươi độ, theo hướng trừ gradient, "
        "ta nhận được tốc độ giảm nhanh nhất: âm bốn phẩy bốn bảy hai."
    ),
    (
        "s3_ortho",
        83.0,
        120.0,
        "Quan sát một tính chất cực kỳ đẹp của hình học tối ưu: "
        "cho dù điểm p trượt đi đâu dọc theo đường mức màu vàng f bằng ba, "
        "vector gradient màu xanh lam luôn tạo với tiếp tuyến màu vàng một góc vuông chín mươi độ. "
        "Lý do rất tự nhiên: khi đi dọc đường mức, giá trị hàm không đổi nên đạo hàm theo thời gian bằng không, "
        "tức là gradient phải trực giao với hướng tiếp tuyến tại mọi điểm."
    ),
    (
        "s4_descent",
        123.5,
        158.5,
        "Từ đây, mỗi bước đi theo hướng d có góc tù với gradient đều làm hàm mục tiêu giảm xuống. "
        "Đặc biệt, nếu ở mỗi bước ta luôn chọn hướng giảm nhanh nhất là trừ gradient kèm tìm kiếm bước tối ưu, "
        "hãy xem quỹ đạo di chuyển từ điểm một phẩy sáu, một: "
        "mỗi đoạn cắt vuông góc qua từng vòng elip và hội tụ rất nhanh về đáy không không ở chính giữa."
    ),
    (
        "s5_summary",
        162.5,
        186.5,
        "Tóm lại chỉ cần nhớ năm ý cốt lõi: "
        "đạo hàm theo hướng là độ lớn gradient nhân cos theta; "
        "cộng gradient là tăng nhanh nhất, trừ gradient là giảm nhanh nhất; "
        "gradient luôn vuông góc đường mức; và mọi hướng tạo góc tù với gradient đều là hướng giảm hợp lệ."
    ),
]
