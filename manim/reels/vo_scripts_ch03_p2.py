"""Vietnamese narration scripts for all 8 remaining Chapter 03 Part 2 videos.

Mapping: MP4 filename -> list of (sid, start_sec, max_end_sec, spoken_text).
All mathematical expressions are spelled out as natural spoken Vietnamese for VieNeu-TTS.
"""

VO_SCRIPTS = {
    "opt-0343-differentiable-quasiconvex.mp4": [
        (
            "s1_first_order",
            1.8,
            37.5,
            "Chào bạn! Khi hàm ép khả vi là hàm giả lồi, điều kiện bậc nhất mang một ý nghĩa hình học cực kỳ trực quan. "
            "Quanh mọi điểm ích, tập mức dưới ét gồm các điểm y có ép y nhỏ hơn hoặc bằng ép ích luôn là một tập lồi. "
            "Lúc này, véc-tơ gradient của ép tại ích hướng vuông góc ra ngoài đường mức, đóng vai trò pháp tuyến của siêu phẳng hỗ trợ. "
            "Vì vậy, mọi điểm y nằm trong tập mức dưới đều phải ở phía âm của siêu phẳng, tức tích vô hướng gradient tại ích nhân với hiệu y trừ ích luôn nhỏ hơn hoặc bằng không."
        ),
        (
            "s2_cubic_ex",
            38.5,
            74.5,
            "Ta kiểm tra ngay trên ví dụ một: hàm ép ích bằng ích mũ ba, có đạo hàm ba ích bình luôn không âm. "
            "Chọn ích bằng một và y bằng âm một, ta thấy ép âm một bằng âm một, nhỏ hơn hoặc bằng ép một bằng một. "
            "Thay vào vế phải của điều kiện bậc nhất: đạo hàm tại một bằng ba, nhân với âm một trừ một, cho kết quả âm sáu, hoàn toàn nhỏ hơn hoặc bằng không. "
            "Nhưng hãy coi chừng một cái bẫy tinh tế: tại ích bằng không, đạo hàm bằng không, song đó chỉ là điểm uốn chứ không phải cực tiểu của hàm số."
        ),
        (
            "s3_counter_ex",
            75.8,
            114.0,
            "Ngược lại, hãy xem phản ví dụ gờ ích bằng trừ ích bình, một hàm không hề giả lồi. "
            "Chọn ích bằng một và y bằng âm hai: ta có gờ âm hai bằng âm bốn, rõ ràng nhỏ hơn gờ một bằng âm một. "
            "Thế nhưng đạo hàm tại một là âm hai, nhân với hiệu âm hai trừ một, lại cho ra dương sáu, lớn hơn không và vi phạm điều kiện bậc nhất. "
            "Nguyên nhân sâu xa nằm ở hình học: tập mức dưới gờ nhỏ hơn hoặc bằng âm một bị tách làm hai khoảng rời nhau, từ âm vô cùng tới âm một hợp với từ một tới dương vô cùng."
        ),
        (
            "s4_second_order",
            115.2,
            153.2,
            "Chuyển sang điều kiện bậc hai trên hàm hai biến: ép bằng một trừ e mũ trừ một phần hai của tổng ích một bình cộng hai ích hai bình. "
            "Tại điểm một phẩy năm, không, nếu nhìn dọc theo hướng gradient, độ cong của hàm lại âm, bằng âm không phẩy bốn một. "
            "Nhưng hàm vẫn giả lồi! Bởi vì điều kiện bậc hai chỉ yêu cầu ma trận Hessian không âm trên siêu phẳng tiếp xúc vuông góc với gradient. "
            "Thật vậy, theo phương vuông góc với gradient, độ cong bằng dương không phẩy sáu lăm; hàm giả lồi được phép có tối đa một giá trị riêng âm."
        ),
        (
            "s5_summary",
            154.5,
            182.5,
            "Tóm lại bốn ý cốt lõi cho hàm giả lồi khả vi. "
            "Thứ nhất, điều kiện cần và đủ bậc nhất: ép y nhỏ hơn hoặc bằng ép ích suy ra tích vô hướng giữa gradient tại ích và hiệu y trừ ích nhỏ hơn hoặc bằng không. "
            "Thứ hai, gradient bằng không chưa đủ để kết luận cực tiểu. "
            "Thứ ba, điều kiện bậc hai chỉ đòi hỏi Hessian bán xác định dương trên không gian trực giao với gradient. "
            "Và cuối cùng, nếu tại đâu gradient bằng không thì tại đó Hessian phải bán xác định dương."
        ),
    ],

    "opt-0344-preserve-quasiconvexity.mp4": [
        (
            "s1_sum_vs_max",
            1.8,
            37.5,
            "Một cảnh báo rất quan trọng khi làm việc với hàm giả lồi: phép cộng thông thường không bảo toàn tính giả lồi! "
            "Hãy nhìn hai hàm xích-moi ép một tăng dần và ép hai giảm dần: cả hai đều đơn điệu nên đều là hàm giả lồi. "
            "Thế nhưng khi cộng ép một với ép hai, đồ thị nhô lên một đỉnh ở giữa, khiến các đường cắt ngang mức an-pha cắt thành hai mảnh rời nhau. "
            "Để bảo toàn tính giả lồi, ta phải thay phép cộng bằng phép lấy cực đại có trọng số không âm của các hàm thành phần."
        ),
        (
            "s2_composition",
            38.5,
            72.5,
            "Phép toán thứ hai bảo toàn hoàn hảo tính giả lồi là hợp thành với một hàm đơn điệu không giảm hát. "
            "Bắt đầu từ hàm gờ ích bằng ích bình, khi ta biến đổi qua hàm hát u bằng u mũ pê với số mũ pê chạy từ không phẩy ba lăm đến hai phẩy bốn, hình dạng đồ thị thay đổi rất mạnh, từ nhọn góc đến lõm hoặc dốc đứng. "
            "Tuy nhiên, thứ tự giá trị hàm không hề bị đảo lộn, nên tập mức dưới của hàm hợp thành luôn giữ nguyên dạng một đoạn thẳng lồi duy nhất."
        ),
        (
            "s3_phi_family",
            73.8,
            113.8,
            "Nhờ định nghĩa tập mức dưới, mọi bài toán tối ưu giả lồi đều có thể chuyển về họ hàm lồi phi tê ích. "
            "Xét ví dụ trong bài học: tìm giá trị nhỏ nhất trên ích không âm của phân thức ích bình cộng một chia cho ích cộng hai. "
            "Vì mẫu số ích cộng hai luôn dương, bất đẳng thức phân thức nhỏ hơn hoặc bằng tê tương đương với phi tê ích bằng ích bình trừ tê ích cộng một trừ hai tê nhỏ hơn hoặc bằng không. "
            "Với mỗi giá trị tê cố định, đạo hàm bậc hai của phi tê luôn bằng hai dương, tức là một pa-ra-bon lồi hoàn hảo."
        ),
        (
            "s4_bisection",
            115.0,
            156.0,
            "Từ họ hàm lồi phi tê, ta giải bài toán ban đầu bằng ba bước thuật toán chia đôi để kẹp nghiệm tối ưu. "
            "Bước một, thử tê bằng một: phi một tại một bằng âm một nhỏ hơn hoặc bằng không, suy ra khả thi và hạ cận trên xuống một. "
            "Bước hai, thử tê bằng không phẩy năm: phi không phẩy năm tại không bằng đúng không, vẫn khả thi nên cận trên hạ tiếp xuống không phẩy năm. "
            "Bước ba, thử tê bằng không phẩy bốn: biệt thức đen-ta bằng âm không phẩy sáu bốn, vô nghiệm, ta nâng cận dưới lên không phẩy bốn và kẹp chặt nghiệm pê sao bằng hai căn năm trừ bốn."
        ),
        (
            "s5_summary",
            157.2,
            185.0,
            "Tóm tắt nhanh các quy tắc bảo toàn và thuật toán chia đôi. "
            "Một là phép lấy cực đại có trọng số không âm luôn giữ tính giả lồi, còn phép cộng thì không. "
            "Hai là phép hợp thành với hàm không giảm, biến đổi a-phin và phân thức tuyến tính đều bảo toàn tính giả lồi. "
            "Ba là cực tiểu hóa từng phần trên biến lồi giữ tính giả lồi. "
            "Và bốn là dùng họ hàm lồi phi tê kết hợp chia đôi để giải mọi bài toán tối ưu giả lồi."
        ),
    ],

    "opt-0350-log-concave-convex.mp4": [
        (
            "s1_gaussian",
            1.8,
            40.8,
            "Hãy thử đeo một chiếc kính logarit để quan sát hàm phân phối chuẩn Gau-xơ: ép ích bằng e mũ trừ ích bình trên hai. "
            "Ở dạng gốc, đạo hàm bậc hai của ép đổi dấu tại hai điểm uốn ích bằng cộng trừ một, nên hàm Gau-xơ không lồi và cũng chẳng lõm. "
            "Thế nhưng khi lấy logarit tự nhiên, đường cong hình chuông lập tức biến thành một pa-ra-bon úp ngược tuyệt đẹp: trừ một phần hai ích bình, với đạo hàm bậc hai luôn bằng âm một. "
            "Chính vì vậy, phân phối chuẩn Gau-xơ là một hàm log-lõm chặt trên toàn bộ trục số thực."
        ),
        (
            "s2_x_squared_trap",
            42.0,
            78.0,
            "Bây giờ hãy cẩn thận với một nhầm lẫn kinh điển trên ví dụ gờ ích bằng ích bình với ích dương. "
            "Ta biết gờ hai phẩy bằng dương hai, nên gờ ích là một hàm lồi chặt. "
            "Thế nhưng khi lấy logarit tự nhiên, ta thu được hai lần lốc ích, có đạo hàm bậc hai bằng trừ hai trên ích bình luôn âm! "
            "Điều đó chứng tỏ ích bình vừa là hàm lồi, lại vừa là hàm log-lõm! Hình học kẹp rõ ràng cho thấy giá trị hàm luôn nằm giữa trung bình nhân và trung bình cộng của hai đầu mút."
        ),
        (
            "s3_log_convex",
            79.5,
            114.2,
            "Trong thế giới logarit, tính log-lồi và log-lõm đối xứng nhau qua phép nghịch đảo. "
            "Hàm hát ích bằng e mũ dương ích bình có lốc hát bằng ích bình là hàm lồi, nên hát là hàm log-lồi và tự động suy ra nó cũng là hàm lồi. "
            "Khi đổi dấu số mũ thành nghịch đảo một trên hát, tức e mũ trừ ích bình, lốc của nó trở thành trừ ích bình nên hàm chuyển sang log-lõm. "
            "Đặc biệt tại hệ số mũ bằng không, hàm mũ tuyến tính e mũ a ích vừa log-lồi lại vừa log-lõm."
        ),
        (
            "s4_prekopa",
            115.5,
            155.5,
            "Sức mạnh kỳ diệu nhất của hàm log-lõm nằm ở các phép toán bảo toàn và định lý Prê-kô-pa. "
            "Tích của hai hàm log-lõm luôn giữ nguyên tính log-lõm vì logarit biến phép nhân thành phép cộng, trong khi phép cộng hai hàm thì chưa chắc. "
            "Quan trọng hơn, định lý Prê-kô-pa khẳng định tích phân biên cũng bảo toàn tính log-lõm, giúp hàm phân phối tích lũy chuẩn phi ích luôn log-lõm. "
            "Nhờ kết quả này, mọi ràng buộc xác suất dạng xác suất a chuyển vị ích nhỏ hơn hoặc bằng bê lớn hơn hoặc bằng ê-ta đều trở thành tập lồi."
        ),
        (
            "s5_summary",
            156.8,
            184.5,
            "Cùng chốt lại năm ý trọng tâm về hàm log-lõm và log-lồi. "
            "Với hàm dương ép, ép log-lõm khi và chỉ khi lốc ép lõm, còn log-lồi khi lốc ép lồi. "
            "Trên một chiều, log-lõm tương đương ép nhân ép hai phẩy nhỏ hơn hoặc bằng ép phẩy bình phương, còn log-lồi mang dấu ngược lại. "
            "Phép nhân bảo toàn log-lõm, còn phép cộng bảo toàn log-lồi. "
            "Định lý Prê-kô-pa bảo toàn log-lõm qua tích phân, và nhớ rằng mọi hàm log-lồi đều lồi, còn mọi hàm log-lõm đều giả lõm."
        ),
    ],

    "opt-0360-convexity-generalized-ineq.mp4": [
        (
            "s1_cone_order",
            1.8,
            37.5,
            "Khi hàm trả về một véc-tơ hay một ma trận, làm sao ta so sánh lớn nhỏ và định nghĩa tính lồi? Câu trả lời là dùng một hình nón thích hợp ca. "
            "Trên mặt phẳng, với ca là góc phần tư thứ nhất không âm, ta viết y lớn hơn hoặc bằng ích theo nghĩa ca khi và chỉ khi hiệu y trừ ích rơi vào trong hình nón ca, tức y nằm trong vùng ích cộng ca. "
            "Một hàm vô hướng ép được gọi là không giảm theo ca nếu ích nhỏ hơn hoặc bằng y theo ca luôn kéo theo ép ích nhỏ hơn hoặc bằng ép y. "
            "Điều kiện bậc nhất tương ứng đòi hỏi gradient của ép phải thuộc hình nón đối ngẫu ca sao."
        ),
        (
            "s2_k_convexity",
            38.5,
            75.0,
            "Từ thứ tự hình nón, ta mở rộng bất đẳng thức Giăng-xen sang hàm giá trị véc-tơ ép tê bằng tê bình và không phẩy tám tê bình trừ không phẩy năm tê. "
            "Với mỗi trọng số thê-ta nằm giữa không và một, hãy so sánh điểm trung bình trên dây cung xê thê-ta với điểm tương ứng trên đồ thị là ép thê-ta. "
            "Ta quan sát thấy véc-tơ hiệu từ điểm trên đồ thị hướng tới điểm trên dây cung luôn chỉ lên trên và sang phải, rơi gọn vào hình nón không âm ca. "
            "Đó chính xác là định nghĩa hình học của một hàm ca-lồi."
        ),
        (
            "s3_matrix_square",
            76.5,
            116.2,
            "Bây giờ hãy kiểm chứng một ví dụ kinh điển trên ma trận đối xứng: ép ích bằng ích bình phương đối với nón bán xác định dương. "
            "Lấy hai ma trận đường chéo A bằng hai, không và Bê bằng không, hai. Trung bình cộng Mờ của chúng là ma trận đơn vị, nên ép Mờ bằng bình phương của nó vẫn là ma trận đơn vị một, một. "
            "Trong khi đó, trung bình cộng của A bình và Bê bình lại là ma trận đường chéo hai, hai. "
            "Lấy hiệu hai kết quả, ta thu được đúng ma trận đơn vị bán xác định dương, minh họa trực quan vì sao hàm bình phương ma trận là ca-lồi."
        ),
        (
            "s4_dual_char",
            117.5,
            152.8,
            "Làm thế nào để kiểm tra tính ca-lồi một cách đại số mà không cần vẽ hình? Ta dùng đặc trưng đối ngẫu! "
            "Một hàm véc-tơ ép là ca-lồi khi và chỉ khi với mọi véc-tơ trọng số vê-kép nằm trong nón đối ngẫu ca sao, hàm vô hướng vê-kép chuyển vị nhân ép ích luôn là hàm lồi thông thường. "
            "Khi quét vê-kép trên góc phần tư dương, ta thấy tổ hợp tuyến tính luôn giữ dạng pa-ra-bon có đạo hàm bậc hai dương. "
            "Tương tự với ma trận, vì dạng toàn phương zét chuyển vị ích bình zét bằng bình phương chuẩn ích zét luôn lồi theo ích, nên ích bình là hàm lồi trên nón ma trận, còn ích mũ ba thì không."
        ),
        (
            "s5_summary",
            154.0,
            182.0,
            "Tóm tắt bốn mảnh ghép quan trọng về tính lồi theo bất đẳng thức tổng quát. "
            "Thứ nhất, hàm ca-đơn điệu đòi hỏi gradient nằm trong nón đối ngẫu ca sao. "
            "Thứ hai, hàm ca-lồi mở rộng bất đẳng thức dây cung Giăng-xen sang bất đẳng thức hình nón. "
            "Thứ ba, đặc trưng đối ngẫu chiếu bài toán véc-tơ về hàm vô hướng thông qua mọi trọng số không âm thuộc ca sao. "
            "Và thứ tư, trong tối ưu bán xác định, hàm bình phương ma trận là ca-lồi, còn hàm nghịch đảo ma trận giảm theo thứ tự nón bán xác định dương."
        ),
    ],

    "opt-0370-euclidean-norm-convexity.mp4": [
        (
            "s1_3d_cone",
            1.8,
            38.2,
            "Đồ thị ba chiều của chuẩn Ơ-clit zét bằng chuẩn hai của ích là một mặt nón tròn xoay tuyệt đẹp có đỉnh nhọn tại gốc tọa độ. "
            "Chính vì cái đỉnh nhọn này mà tại điểm không không, chuẩn Ơ-clit không hề khả vi và không tồn tại gradient. "
            "Hơn nữa, nếu bạn đi dọc theo bất kỳ tia thẳng nào xuất phát từ gốc tọa độ, lát cắt của mặt nón chỉ là một đường thẳng có độ cong bằng không. "
            "Điều đó lý giải vì sao chuẩn Ơ-clit là hàm lồi, nhưng tuyệt đối không phải hàm lồi chặt."
        ),
        (
            "s2_triangle_cs",
            39.2,
            75.8,
            "Cách chứng minh đầu tiên và tổng quát nhất cho mọi điểm trên không gian, kể cả đỉnh nhọn gốc tọa độ, dựa vào bất đẳng thức tam giác và bất đẳng thức Cô-si Sờ-vát. "
            "Đặt u bằng thê-ta ích và vê bằng một trừ thê-ta nhân y. Độ dài cạnh tổng u cộng vê của tam giác luôn nhỏ hơn hoặc bằng tổng độ dài hai cạnh u và vê. "
            "Khai triển bình phương với tích vô hướng Cô-si Sờ-vát cho thấy dấu bằng chỉ xảy ra khi ích và y nằm trên cùng một tia xuất phát từ gốc, khẳng định tính lồi không chặt."
        ),
        (
            "s3_hessian_ex",
            77.0,
            117.0,
            "Với các điểm khác không, cách thứ hai là tính trực tiếp ma trận Hessian, chẳng hạn tại điểm ích bằng ba, bốn có chuẩn bằng năm và gradient là không phẩy sáu, không phẩy tám. "
            "Ma trận Hessian tính ra bằng một phần một trăm hai mươi lăm của ma trận mười sáu, âm mười hai, âm mười hai, chín, có vết bằng không phẩy hai và định thức bằng không. "
            "Khi xoay véc-tơ kiểm tra quanh điểm này, độ cong theo phương bán kính bằng đúng giá trị riêng lam-đa hai bằng không, còn theo phương tiếp tuyến đạt lam-đa một bằng không phẩy hai. "
            "Cả hai giá trị riêng đều không âm, chứng tỏ Hessian bán xác định dương."
        ),
        (
            "s4_norm_vs_sq",
            118.2,
            154.3,
            "Một sự phân biệt rất quan trọng trong học máy là giữa chuẩn Ơ-clit và bình phương của nó. "
            "Khi cắt dọc qua gốc tọa độ, chuẩn Ơ-clit tạo thành chữ Vê nhọn tại không, độ cong bằng không trên hai nhánh. "
            "Ngược lại, bình phương chuẩn là một pa-ra-bon trơn nhẵn khắp nơi với đạo hàm bậc hai bằng dương hai, tức là hàm hai-lồi mạnh. "
            "Vì vậy trong thực tế, chuẩn bậc nhất dùng làm thành phần phạt Gờ-rúp Lát-xô tạo nghiệm thưa, còn bình phương chuẩn dùng trong hồi quy bình phương tối thiểu."
        ),
        (
            "s5_summary",
            155.5,
            183.5,
            "Tổng kết ba góc nhìn chứng minh chuẩn Ơ-clit là hàm lồi. "
            "Thứ nhất, dùng định nghĩa kết hợp bất đẳng thức Cô-si Sờ-vát. "
            "Thứ hai, tại mọi điểm khác không, ma trận Hessian có một giá trị riêng bằng không theo phương tia và các giá trị riêng dương theo phương vuông góc. "
            "Thứ ba, tính thuần nhất dương cộng bất đẳng thức tam giác chứng minh được cho mọi chuẩn pê bất kỳ. "
            "Và cuối cùng, luôn phân biệt rõ chuẩn Ơ-clit chỉ lồi, còn bình phương chuẩn mới trơn và lồi mạnh."
        ),
    ],

    "opt-0380-convex-functions-applications.mp4": [
        (
            "s1_cross_entropy",
            1.8,
            41.2,
            "Trong học sâu hiện đại, lớp phân loại cuối cùng thực chất là một bài toán tối ưu lồi theo véc-tơ lo-gít zét! "
            "Xét ví dụ trong bài học với zét bằng hai, một, không và nhãn đúng là lớp một. Tổng hàm mũ bằng mười một phẩy một không bảy, cho giá trị mất mát Crót En-trô-pi khoảng không phẩy bốn không tám. "
            "Xác suất Xóp-mắc tương ứng là không phẩy sáu sáu năm, không phẩy hai bốn năm và không phẩy không chín không, nên gradient chính bằng hiệu pê trừ e một. "
            "Vì ma trận Hessian có dạng đường chéo pê trừ pê nhân pê chuyển vị luôn bán xác định dương, hàm mất mát Crót En-trô-pi hoàn toàn lồi theo lo-gít zét."
        ),
        (
            "s2_temp_scaling",
            42.2,
            76.8,
            "Ứng dụng thứ hai cực kỳ gọn nhẹ là hiệu chỉnh độ tự tin của mạng nơ-ron bằng phương pháp chia nhiệt độ Tê. "
            "Thay vì dùng trực tiếp zét, ta đưa vào hàm Xóp-mắc tỷ số zét chia cho Tê. "
            "Khi Tê quá nhỏ dưới không phẩy sáu, phân phối xác suất trở nên nhọn gắt và mạng bị quá tự tin; khi Tê lớn trên hai, phân phối dần phẳng về đều nhau. "
            "Nhờ tính lồi của Crót En-trô-pi theo tỷ số zét trên Tê, việc tìm nhiệt độ Tê sao tối ưu trên tập kiểm định chỉ là một bài toán tối ưu lồi một chiều rất nhanh."
        ),
        (
            "s3_neural_collapse",
            78.0,
            116.5,
            "Sang giai đoạn cuối của quá trình huấn luyện sâu, một hiện tượng hình học kỳ thú mang tên Sụp đổ Nơ-ron sẽ tự động xuất hiện. "
            "Đầu tiên, toàn bộ các điểm đặc trưng cùng một lớp sẽ co cụm chặt về đúng tâm lớp của chúng, khiến phương sai nội lớp tiến về không. "
            "Tiếp theo, ba tâm lớp tự đẩy nhau ra để tạo thành một tam giác đều đối xứng cực đại với các góc một trăm hai mươi độ, gọi là cấu trúc Xim-plếch E T ép. "
            "Đồng thời, các véc-tơ trọng số của bộ phân loại cũng tự xoay thẳng hàng hoàn hảo với từng tâm lớp."
        ),
        (
            "s4_infonce_clip",
            117.8,
            154.2,
            "Cấu trúc lồi lốc-xăm-ếch còn là trái tim của hàm mất mát tương phản In-phô En Xi I trong các mô hình đa phương thức như Cờ-líp. "
            "Hàm mất mát này chia làm hai lực đối lập trên mặt cầu đơn vị: lực liên kết kéo véc-tơ mẫu dương vê cộng tiến sát vào véc-tơ neo u để tăng tích vô hướng. "
            "Trong khi đó, thành phần lốc-xăm-ếch đẩy các mẫu âm vê một tới vê năm tỏa đều ra khắp mặt cầu, tối đa hóa tính đồng nhất. "
            "Nhờ tính lồi theo từng véc-tơ đặc trưng khi cố định phần còn lại, quá trình tối ưu luôn ổn định và cân bằng."
        ),
        (
            "s5_summary",
            155.5,
            183.5,
            "Điểm cốt lõi cần nhớ là cả bốn ứng dụng lớn này đều đứng trên cùng một khối xây dựng lồi: hàm lốc-xăm-ếch. "
            "Một là Crót En-trô-pi lồi theo lo-gít lớp cuối. "
            "Hai là chia nhiệt độ Tê trở thành bài toán hiệu chỉnh lồi một chiều. "
            "Ba là Sụp đổ Nơ-ron dẫn các đặc trưng hội tụ về tam giác đối xứng Xim-plếch E T ép. "
            "Và bốn là In-phô En Xi I tạo cân bằng giữa liên kết mẫu dương và phân bố đều mẫu âm."
        ),
    ],

    "opt-0390-convex-functions-quiz.mp4": [
        (
            "s1_hierarchy",
            1.8,
            39.2,
            "Trước khi bước vào hai mươi lăm câu trắc nghiệm Chương ba, hãy nắm chắc chốt kiểm tra số một về bốn tầng phân cấp của tính lồi. "
            "Ở tầng cao nhất, ích bình là hàm lồi mạnh với đạo hàm bậc hai luôn lớn hơn hoặc bằng hai. "
            "Hạ xuống tầng hai, e mũ ích là hàm lồi chặt vì đạo hàm bậc hai luôn dương, nhưng không lồi mạnh vì độ cong tiến về không khi ích về âm vô cùng. "
            "Tầng ba là giá trị tuyệt đối của ích, lồi nhưng có đoạn thẳng; còn tầng bốn là ích lập phương, chỉ giả lồi chứ không hề lồi. Chiều ngược lại luôn sai!"
        ),
        (
            "s2_trap_sqrt",
            40.2,
            75.5,
            "Bây giờ ta giải mã hàm bẫy số một: ép ích bằng trừ căn bậc hai của ích với ích dương. "
            "Rất nhiều bạn thấy dấu trừ phía trước liền vội kết luận đây là hàm lõm, nhưng đó là một cái bẫy! "
            "Khi tính đạo hàm bậc một, ta được trừ một trên hai căn ích, tức hàm giảm dần nhưng độ dốc lại tăng dần từ âm vô cùng tiến về không. "
            "Lấy tiếp đạo hàm bậc hai, ta thu được dương một trên bốn ích mũ ba phần hai, luôn dương trên toàn miền xác định, khẳng định hàm này lồi chặt."
        ),
        (
            "s3_trap_saddle",
            76.8,
            112.0,
            "Hàm bẫy số hai là hàm tích hai biến gờ ích một ích hai, một mặt yên ngựa điển hình. "
            "Ta kiểm tra nhanh bằng cách cắt qua gốc tọa độ theo góc thê-ta, thu được hàm một biến một phần hai tê bình nhân xin hai thê-ta. "
            "Tại góc bốn mươi lăm độ, lát cắt là pa-ra-bon cong lên ứng với giá trị riêng lam-đa một bằng dương một. "
            "Nhưng khi xoay sang góc một trăm ba mươi lăm độ, lát cắt đảo chiều cong xuống với lam-đa hai bằng âm một, nên hàm vừa không lồi vừa không lõm."
        ),
        (
            "s4_trap_qol",
            113.2,
            151.0,
            "Hàm bẫy số ba là hàm phân thức bậc hai trên tuyến tính: hát ích y bằng ích bình chia y trên nửa mặt phẳng y dương. "
            "Nhìn vào phép chia cho y dễ khiến ta e ngại, nhưng thật ra ma trận Hessian của nó bằng hai trên y mũ ba nhân tích ngoài của véc-tơ y, trừ ích với chính nó. "
            "Vì đây là ma trận hạng một có dạng bình phương hoàn hảo nên mọi dạng toàn phương đều không âm, chứng tỏ Hessian luôn bán xác định dương. "
            "Mẹo nhớ nhanh: đây chính là hàm phối cảnh của hàm lồi ích bình!"
        ),
        (
            "s5_summary",
            152.2,
            180.5,
            "Chốt nhanh bốn nguyên tắc vàng trước khi làm bài trắc nghiệm Chương ba. "
            "Chốt một: phân cấp lồi mạnh suy ra lồi chặt, suy ra lồi, suy ra giả lồi, không được suy ngược. "
            "Chốt hai: hợp thành hát của gờ giữ tính lồi khi hát lồi không giảm và gờ lồi. "
            "Chốt ba: hàm liên hợp ép sao luôn luôn lồi bất kể ép ban đầu ra sao. "
            "Chốt bốn: hàm log-lồi luôn lồi, nhưng hàm log-lõm như Gau-xơ hay ích bình thì chưa chắc đã lõm!"
        ),
    ],

    "opt-0395-convex-functions-exercises.mp4": [
        (
            "s1_subdiff_fan",
            1.8,
            38.8,
            "Trong bài tập thực hành cuối Chương ba, hãy bắt đầu với hàm không trơn ép ích bằng trị tuyệt đối của ích trừ hai cộng ích bình. "
            "Tại điểm gấp khúc ích bằng hai, hàm số bị gãy góc nên không tồn tại đạo hàm thông thường. "
            "Tuy nhiên, nếu tiến từ bên trái, đạo hàm hai ích trừ một tiến tới độ dốc ba; còn tiến từ bên phải, đạo hàm hai ích cộng một tiến tới độ dốc năm. "
            "Tất cả các đường thẳng đi qua điểm gấp khúc với độ dốc gờ nằm trong đoạn từ ba đến năm đều nằm hoàn toàn dưới đồ thị, tạo thành quạt dưới vi phân đóng từ ba đến năm."
        ),
        (
            "s2_optimality",
            39.8,
            78.8,
            "Từ quạt dưới vi phân, ta áp dụng điều kiện tối ưu không trơn: ích sao là cực tiểu toàn cục khi và chỉ khi không thuộc về dưới vi phân tại ích sao. "
            "Kiểm tra tại điểm gấp khúc ích bằng hai: số không rõ ràng không nằm trong đoạn từ ba đến năm, nên đây không phải cực tiểu! "
            "Lùi sang nhánh trái ích nhỏ hơn hai, ta giải phương trình hai ích trừ một bằng không và tìm được nghiệm duy nhất ích sao bằng không phẩy năm. "
            "Tại đây giá trị cực tiểu đạt một phẩy bảy lăm, nhỏ hơn hẳn giá trị bốn tại điểm gấp khúc."
        ),
        (
            "s3_abs_relu",
            80.0,
            116.0,
            "Tiếp theo ở bài tập bốn, hãy so sánh dưới vi phân tại gốc không của hai hàm không trơn quen thuộc nhất trong học máy. "
            "Với hàm trị tuyệt đối của ích trong hồi quy Lát-xô, dưới vi phân tại không trải rộng từ âm một đến dương một, chứa số không nên không chính là cực tiểu toàn cục. "
            "Còn với hàm kích hoạt Rê-lu lấy cực đại giữa không và ích, độ dốc bên trái bằng không và bên phải bằng một, nên dưới vi phân tại không là đoạn từ không đến một. "
            "Ngoài ra từ bài tập ba, hàm liên hợp của trị tuyệt đối chính là hàm chỉ thị trên đoạn từ âm một đến một."
        ),
        (
            "s4_jensen_amgm",
            117.4,
            153.4,
            "Bài tập năm minh họa sức mạnh tuyệt đẹp của bất đẳng thức Giăng-xen khi áp dụng cho hàm lồi trừ lốc ích. "
            "Bất đẳng thức dây cung phát biểu rằng giá trị hàm tại trung điểm ích một cộng ích hai chia đôi luôn nhỏ hơn hoặc bằng trung bình cộng giá trị hàm tại hai đầu mút. "
            "Chỉ cần đổi dấu và lấy hàm mũ hai vế, bất đẳng thức trung bình cộng lớn hơn hoặc bằng trung bình nhân hiện ra ngay lập tức chỉ trong hai dòng biến đổi! "
            "Tương tự, bất đẳng thức Giăng-xen cũng là chìa khóa chứng minh Hôn-đơ, Giăng và tính không âm của phân kỳ Ca-Eo."
        ),
        (
            "s5_summary",
            154.6,
            182.8,
            "Cùng tổng kết năm trụ cột thực hành của Chương ba. "
            "Một là thành thạo ba cách kiểm tra tính lồi bằng định nghĩa, Hessian và quy tắc hợp thành. "
            "Hai là tính hàm liên hợp ép sao và định lý hai lần liên hợp. "
            "Ba là sử dụng dưới vi phân tại các điểm gấp khúc không trơn. "
            "Bốn là kiểm tra điều kiện tối ưu không thuộc dưới vi phân để tìm cực tiểu toàn cục. "
            "Và năm là vận dụng bất đẳng thức Giăng-xen cùng hàm phối cảnh cho các bài toán thống kê và học máy."
        ),
    ],
}
