"""Vietnamese narration scripts for Chapter 00 Part 2 (9 reels) using VieNeu-TTS.

VO_SCRIPTS maps each MP4 filename to a list of (sid, start_sec, max_end_sec, spoken_text) tuples.
All math symbols are spelled out naturally in spoken Vietnamese.
"""

VO_SCRIPTS = {
    "opt-0030-real-analysis-overview.mp4": [
        (
            "s1_open_closed",
            1.2,
            35.2,
            "Chào bạn! Trước khi chạy bất kỳ thuật toán tối ưu nào, câu hỏi đầu tiên luôn là: "
            "miền tìm kiếm của chúng ta là tập mở hay tập đóng? "
            "Hãy nhìn vào đĩa tròn trong không gian R n. Với tập mở chuẩn Euclid của x nhỏ hơn một, "
            "mọi điểm bên trong đều có một hình cầu bán kính epsilon nằm trọn trong miền. "
            "Nhưng khi điểm thăm dò tiến sát ra đường biên chuẩn bằng một, dù thu nhỏ epsilon đến đâu, "
            "hình cầu vẫn cắt ra ngoài. Chỉ khi đóng kín đường biên lại thành tập vừa đóng vừa bị chặn, "
            "ta mới có tập compact, nơi định lý Weierstrass đảm bảo hàm liên tục luôn đạt cực tiểu.",
        ),
        (
            "s2_inf_min",
            38.0,
            80.2,
            "Một dấu ngoặc tròn hay ngoặc vuông cũng có thể quyết định sự tồn tại của nghiệm. "
            "Xét bài toán cực tiểu hóa f x bằng x trên nửa khoảng mở từ không đến một. "
            "Ta có thể cho dãy x k bằng một phần hai mũ k tiến sát về không, "
            "giá trị hàm giảm mãi về cận dưới đúng infimum bằng không, nhưng không bao giờ chạm được số không "
            "vì điểm không không thuộc miền. Ngược lại, chỉ cần đóng ngoặc vuông tại không thành đoạn đóng không một, "
            "tập trở thành compact và nghiệm tối ưu x sao bằng không lập tức xuất hiện.",
        ),
        (
            "s3_slater",
            83.0,
            120.2,
            "Trong bài toán tối ưu thực tế, miền khả thi D chính là giao của nhiều tập ràng buộc, "
            "ví dụ g một của x nhỏ hơn hoặc bằng không giao với g hai của x nhỏ hơn hoặc bằng không. "
            "Việc luôn dùng bất đẳng thức lỏng nhỏ hơn hoặc bằng giúp miền D giữ được tính đóng. "
            "Đặc biệt, khi hai miền giao nhau và có ít nhất một điểm Slater x ngã nằm hẳn trong phần trong, "
            "tức g i tại x ngã nhỏ hơn hẳn không, điều kiện Slater được thỏa mãn "
            "để định lý KKT trở thành điều kiện cần cho cực trị.",
        ),
        (
            "s4_epigraph",
            123.0,
            159.0,
            "Cuối cùng là biểu đồ trên epigraph của f, cây cầu nối trực tiếp giữa hàm số và tập hợp. "
            "Epigraph gồm mọi cặp điểm x và t sao cho t lớn hơn hoặc bằng f x, tức toàn bộ vùng nằm phía trên đồ thị. "
            "Quan sát điểm thử nghiệm dâng từ dưới lên: chỉ khi vượt qua đường cong màu xanh lam, "
            "nó mới bước vào epigraph. Tính chất vàng là: f nửa liên tục dưới khi và chỉ khi epigraph là tập đóng, "
            "và f là hàm lồi khi và chỉ khi epigraph là một tập lồi.",
        ),
        (
            "s5_summary",
            162.0,
            183.0,
            "Tóm lại bốn ý cốt lõi của giải tích thực: "
            "một, tập compact trong không gian R n tương đương đóng và bị chặn; "
            "hai, trên miền mở có thể có infimum nhưng không có min; "
            "ba, luôn dùng bất đẳng thức lỏng để giữ miền khả thi đóng; "
            "và bốn, epigraph đóng hay lồi phản ánh trực tiếp tính chất của hàm mục tiêu.",
        ),
    ],
    "opt-0031-set-theory.mp4": [
        (
            "s1_feasible_poly",
            1.2,
            37.5,
            "Chào bạn! Trong tối ưu hóa, mọi bài toán có ràng buộc đều bắt đầu bằng việc dựng miền khả thi D "
            "từ phép giao các tập hợp. Hãy xem ví dụ cực tiểu hóa f bằng trừ hai x một trừ ba x hai. "
            "Đầu tiên, tập S hai giữ x một và x hai lớn hơn hoặc bằng không ở góc phần tư thứ nhất. "
            "Tiếp theo, giao thêm S ba với x một nhỏ hơn hoặc bằng ba để giới hạn sản phẩm thứ nhất. "
            "Cuối cùng, cắt thêm ràng buộc tài nguyên S một là x một cộng x hai nhỏ hơn hoặc bằng bốn, "
            "ta thu được đa giác lồi khép kín D với bốn đỉnh A, B, C và E.",
        ),
        (
            "s2_level_sweep",
            40.2,
            81.2,
            "Bây giờ hãy quét đường mức f bằng trừ hai x một trừ ba x hai bằng c đi qua miền D. "
            "Tại đỉnh A không không, hàm bằng không. Trượt dần xuống dưới, tại B ba không hàm bằng âm sáu, "
            "tại C ba một hàm bằng âm chín, và khi chạm tới đỉnh E không bốn, "
            "hàm đạt cực tiểu toàn cục âm mười hai. "
            "Nhưng hãy cẩn thận: nếu ta bỏ mất ràng buộc S một, miền D sẽ mở toang lên trên, "
            "không còn bị chặn, và giá trị hàm sẽ lao thẳng xuống âm vô cực mà không có nghiệm.",
        ),
        (
            "s3_ops_demorgan",
            84.0,
            119.2,
            "Vì sao miền khả thi thường đẹp hơn khi dùng phép giao? "
            "Với hai tập A gồm một, hai, ba và B gồm ba, bốn, năm, phép giao lấy phần tử chung là ba, "
            "tương ứng việc thỏa mãn đồng thời mọi ràng buộc. Quan trọng hơn, giao của các tập lồi luôn là tập lồi. "
            "Ngược lại, nhìn hai đĩa tròn màu xanh phía dưới: hợp của chúng không hề lồi, "
            "vì đoạn thẳng nối hai tâm lại rơi ra ngoài. Đừng quên hai luật De Morgan giúp ta đổi phủ định của hợp thành giao của các phần bù.",
        ),
        (
            "s4_sublevel",
            122.0,
            161.2,
            "Khái niệm tập hợp còn kết nối trực tiếp với hàm số qua tích Descartes R nhân R. "
            "Với hàm parabol f x bằng x bình, biểu đồ trên epigraph là toàn bộ miền t lớn hơn hoặc bằng x bình. "
            "Khi ta cắt ngang ở độ cao alpha và chiếu xuống trục hoành, "
            "ta thu được ảnh ngược của đoạn từ âm vô cực đến alpha, chính là đoạn từ trừ căn alpha đến cộng căn alpha. "
            "Đây gọi là tập mức dưới. Khi hàm f lồi, epigraph lồi và mọi tập mức dưới đều lồi.",
        ),
        (
            "s5_summary",
            164.0,
            185.5,
            "Tóm tắt ngắn gọn bốn quy tắc tập hợp trong tối ưu hóa: "
            "miền khả thi là phép giao của tất cả các tập ràng buộc; "
            "giao các tập lồi luôn giữ nguyên tính lồi, còn hợp thì thường phá vỡ nó; "
            "quy hoạch tuyến tính luôn đạt cực trị tại đỉnh như điểm E không bốn; "
            "và epigraph cùng tập mức dưới là ngôn ngữ định nghĩa hàm lồi.",
        ),
    ],
    "opt-0032-real-topology.mp4": [
        (
            "s1_open_balls",
            1.2,
            38.5,
            "Chào bạn! Tôpô trong giải tích thực nghe có vẻ trừu tượng, nhưng lại trả lời câu hỏi sống còn: "
            "khi nào bài toán tối ưu chắc chắn có nghiệm? "
            "Mọi thứ bắt đầu từ quả cầu mở B x epsilon, tập hợp các điểm cách x một khoảng nhỏ hơn epsilon. "
            "Khi điểm x nằm trong đĩa mở S bán kính hai, ta luôn tìm được một quả cầu an toàn nằm gọn bên trong S, "
            "gọi là điểm trong. Nhưng khi x bước ra đúng đường biên chuẩn bằng hai, "
            "dù thu nhỏ epsilon đến mấy, quả cầu vẫn cắt cả S lẫn phần bù bên ngoài.",
        ),
        (
            "s2_projection",
            41.5,
            81.8,
            "Hãy xem hậu quả của việc thiếu đường biên qua bài toán chiếu điểm p ba không lên đĩa mở S bán kính hai. "
            "Ta xét dãy điểm x k bằng hai trừ một phần k, không. Khi k tăng dần lên hai mươi lăm, "
            "khoảng cách từ x k tới p tiến sát về một, nhưng điểm giới hạn hai không lại bị đục lỗ vì không thuộc S. "
            "Do đó trên tập mở S, infimum bằng một nhưng vô nghiệm. "
            "Chỉ cần đóng kín đường biên thành bao đóng compact của S, nghiệm x sao bằng hai không lập tức khóa chặt.",
        ),
        (
            "s3_heine_borel",
            84.5,
            121.5,
            "Định lý Heine-Borel phát biểu rất gọn: trong không gian R n, một tập là compact khi và chỉ khi "
            "nó vừa đóng vừa bị chặn. Kết hợp với định lý Weierstrass, hàm liên tục trên tập compact luôn đạt cả min lẫn max, "
            "như đường cong đầu tiên trên đoạn đóng a b. "
            "Nếu thiếu tính đóng như khoảng mở không một, hàm f x bằng x chạy về không nhưng hụt biên. "
            "Còn nếu thiếu tính bị chặn như nửa đường thẳng từ không đến vô cực, hàm e mũ trừ x giảm mãi về không mà không có đáy.",
        ),
        (
            "s4_portfolio",
            124.5,
            159.5,
            "Bây giờ ta ứng dụng ngay vào bài toán danh mục đầu tư: cực tiểu hóa rủi ro w chuyển vị Sigma w "
            "trên đơn hình xác suất S gồm các trọng số không âm có tổng bằng một. "
            "Vì S vừa đóng vừa bị chặn giữa không và một, S là một tập compact. "
            "Hàm rủi ro bậc hai lại liên tục, nên định lý Weierstrass đảm bảo chắc chắn có nghiệm. "
            "Khi các đường mức elip phình to dần, nó sẽ tiếp xúc hoàn hảo với đoạn thẳng S tại w sao bằng không phẩy hai hai, không phẩy bảy tám.",
        ),
        (
            "s5_summary",
            162.5,
            183.8,
            "Bốn điểm cốt lõi về tôpô thực bạn cần nhớ: "
            "quả cầu mở giúp phân biệt rạch ròi điểm trong và điểm biên; "
            "tập đóng giữ lại được giới hạn của mọi dãy hội tụ; "
            "theo Heine-Borel, trong R n thì compact đồng nghĩa đóng và bị chặn; "
            "và theo Weierstrass, hàm liên tục trên tập compact luôn có cực tiểu và cực đại.",
        ),
    ],
    "opt-0040-prob-stats-overview.mp4": [
        (
            "s1_priors",
            1.2,
            35.2,
            "Chào bạn! Xác suất thống kê và tối ưu hóa thực chất là hai mặt của cùng một đồng xu. "
            "Khi ta lấy âm logarit của hàm hợp lý trong ước lượng hợp lý cực đại, "
            "ta thu được chính xác hàm mất mát để tối ưu. "
            "Tương tự, phân phối tiên nghiệm trong ước lượng hậu nghiệm cực đại sinh ra trực tiếp số hạng điều chuẩn. "
            "Nếu chọn phân phối Gauss có đỉnh tròn trơn, âm log cho ta phạt bình phương L hai, tức Ridge. "
            "Còn nếu biến đổi sang phân phối Laplace có đỉnh nhọn tại không, ta nhận ngay phạt trị tuyệt đối L một, tức Lasso.",
        ),
        (
            "s2_l2_l1",
            38.0,
            81.5,
            "Để thấy rõ sự khác biệt, xét bốn phép đo y gồm hai, bốn, năm và chín. "
            "Ta cần chọn một đại diện theta tốt nhất. Với sai số bình phương L hai màu xanh lam, "
            "đường cong parabol có đáy duy nhất tại theta hai sao bằng năm, chính là giá trị trung bình. "
            "Còn với sai số tuyệt đối L một màu hồng, đồ thị gấp khúc tạo thành một đáy phẳng từ bốn đến năm "
            "với giá trị nhỏ nhất bằng hai, chính là vùng trung vị. Tại theta bằng sáu, L một tăng lên hai phẩy năm nên đoạn bốn năm tối ưu tuyệt đối.",
        ),
        (
            "s3_outlier",
            84.2,
            123.8,
            "Bây giờ hãy làm một phép thử căng thẳng: giả sử phép đo cuối cùng y bốn bị nhiễu nặng, "
            "tăng vọt từ chín lên ba mươi bảy rồi chín trăm. "
            "Hãy quan sát mũi tên vàng: giá trị trung bình tối ưu theo L hai bị kéo tuột sang phải theo điểm ngoại lai. "
            "Trong khi đó, thanh xanh ngọc biểu diễn trung vị từ bốn đến năm của L một vẫn đứng yên bất biến một trăm phần trăm. "
            "Đó là lý do hàm mất mát L một kháng nhiễu ngoại lai cực kỳ bền vững.",
        ),
        (
            "s4_jensen",
            126.5,
            162.8,
            "Cầu nối toán học đẹp nhất giữa xác suất và tính lồi chính là bất đẳng thức Jensen. "
            "Với mọi hàm lồi f, dây cung nối hai điểm bất kỳ trên đồ thị luôn nằm phía trên đường cong. "
            "Khi trọng số xác suất chạy dọc từ trái sang phải, điểm trên dây cung là kỳ vọng của f X, "
            "còn điểm trên đồ thị là f của kỳ vọng X. "
            "Vì vậy f của E X luôn nhỏ hơn hoặc bằng E của f X, nền tảng cho phân kỳ KL không âm và thuật toán EM.",
        ),
        (
            "s5_summary",
            165.5,
            186.5,
            "Tóm lại bốn ý chính của bài tổng quan xác suất thống kê: "
            "ước lượng hợp lý cực đại biến bài toán học máy thành cực tiểu hóa trung bình mất mát; "
            "mất mát L hai cho trung bình còn L một cho trung vị kháng nhiễu; "
            "tiên nghiệm trong ước lượng hậu nghiệm cực đại chính là điều chuẩn; "
            "và bất đẳng thức Jensen nối trực tiếp kỳ vọng xác suất với tính lồi.",
        ),
    ],
    "opt-0041-probability-basics.mp4": [
        (
            "s1_kolmogorov",
            1.2,
            34.2,
            "Chào bạn! Để tối ưu hóa dưới sự bất định, ta cần ngôn ngữ chặt chẽ của lý thuyết xác suất. "
            "Năm một chín ba ba, Kolmogorov đặt ra chỉ ba tiên đề: xác suất luôn không âm, "
            "xác suất của toàn không gian mẫu bằng một, và xác suất hợp các biến cố xung khắc bằng tổng từng phần. "
            "Về mặt hình học, mọi phân phối rời rạc ba trạng thái p một, p hai, p ba "
            "đều là một điểm di chuyển trong tam giác đơn hình, nơi tổng ba thanh đo bên dưới luôn khóa chặt bằng đúng một.",
        ),
        (
            "s2_cond_indep",
            37.0,
            76.0,
            "Tiếp theo là xác suất có điều kiện: xác suất của A biết B bằng xác suất A giao B chia cho xác suất B, "
            "tức thu hẹp không gian mẫu về riêng vòng tròn B. "
            "Trong ví dụ bài học với xác suất A bằng không phẩy bốn và xác suất B bằng không phẩy năm, "
            "khi hai vòng tròn chồng lên nhau sao cho phần giao bằng không phẩy hai, đúng bằng tích không phẩy bốn nhân không phẩy năm, "
            "thì xác suất của A biết B vẫn bằng không phẩy bốn. Biết B xảy ra không hề đổi khả năng của A, nghĩa là A và B độc lập.",
        ),
        (
            "s3_bayes",
            78.8,
            121.8,
            "Định lý Bayes thường mang lại những kết quả rất ngược trực giác. "
            "Xét một nghìn sản phẩm với tỷ lệ lỗi hiếm hai phần trăm, tức hai mươi sản phẩm lỗi màu vàng. "
            "Cảm biến có độ nhạy chín mươi lăm phần trăm và tỷ lệ báo giả năm phần trăm. "
            "Khi đèn đỏ bật lên, ta có khoảng mười chín ca lỗi thật màu xanh ngọc, "
            "nhưng lại có tới bốn mươi chín ca báo giả màu đỏ từ chín trăm tám mươi sản phẩm đạt chuẩn. "
            "Vì vậy xác suất thực sự bị lỗi khi có báo động chỉ là mười chín chia sáu mươi tám, xấp xỉ hai mươi bảy phẩy chín bốn phần trăm.",
        ),
        (
            "s4_log_trick",
            124.5,
            159.5,
            "Khi có n mẫu dữ liệu độc lập, xác suất đồng thời là tích của n xác suất thành phần. "
            "Nhưng hãy nhìn đồ thị màu đỏ phía trên: nếu nhân liên tiếp không phẩy ba hai mươi lần, "
            "tích sụp xuống ba phẩy năm nhân mười mũ trừ mười một và nhanh chóng tràn số dưới trên máy tính. "
            "Mẹo kinh điển là lấy logarit tự nhiên để biến tích thành tổng: "
            "hai mươi nhân log không phẩy ba cho đường thẳng mượt mà âm hai mươi bốn phẩy không tám, cực kỳ ổn định cho tối ưu.",
        ),
        (
            "s5_summary",
            162.2,
            183.8,
            "Tóm tắt bốn ý nền tảng của xác suất cơ bản: "
            "ba tiên đề Kolmogorov đặt mọi phân phối rời rạc lên đơn hình xác suất; "
            "định lý Bayes cập nhật xác suất hậu nghiệm như hai mươi bảy phẩy chín bốn phần trăm ở ví dụ cảm biến; "
            "tính độc lập kết hợp logarit biến phép nhân dễ tràn số thành phép cộng tuyến tính; "
            "và kỳ vọng cùng hiệp phương sai là đầu vào trực tiếp cho tối ưu.",
        ),
    ],
    "opt-0042-probability-distributions.mp4": [
        (
            "s1_discrete",
            1.2,
            36.2,
            "Chào bạn! Mỗi phân phối xác suất phổ biến trong thống kê đều ẩn chứa một hàm mất mát quen thuộc. "
            "Ở nhóm rời rạc cho dữ liệu đếm và phân loại, đầu tiên là phân phối Nhị thức B mười, p: "
            "khi ta kéo xác suất thành công p từ không phẩy hai lên không phẩy tám, "
            "đỉnh phân phối dịch chuyển mượt mà sang phải theo kỳ vọng bằng mười nhân p. "
            "Tiếp theo là phân phối Poisson với tham số lambda đếm số sự kiện xảy ra: "
            "khi lambda tăng từ một phẩy hai lên sáu, cột xác suất giãn rộng vì cả kỳ vọng lẫn phương sai đều bằng lambda.",
        ),
        (
            "s2_continuous_log_concave",
            39.0,
            73.5,
            "Chuyển sang phân phối liên tục, hãy so sánh hai mật độ đối xứng quanh không ở đồ thị trên: "
            "đường cong Gauss màu xanh lam có đuôi giảm rất nhanh, còn đường cong Laplace màu hồng có đỉnh nhọn và đuôi dày hơn. "
            "Điều kỳ diệu hiện ra ngay ở đồ thị dưới khi ta lấy trừ logarit mật độ: "
            "Gauss biến thành parabol một phần hai x bình, chính là mất mát L hai; "
            "còn Laplace biến thành chữ V trị tuyệt đối của x, chính là mất mát L một. Cả hai đều lồi đẹp nhờ tính log-lõm.",
        ),
        (
            "s3_worked_126",
            76.2,
            119.5,
            "Hãy kiểm chứng trực tiếp trên bộ dữ liệu mẫu gồm một, hai và sáu, trong đó số sáu nằm khá xa. "
            "Nếu tối ưu âm log-hợp lý Gauss tức tổng bình phương sai số, đường cong màu xanh chạm đáy tại muy mũ bằng ba, "
            "bị kéo lệch hẳn về phía điểm ngoại lai sáu. "
            "Ngược lại, với âm log-hợp lý Laplace là tổng trị tuyệt đối, tại muy bằng hai giá trị hàm bằng năm, "
            "nhỏ hơn mức sáu tại muy bằng ba. Đổi giả thiết nhiễu sang Laplace lập tức đưa nghiệm từ trung bình về trung vị.",
        ),
        (
            "s4_mvn",
            122.2,
            159.5,
            "Trong không gian nhiều chiều, phân phối chuẩn đa biến N muy, Sigma được đặc trưng bởi ma trận hiệp phương sai Sigma xác định dương. "
            "Các đường đồng mức của mật độ tạo thành những họ ellipsoid lồi đồng tâm. "
            "Khi ta xoay hệ số tương quan rho từ âm không phẩy tám qua không đến dương không phẩy tám, "
            "các ellipsoid xoay trục chính theo hướng tương quan và định thức của Sigma bằng một trừ rho bình luôn dương. "
            "Trong tối ưu, tiên nghiệm Gauss ứng với điều chuẩn Ridge L hai, còn Laplace ứng với Lasso L một.",
        ),
        (
            "s5_summary",
            162.2,
            183.8,
            "Tóm lại bốn ý cốt lõi về các phân phối xác suất: "
            "Bernoulli và Categorical sinh ra hàm mất mát Cross-Entropy lồi; "
            "Gauss cho nghiệm trung bình L hai trong khi Laplace cho nghiệm trung vị L một kháng nhiễu; "
            "phân phối log-lõm tự động tạo ra bài toán tối ưu lồi; "
            "và phân phối chuẩn đa biến tạo nên cấu trúc ellipsoid cùng điều chuẩn L hai.",
        ),
    ],
    "opt-0043-likelihood-mle.mp4": [
        (
            "s1_prob_vs_lik",
            1.2,
            34.8,
            "Chào bạn! Rất nhiều người hay nhầm lẫn giữa xác suất và hàm hợp lý likelihood. "
            "Xác suất đi theo chiều xuôi: cố định tham số p của đồng xu để dự đoán số mặt ngửa. "
            "Còn likelihood đi theo chiều ngược: dữ liệu đã quan sát xong, ví dụ tung mười lần thấy bảy ngửa, ba sấp, "
            "ta giữ cố định dữ liệu và thay đổi tham số p từ không đến một để xem giá trị p nào hợp lý nhất. "
            "Lưu ý quan trọng: hàm L p không phải phân phối xác suất theo p vì tích phân của nó không bằng một, nhưng đỉnh vẫn đạt tại p bằng không phẩy bảy.",
        ),
        (
            "s2_coin_loglik",
            37.5,
            80.5,
            "Thay vì tối đa hóa trực tiếp tích p mũ bảy nhân một trừ p mũ ba, ta lấy logarit để được hàm log-hợp lý "
            "l p bằng bảy ln p cộng ba ln một trừ p. "
            "Quan sát tiếp tuyến trượt dọc theo đường cong lõm màu xanh lam: "
            "cho đạo hàm bậc nhất l phẩy bằng bảy chia p trừ ba chia một trừ p bằng không, ta giải ra ngay p mũ bằng không phẩy bảy. "
            "Kiểm tra đạo hàm bậc hai tại không phẩy bảy ra âm bốn mươi bảy phẩy sáu hai nhỏ hơn không, "
            "chứng tỏ hàm lõm chặt và đây là cực đại toàn cục duy nhất.",
        ),
        (
            "s3_normal_mle",
            83.5,
            122.5,
            "Bây giờ áp dụng ước lượng hợp lý cực đại cho phân phối chuẩn N muy, sigma bình trên tám điểm dữ liệu cố định "
            "có trung bình mẫu x ngang bằng hai phẩy một. "
            "Khi ta trượt tâm muy của đường cong chuông qua lại trên trục số, "
            "đường cong log-hợp lý màu tím ở phía dưới vẽ thành một parabol úp ngược. "
            "Đúng tại vị trí muy bằng hai phẩy một, chuông ôm khít đám mây điểm nhất và parabol chạm đỉnh cực đại, "
            "khớp với công thức nghiệm giải tích: muy mũ bằng trung bình mẫu.",
        ),
        (
            "s4_mle_to_map",
            125.5,
            160.8,
            "Tuy nhiên khi số mẫu ít, ước lượng hợp lý cực đại dễ bị quá khớp. "
            "Giải pháp là nâng cấp lên ước lượng hậu nghiệm cực đại MAP bằng cách cộng thêm log của phân phối tiên nghiệm. "
            "Với tiên nghiệm Gauss tâm không, hàm mục tiêu cộng thêm số hạng phạt trừ lambda theta bình. "
            "Khi lambda bằng không, nghiệm nằm nguyên tại hai phẩy một. "
            "Khi tăng lambda lên hai phẩy năm, đỉnh nghiệm tối ưu bị kéo lùi về phía không theo công thức hai phẩy một chia một cộng lambda, chính là điều chuẩn Ridge L hai.",
        ),
        (
            "s5_summary",
            163.5,
            185.0,
            "Tóm tắt bốn ý trọng tâm của bài học: "
            "hàm hợp lý cố định dữ liệu và tối ưu theo tham số theta; "
            "log-hợp lý biến tích thành tổng mà không làm đổi điểm cực đại argmax; "
            "điều kiện điểm dừng l phẩy bằng không cùng đạo hàm bậc hai âm xác nhận cực đại duy nhất; "
            "và cộng thêm tiên nghiệm sẽ chuyển bài toán sang MAP với điều chuẩn L hai hoặc L một.",
        ),
    ],
    "opt-0050-foundations-applications.mp4": [
        (
            "s1_bridge",
            1.2,
            34.5,
            "Chào bạn! Có bao giờ bạn tự hỏi những công thức cổ điển từ thế kỷ mười tám, mười chín "
            "đóng vai trò gì trong trí tuệ nhân tạo hiện đại giai đoạn hai nghìn không trăm hai mươi hai đến hai nghìn không trăm hai mươi sáu? "
            "Cả ba trụ cột lớn đều mọc thẳng từ toán nền Chương không không: "
            "quy tắc dây chuyền tạo ra vi phân tự động ngược và thư viện JAXopt; "
            "khái niệm hạng ma trận trong đại số tuyến tính tạo ra kỹ thuật tinh chỉnh LoRA; "
            "và gradient của log-mật độ chính là trái tim của mô hình khuếch tán Diffusion.",
        ),
        (
            "s2_autodiff",
            37.2,
            82.0,
            "Hãy mở hộp đen của vi phân tự động chế độ ngược trên hàm mất mát L w bằng w x trừ y tất cả bình, "
            "với x bằng hai, w bằng ba và y bằng mười. "
            "Ở lượt xuôi từ trái sang phải, ta tính z bằng sáu, sai số e bằng âm bốn, và mất mát L bằng mười sáu. "
            "Ngay sau đó ở lượt ngược, ta nhân quy tắc dây chuyền ngược từ phải sang trái: "
            "đạo hàm theo e là âm tám, theo z vẫn là âm tám, và nhân với x bằng hai cho ra đạo hàm theo w bằng âm mười sáu. "
            "Dấu âm báo hiệu cần tăng w lên. Ý tưởng này còn mở rộng thành vi phân ẩn trong JAXopt.",
        ),
        (
            "s3_lora",
            84.8,
            126.0,
            "Đột phá thứ hai là LoRA, ứng dụng tuyệt đẹp của hạng ma trận thấp vào tinh chỉnh mô hình ngôn ngữ lớn. "
            "Xét một lớp tuyến tính kích thước một nghìn không trăm hai mươi bốn nhân một nghìn không trăm hai mươi bốn, "
            "có hơn một triệu không trăm bốn mươi tám nghìn tham số. "
            "Thay vì cập nhật toàn bộ W không, LoRA đóng băng nó và cộng thêm tích hai ma trận mỏng B và A có hạng r bằng tám. "
            "Tổng số tham số cần huấn luyện tụt xuống chỉ còn mười sáu nghìn ba trăm tám mươi bốn, "
            "tức một phẩy năm sáu phần trăm, tiết kiệm tới chín mươi tám phẩy bốn bốn phần trăm bộ nhớ gradient.",
        ),
        (
            "s4_diffusion",
            128.8,
            163.5,
            "Đột phá thứ ba là mô hình khuếch tán sinh ảnh từ nhiễu trắng Gauss. "
            "Một mạng nơ-ron học xấp xỉ trường vector score, tức gradient theo x của log p t x, "
            "được vẽ bằng các mũi tên nhỏ màu xanh ngọc chỉ hướng về hai vòng dữ liệu sạch. "
            "Khi chạy bộ giải phương trình vi phân ngược qua ba mươi lăm bước như trong kiến trúc EDM, "
            "các hạt nhiễu màu đỏ bị kéo dần theo trường score và hội tụ gọn gàng thành hai cụm dữ liệu sắc nét.",
        ),
        (
            "s5_summary",
            166.2,
            186.8,
            "Tóm lại bốn ý kết nối nền tảng với AI hiện đại: "
            "vi phân tự động ngược và vi phân ẩn hiện thực hóa quy tắc dây chuyền ở quy mô lớn; "
            "LoRA dùng phân tích hạng thấp cắt giảm chín mươi tám phẩy bốn bốn phần trăm tham số; "
            "mô hình khuếch tán giải phương trình ngược dựa trên trường gradient score; "
            "và toàn bộ đều dựa trên toán nền Chương không không.",
        ),
    ],
    "opt-0060-chapter00-synthesis.mp4": [
        (
            "s1_diag_setup",
            1.2,
            35.0,
            "Chào bạn! Trước khi bước vào hai mươi lăm câu trắc nghiệm tổng hợp Chương không không, "
            "hãy cùng giải một bài toán chẩn đoán hội tụ cả bốn trụ cột. "
            "Ta cần cực tiểu hóa hàm bậc hai một phần hai nhân tổng x một bình cộng bốn x hai bình trừ hai x một trừ tám x hai, "
            "trên miền tam giác đóng D giới hạn bởi x một, x hai không âm và x một cộng x hai nhỏ hơn hoặc bằng bốn. "
            "Khi đường mức elip thu dần về tâm, câu hỏi quyết định là: "
            "đáy tự do của elip nằm bên trong, nằm ngay trên biên, hay văng ra ngoài tam giác D?",
        ),
        (
            "s2_grad_hessian",
            37.8,
            78.0,
            "Ta kiểm tra lần lượt hai trụ cột đầu tiên. "
            "Bước một, dùng giải tích đa biến tính gradient bằng x một trừ hai, bốn x hai trừ tám. "
            "Cho gradient bằng không, ta tìm được điểm dừng duy nhất x sao bằng hai hai. "
            "Bước hai, dùng đại số tuyến tính lập ma trận Hessian H đường chéo một bốn, "
            "có hai trị riêng lambda một bằng một và lambda hai bằng bốn đều dương hẳn, chỉ số điều kiện bằng bốn. "
            "Vậy Hessian xác định dương, hàm lồi mạnh và x sao là cực tiểu toàn cục duy nhất.",
        ),
        (
            "s3_feas_gd",
            80.8,
            122.0,
            "Bây giờ sang bước ba và bốn: đối chiếu điểm dừng x sao bằng hai hai với miền compact D. "
            "Kiểm tra từng điều kiện: hai lớn hơn không, hai lớn hơn không, và hai cộng hai bằng bốn, "
            "vừa khít dấu bằng của cạnh huyền x một cộng x hai nhỏ hơn hoặc bằng bốn. "
            "Hãy theo dõi quỹ đạo hạ dốc gradient xuất phát từ điểm không phẩy ba lăm, không phẩy ba lăm: "
            "điểm chạy mượt mà trong lòng tam giác và dừng chính xác ngay trên đường biên huyền tại hai hai, cho giá trị tối ưu f sao bằng âm mười.",
        ),
        (
            "s4_pitfalls",
            124.8,
            161.2,
            "Cuối cùng, hãy rà nhanh bốn cái bẫy kinh điển dễ mất điểm trong hai mươi lăm câu trắc nghiệm. "
            "Bẫy một về giải tích: gradient luôn vuông góc với đường mức, còn thuật toán hạ dốc đi theo hướng trừ gradient. "
            "Bẫy hai về chuẩn và định thức: chuẩn L một cộng trị tuyệt đối, đừng nhầm với L hai; định thức cấp hai bằng a d trừ b c. "
            "Bẫy ba: trị riêng của ma trận tam giác trên nằm ngay trên đường chéo chính. "
            "Và bẫy bốn: trong R n, chỉ tập vừa đóng vừa bị chặn mới là compact.",
        ),
        (
            "s5_summary",
            164.0,
            184.5,
            "Chỉ cần nắm vững bốn bước chẩn đoán này: "
            "tìm điểm dừng bằng gradient bằng không; "
            "kiểm tra độ cong lồi mạnh qua trị riêng dương của Hessian; "
            "đối chiếu điểm dừng với miền compact để biết nó nằm trong hay trên biên; "
            "và tránh bốn bẫy tính toán vừa rồi, bạn đã hoàn toàn sẵn sàng chinh phục Chương không một.",
        ),
    ],
}
