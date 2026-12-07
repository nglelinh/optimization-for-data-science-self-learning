"""Vietnamese narration scripts for Chapter 00 (Part 1: 9 videos) using VieNeu-TTS.

Maps each MP4 filename to a list of (sid, start_sec, max_end_sec, spoken_text) tuples.
All math symbols are spelled out naturally in spoken Vietnamese.
"""

VO_SCRIPTS = {
    # 1. opt-0000-chapter00-roadmap.mp4 (dur ~ 183.4s)
    "opt-0000-chapter00-roadmap.mp4": [
        (
            "s1_pillars",
            1.0,
            34.5,
            "Chào bạn! Từ xe tự lái, xếp lịch bay cho đến huấn luyện các mô hình ngôn ngữ lớn, "
            "mọi thuật toán tối ưu hóa hiện đại đều đứng vững trên bốn trụ cột toán học. "
            "Thứ nhất là Giải tích với gradient và ma trận Hessian, đóng vai trò chiếc la bàn chỉ hướng giảm và độ cong. "
            "Thứ hai là Đại số tuyến tính, bộ khung xương tính toán đa chiều qua hệ phương trình và dạng toàn phương. "
            "Thứ ba là Tập hợp và Tôpô giúp đảm bảo tồn tại nghiệm, còn thứ tư là Xác suất để xử lý nhiễu dữ liệu."
        ),
        (
            "s2_example",
            36.5,
            78.5,
            "Hãy xem bốn trụ cột phối hợp qua bài toán mẫu: tìm cực tiểu của f x bằng x trừ ba tất cả bình cộng hai, "
            "trên miền khả thi D là đoạn đóng từ bốn đến sáu. "
            "Trụ cột Giải tích tính đạo hàm f phẩy x bằng hai nhân x trừ ba, cho bằng không thì ra x bằng ba. "
            "Với đạo hàm bậc hai bằng hai dương, điểm ba, hai chính là đáy parabol không ràng buộc. "
            "Thế nhưng Trụ cột Tập hợp lập tức cảnh báo: điểm x bằng ba nằm ngoài đoạn bốn đến sáu, nên không hợp lệ!"
        ),
        (
            "s3_boundary",
            80.2,
            121.0,
            "Vậy nghiệm tối ưu thật sự nằm ở đâu? "
            "Vì miền D từ bốn đến sáu là tập đóng và bị chặn, định lý Weierstrass đảm bảo chắc chắn có cực tiểu toàn cục. "
            "Trên toàn đoạn này, đạo hàm f phẩy x luôn lớn hơn hoặc bằng hai, nghĩa là hướng giảm trừ f phẩy x luôn đẩy sang trái. "
            "Điểm chạy dần xuống dốc cho tới khi chạm bức tường ràng buộc tại x bằng bốn thì bị chặn lại. "
            "Nhờ đó, nghiệm tối ưu nằm ngay trên biên trái: x sao bằng bốn, với giá trị f sao bằng ba."
        ),
        (
            "s4_roadmap",
            122.8,
            158.8,
            "Chương không sẽ dẫn bạn qua năm chặng liên hoàn để mở khóa toàn bộ ngôn ngữ tối ưu hóa. "
            "Chặng một là Giải tích về tính liên tục, gradient và khai triển Taylor. "
            "Chặng hai là Đại số tuyến tính với chuẩn vector, hệ A x bằng b và trị riêng. "
            "Chặng ba là Tập hợp và Tôpô về tập đóng, compact và định lý Weierstrass. "
            "Chặng bốn là Xác suất thống kê với cực đại hợp lý và bất đẳng thức Jensen, "
            "trước khi chặng năm kết nối thẳng tới Autodiff, LoRA và mô hình khuếch tán."
        ),
        (
            "s5_summary",
            160.5,
            182.2,
            "Tóm lại bốn ý cốt lõi của bài mở đầu: "
            "tối ưu hóa kết hợp Giải tích, Đại số tuyến tính, Tôpô và Xác suất; "
            "cho đạo hàm bằng không chỉ đúng khi nghiệm nằm bên trong miền khả thi; "
            "khi có ràng buộc như đoạn bốn đến sáu, nghiệm thường nằm ngay trên biên; "
            "và Chương không chính là nền móng trực tiếp cho trí tuệ nhân tạo hiện đại."
        ),
    ],

    # 2. opt-0001-continuity-lipschitz.mp4 (dur ~ 184.6s)
    "opt-0001-continuity-lipschitz.mp4": [
        (
            "s1_hierarchy",
            1.0,
            27.0,
            "Chào bạn! Trong tối ưu hóa, để thuật toán hội tụ ổn định, ta cần kiểm soát mức độ biến thiên của hàm số qua ba bậc thang. "
            "Ngoài cùng là liên tục tại điểm, chỉ bảo vệ cục bộ quanh từng điểm riêng lẻ. "
            "Sâu hơn là liên tục đều, cho phép dùng chung một bán kính delta cho mọi nơi. "
            "Và chặt chẽ nhất ở lõi là liên tục L Lipschitz, khóa trần độ dốc bởi hằng số L để ta tính được số bước lặp."
        ),
        (
            "s2_ed_window",
            28.8,
            69.8,
            "Hãy quan sát khung cửa sổ epsilon delta động trên hàm f x bằng x bình phương, xét trên đoạn đóng từ không đến ba. "
            "Ta giữ cố định dải sai số đầu ra epsilon bằng không phẩy tám lăm. "
            "Khi điểm x không trượt từ không phẩy năm lăm lên hai phẩy tám, độ dốc tiếp tuyến hai x không tăng vọt, "
            "buộc bán kính an toàn delta phải co hẹp lại dần. "
            "Trên đoạn không đến ba, vì trị tuyệt đối x cộng y không vượt quá sáu, hàm đạt chuẩn Lipschitz với hằng số L bằng sáu."
        ),
        (
            "s3_counter",
            71.8,
            111.2,
            "Nhưng nếu mở rộng ra toàn bộ trục số thực R thì điều gì xảy ra với hàm x bình phương? "
            "Hãy thử cặp điểm x n bằng n và y n bằng n cộng một phần n. "
            "Khi n tăng từ một lên mười rồi một trăm, khoảng cách đầu vào giảm từ một xuống không phẩy một rồi không phẩy không một, tiến về không. "
            "Thế nhưng độ lệch đầu ra lại bằng hai cộng một phần n bình, luôn lớn hơn hai, không bao giờ nhỏ hơn epsilon bằng một. "
            "Điều đó chứng tỏ x bình phương mất tính liên tục đều trên toàn trục số thực."
        ),
        (
            "s4_cone",
            113.0,
            153.8,
            "Bây giờ hãy nhìn ý nghĩa hình học tuyệt đẹp của điều kiện L Lipschitz trên hàm sin x. "
            "Vì trị tuyệt đối đạo hàm cos x luôn nhỏ hơn hoặc bằng một, hàm sin x là hàm một Lipschitz. "
            "Tại mọi điểm trên đường cong, đồ thị luôn nằm lọt thỏm bên trong chiếc nón đôi màu vàng có độ dốc cộng trừ L. "
            "Từ đây ta có ngay công thức liên tục đều delta bằng epsilon chia L, "
            "và trong Gradient Descent, khi gradient là L Lipschitz, ta chọn được bước học an toàn eta nhỏ hơn hoặc bằng một trên L."
        ),
        (
            "s5_summary",
            155.5,
            182.8,
            "Tổng kết bài học về tính liên tục: "
            "liên tục điểm phụ thuộc vị trí x không, liên tục đều dùng chung một delta, còn L Lipschitz khóa trần tốc độ đổi của hàm số. "
            "Chuỗi bao hàm luôn là Lipschitz nằm trong liên tục đều, nằm trong liên tục. "
            "Nhờ định lý Heine Cantor, hàm liên tục trên tập compact tự động liên tục đều, "
            "và tính chất L smooth chính là chìa khóa chọn bước học eta bằng một trên L trong học máy."
        ),
    ],

    # 3. opt-0002-multivar-hessian.mp4 (dur ~ 183.2s)
    "opt-0002-multivar-hessian.mp4": [
        (
            "s1_bowl",
            1.0,
            35.5,
            "Chào bạn! Hãy bước vào không gian nhiều biến với địa hình ba chiều dạng cái bát paraboloid: "
            "f x một x hai bằng x một bình cộng ba x một x hai cộng bốn x hai bình. "
            "Tại điểm x có tọa độ một, âm một, hàm đạt giá trị bằng hai, nằm ngay trên đường mức màu vàng. "
            "Để tìm đường xuống điểm đáy màu xanh ở gốc tọa độ không không, ta cần bộ đôi công cụ: "
            "gradient bậc một để đọc độ dốc và ma trận Hessian bậc hai để đọc độ cong."
        ),
        (
            "s2_grad",
            37.5,
            75.2,
            "Nhìn từ trên xuống các đường mức elip, tại điểm p bằng một, âm một, ta tính từng đạo hàm riêng. "
            "Giữ x hai cố định, đạo hàm theo x một bằng hai x một cộng ba x hai, cho kết quả âm một. "
            "Giữ x một cố định, đạo hàm theo x hai bằng ba x một cộng tám x hai, cho kết quả âm năm. "
            "Ghép hai thành phần lại, ta được vector gradient là âm một, âm năm. "
            "Đảo dấu thành trừ gradient là một, năm, mũi tên xanh lá chỉ hướng giảm nhanh nhất, kéo quỹ đạo lao thẳng về đáy không không."
        ),
        (
            "s3_hessian",
            77.0,
            123.5,
            "Nhưng gradient bằng không vẫn chưa đủ để kết luận cực tiểu, mà phải kiểm tra ma trận Hessian bậc hai. "
            "Với hàm vừa rồi, Hessian H gồm hàng một là hai, ba và hàng hai là ba, tám. "
            "Theo tiêu chuẩn Sylvester, phần tử góc trên trái bằng hai dương và định thức bằng hai nhân tám trừ ba nhân ba bằng bảy dương. "
            "Do đó H xác định dương, mặt cong lồi mạnh toàn cục. "
            "Ngược lại, nếu biến đổi sang mặt yên ngựa x một bình trừ x hai bình, định thức bằng âm bốn âm: "
            "một hướng cong lên, một hướng cong xuống, nên điểm dừng tại gốc không phải cực tiểu."
        ),
        (
            "s4_chain",
            125.4,
            157.8,
            "Cuối cùng là quy tắc dây chuyền khi tối ưu có ràng buộc: tìm cực tiểu của x bình cộng y bình với điều kiện x cộng y bằng một. "
            "Ta tham số hóa y bằng một trừ x để đưa về hàm một biến h x bằng f của x và một trừ x. "
            "Áp dụng quy tắc dây chuyền, đạo hàm h phẩy x bằng bốn x trừ hai. "
            "Khi trượt điểm dọc đường thẳng ràng buộc, tại vị trí x bằng không phẩy năm, y bằng không phẩy năm, "
            "h phẩy x bằng không và đường thẳng tiếp xúc vừa khít với đường tròn mức cực tiểu f bằng không phẩy năm."
        ),
        (
            "s5_summary",
            159.5,
            181.8,
            "Tóm tắt bộ ba công cụ Giải tích đa biến: "
            "gradient tổng hợp các đạo hàm riêng để chỉ hướng tăng nhanh nhất; "
            "Hessian đọc độ cong bậc hai và xác nhận tính lồi mạnh khi xác định dương; "
            "còn quy tắc dây chuyền là nền tảng cho lan truyền ngược và rút gọn ràng buộc. "
            "Để khẳng định cực tiểu chặt, luôn kiểm tra đồng thời gradient bằng không và Hessian xác định dương."
        ),
    ],

    # 4. opt-0004-taylor-newton.mp4 (dur ~ 185.2s)
    "opt-0004-taylor-newton.mp4": [
        (
            "s1_maclaurin",
            1.0,
            41.6,
            "Chào bạn! Khi đối mặt với những hàm mục tiêu phức tạp, chuỗi Taylor giúp ta xấp xỉ hàm bằng đa thức đơn giản ngay quanh một điểm. "
            "Hãy xem khai triển Maclaurin cho hàm sin x quanh tâm a bằng không. "
            "Ở bậc một, T một bằng x chỉ là đường tiếp tuyến thẳng, đúng rất gần gốc không. "
            "Lên bậc ba, x trừ x lập phương chia ba giai thừa bắt đầu uốn cong theo hình sin. "
            "Đến bậc năm và bậc bảy, đa thức Taylor đã ôm sát khít cả chu kỳ từ trừ pi đến cộng pi."
        ),
        (
            "s2_newton1",
            43.6,
            80.0,
            "Bây giờ hãy đưa Taylor vào bài toán tối ưu: tìm cực tiểu của f x bằng e mũ x trừ hai x, có đáy thật là ln hai xấp xỉ không phẩy sáu chín ba. "
            "Xuất phát tại x không bằng không, ta có f bằng một, đạo hàm bậc một bằng âm một, đạo hàm bậc hai bằng một. "
            "Nếu chỉ dùng xấp xỉ bậc một là đường thẳng một trừ x màu đỏ, nó lao thẳng xuống âm vô cực, không có đáy. "
            "Nhưng thêm số hạng bậc hai để tạo parabol vàng một trừ x cộng một phần hai x bình, "
            "ta tìm ngay được đáy của parabol là x một bằng một, đưa hàm giảm xuống không phẩy bảy một tám ba."
        ),
        (
            "s3_newton23",
            81.8,
            118.2,
            "Từ điểm x một bằng một, ta lặp lại đúng ý tưởng dựng parabol Taylor bậc hai của phương pháp Newton. "
            "Tại đây, f phẩy một bằng e trừ hai và f hai phẩy một bằng e. "
            "Đáy của parabol hồng mới nhảy tới x hai bằng hai chia e, xấp xỉ không phẩy bảy ba năm tám. "
            "Chỉ sau đúng hai bước, sai số hàm mục tiêu đã nhỏ hơn không phẩy không không hai! "
            "Và sang bước thứ ba, x ba tiến tới không phẩy sáu chín bốn không, khớp tới năm chữ số thập phân với nghiệm đúng ln hai."
        ),
        (
            "s4_lsmooth",
            120.2,
            154.2,
            "Rất thú vị là chuỗi Taylor còn nối thẳng tới Gradient Descent qua parabol bao trên L smooth. "
            "Khi không biết chính xác đạo hàm bậc hai f hai phẩy, ta thay nó bằng cận trên L để dựng chiếc bát parabol vàng Q L luôn nằm trên đồ thị hàm f. "
            "Cực tiểu hóa chiếc bát Q L cho ta đúng công thức bước đi của Gradient Descent: bước nhảy bằng trừ một trên L nhân f phẩy. "
            "Khi L thay đổi từ bốn phẩy năm xuống một phẩy tám, chiếc bát mở rộng hơn và bước nhảy eta bằng một trên L tiến dài hơn."
        ),
        (
            "s5_summary",
            156.2,
            183.6,
            "Tổng kết sức mạnh của chuỗi Taylor trong tối ưu hóa: "
            "Taylor bậc một cộng phạt khoảng cách bậc hai sinh ra Gradient Descent với bước học eta; "
            "Taylor bậc hai tận dụng đầy đủ ma trận Hessian sinh ra phương pháp Newton hội tụ bậc hai siêu tốc; "
            "phần dư bị chặn bởi L tạo nên bát parabol bao trên L smooth; "
            "và tại điểm dừng có gradient bằng không, chính Hessian quyết định đó là cực tiểu hay yên ngựa."
        ),
    ],

    # 5. opt-0010-calculus-overview.mp4 (dur ~ 182.9s)
    "opt-0010-calculus-overview.mp4": [
        (
            "s1_probe",
            1.0,
            34.5,
            "Chào bạn! Hãy tưởng tượng bạn đang dò đường xuống núi trong màn sương mù dày đặc, chỉ thấy được một vùng nhỏ quanh chân mình. "
            "Giải tích đa biến biến thông tin cục bộ đó thành những bước đi tối ưu thông minh. "
            "Đường tiếp tuyến vàng là Taylor bậc một, chỉ cho ta độ dốc hiện tại f phẩy x làm nền tảng cho Gradient Descent. "
            "Còn đường parabol hồng là Taylor bậc hai, nắm bắt độ cong f hai phẩy x để tạo ra bước nhảy Newton sắc bén hơn."
        ),
        (
            "s2_gd_steps",
            36.3,
            77.2,
            "Hãy chạy thử Gradient Descent trên ví dụ parabol f x bằng x bình trừ bốn x cộng năm, bắt đầu từ x không bằng không với bước học eta bằng không phẩy hai lăm. "
            "Tại không, giá trị hàm là năm và độ dốc là âm bốn. "
            "Bước một nhảy sang x một bằng một, hàm giảm mạnh từ năm xuống hai. "
            "Bước hai sang x hai bằng một phẩy năm, hàm còn một phẩy hai lăm. "
            "Cứ thế qua từng bước, khoảng cách tới đáy thật x sao bằng hai, f bằng một giảm đi một nửa sau mỗi vòng, hội tụ êm ái về đáy."
        ),
        (
            "s3_lipschitz",
            79.0,
            121.8,
            "Bây giờ xem hằng số Lipschitz L bằng hai quyết định số phận của bước học eta theo Bổ đề giảm. "
            "Trường hợp một: chọn đúng eta bằng một trên L tức không phẩy năm, điểm nhảy một phát duy nhất từ không trúng thẳng vào đáy x bằng hai! "
            "Mọi bước học từ không đến hai trên L tức nhỏ hơn một đều hội tụ về đáy. "
            "Ngược lại ở trường hợp hai, nếu tham lam chọn eta bằng một phẩy không tám lớn hơn hai trên L, "
            "điểm liên tục nhảy vọt qua bờ bên kia, dao động ngày càng lớn và phân kỳ nổ tung."
        ),
        (
            "s4_contour",
            123.6,
            159.0,
            "Mở rộng sang không gian nhiều biến qua các đường mức elip, đạo hàm theo hướng u đơn vị bằng tích vô hướng giữa gradient và u, tức chuẩn gradient nhân cos theta. "
            "Khi mũi tên hướng u xoay từ góc không độ, trùng với gradient vàng, hàm tăng nhanh nhất. "
            "Xoay tới chín mươi độ, u nằm dọc đường mức nên cos bằng không, độ cao không đổi. "
            "Và quay đúng một trăm tám mươi độ ngược chiều gradient, cos theta bằng âm một, ta thu được hướng giảm nhanh nhất của Gradient Descent."
        ),
        (
            "s5_summary",
            160.8,
            181.6,
            "Tóm lại bốn điểm vàng của Giải tích cho tối ưu hóa: "
            "tính liên tục và hằng số Lipschitz L giữ cho độ dốc không biến đổi đột ngột; "
            "bổ đề giảm cho cận bước học an toàn eta nhỏ hơn hoặc bằng một trên L; "
            "gradient luôn vuông góc đường mức nên trừ gradient là hướng tụt dốc nhanh nhất; "
            "và Taylor bậc một, bậc hai lần lượt sinh ra Gradient Descent và Newton."
        ),
    ],

    # 6. opt-0020-linalg-overview.mp4 (dur ~ 185.7s)
    "opt-0020-linalg-overview.mp4": [
        (
            "s1_norms",
            1.0,
            35.5,
            "Chào bạn! Nếu Giải tích là la bàn chỉ hướng, thì Đại số tuyến tính chính là bộ khung xương cho mọi bài toán tối ưu nhiều chiều. "
            "Hãy xem hình cầu đơn vị của chuẩn L p biến hình liên tục theo chỉ số p. "
            "Tại p bằng một là hình thoi kim cương sắc cạnh của chuẩn L một, tạo ra các nghiệm thưa nổi tiếng trong hồi quy Lasso. "
            "Tăng p lên hai, nó nở thành hình tròn trơn láng của chuẩn L hai trong hồi quy Ridge. "
            "Và khi p tiến ra vô cực, ta thu được hình vuông chuẩn L vô cực chặn đều từng tọa độ."
        ),
        (
            "s2_leastsquares",
            37.3,
            80.8,
            "Trụ cột thứ hai là phép chiếu trực giao qua bài toán bình phương tối thiểu: "
            "tìm x khớp nhất hai phương trình mâu thuẫn x xấp xỉ hai và hai x xấp xỉ năm, với vector cột A bằng một, hai và b bằng hai, năm. "
            "Khi trượt hệ số x dọc đường thẳng sinh bởi A, đoạn gạch nối màu hồng tới b co giãn liên tục. "
            "Giải phương trình chuẩn A chuyển vị A x bằng A chuyển vị b, tức năm x bằng mười hai, ta tìm được nghiệm tối ưu x sao bằng hai phẩy bốn, "
            "cho hình chiếu hai phẩy bốn, bốn phẩy tám với sai số bình phương nhỏ nhất là không phẩy hai."
        ),
        (
            "s3_ortho",
            82.7,
            122.5,
            "Vì sao x sao bằng hai phẩy bốn lại là điểm gần b nhất trên toàn đường thẳng sinh bởi A? "
            "Hãy tính vector phần dư r bằng b trừ A x sao, ta được âm không phẩy bốn và không phẩy hai. "
            "Lấy tích vô hướng A chuyển vị nhân r: một nhân âm không phẩy bốn cộng hai nhân không phẩy hai bằng đúng không! "
            "Hình học giải thích cực kỳ trực quan: đoạn nối ngắn nhất từ một điểm ngoài đường thẳng tới đường thẳng đó luôn luôn tạo một góc vuông chín mươi độ."
        ),
        (
            "s4_kappa",
            124.3,
            160.8,
            "Trụ cột thứ ba là phổ trị riêng của ma trận đối xứng Q và chỉ số điều kiện kappa bằng lambda max chia lambda min. "
            "Khi kappa bằng một, đường mức là những vòng tròn đều, Gradient Descent đi thẳng tắp về tâm cực nhanh. "
            "Khi tăng lambda max lên mười sáu, các đường mức bị kéo dẹt thành những thung lũng elip dài và hẹp. "
            "Lúc này, Gradient Descent bị dội qua lại hai vách thung lũng theo đường zíc zắc, tốn rất nhiều bước mới nhích được về đáy."
        ),
        (
            "s5_summary",
            162.6,
            184.4,
            "Tóm tắt bốn ý cốt lõi của Đại số tuyến tính cơ bản: "
            "các chuẩn L một, L hai, L vô cực định hình miền ràng buộc và điều chuẩn; "
            "bình phương tối thiểu giải hệ phương trình chuẩn tương đương phần dư trực giao không gian cột; "
            "ma trận đối xứng nửa xác định dương đảm bảo hàm toàn phương lồi; "
            "và chỉ số điều kiện kappa đo trực tiếp độ khó hội tụ của Gradient Descent."
        ),
    ],

    # 7. opt-0021-vectors-norms.mp4 (dur ~ 181.2s)
    "opt-0021-vectors-norms.mp4": [
        (
            "s1_3dballs",
            1.0,
            32.7,
            "Chào bạn! Trong tối ưu hóa, mỗi phương án hay bộ trọng số mô hình đều là một vector x trong không gian nhiều chiều R mũ n. "
            "Hãy ngắm ba hình cầu đơn vị ba chiều xoay quanh nhau: "
            "bên trong cùng là khối bát diện vàng chuẩn L một với các đỉnh nhọn chĩa thẳng ra trục tọa độ, chìa khóa tạo nghiệm thưa. "
            "Bao quanh nó là hình cầu xanh lam chuẩn L hai trơn tròn đẳng hướng, dùng cho phạt Ridge mượt mà. "
            "Và ngoài cùng là khối lập phương tím chuẩn L vô cực, chặn biên cực đại trên từng tọa độ."
        ),
        (
            "s2_v_norms",
            34.5,
            75.0,
            "Trên mặt phẳng hai chiều, ta thấy rõ hình thoi L một nở thành hình tròn L hai rồi thành hình vuông L vô cực. "
            "Bây giờ hãy đo trực tiếp ba chuẩn trên vector v bằng ba, âm bốn. "
            "Theo đường đi vuông góc kiểu Manhattan, tổng trị tuyệt đối ba cộng bốn cho chuẩn L một bằng bảy. "
            "Đường chim bay Euclid theo định lý Pythagore cho chuẩn L hai bằng căn bậc hai của ba bình cộng âm bốn bình, đúng bằng năm. "
            "Còn thành phần lớn nhất theo trục dọc cho chuẩn L vô cực bằng bốn. Ta luôn có trật tự: bốn nhỏ hơn năm nhỏ hơn bảy."
        ),
        (
            "s3_cauchy",
            77.0,
            117.8,
            "Tiếp theo là tích vô hướng và bất đẳng thức Cauchy Schwarz: trị tuyệt đối v chuyển vị w luôn nhỏ hơn hoặc bằng tích hai chuẩn L hai. "
            "Giữ cố định vector v bằng ba, âm bốn và xoay vector w quanh đường tròn bán kính căn năm. "
            "Khi w cùng chiều v, tích vô hướng dương lớn nhất. Khi vuông góc, tích vô hướng bằng không. "
            "Dừng lại ở w bằng một, hai, tích vô hướng bằng ba nhân một cộng âm bốn nhân hai bằng âm năm, rõ ràng nhỏ hơn năm căn năm xấp xỉ mười một phẩy mười tám. "
            "Vì góc đạt khoảng một trăm mười sáu phẩy sáu độ là góc tù, nếu v là gradient thì w chính là một hướng giảm."
        ),
        (
            "s4_lasso",
            119.6,
            156.8,
            "Hình học của hình cầu đơn vị quyết định trực tiếp cấu trúc nghiệm trong học máy! "
            "Hãy so sánh hai khung hình: bên trái là miền ràng buộc L một hình thoi của hồi quy Lasso, bên phải là hình tròn L hai của hồi quy Ridge. "
            "Khi các đường mức elip của hàm mất mát lan rộng dần từ tâm lỗi xuống, "
            "bên Lasso elip rất dễ chạm trúng ngay đỉnh nhọn trên trục tung, ép tọa độ x một bằng đúng không, tạo ra nghiệm thưa chọn lọc biến. "
            "Trong khi bên Ridge, sự tiếp xúc trơn khiến cả x một và x hai đều khác không."
        ),
        (
            "s5_summary",
            158.6,
            180.0,
            "Tóm tắt bốn ý chính về vector và chuẩn: "
            "mọi nghiệm tối ưu là một vector trong R mũ n; "
            "trật tự chuẩn luôn thỏa mãn chuẩn L vô cực nhỏ hơn hoặc bằng L hai, nhỏ hơn hoặc bằng L một; "
            "bất đẳng thức Cauchy Schwarz gắn liền tích vô hướng với góc, và tích vô hướng âm với gradient cho hướng giảm; "
            "cuối cùng, các đỉnh nhọn của hình cầu L một chính là bí mật tạo nghiệm thưa trong Lasso."
        ),
    ],

    # 8. opt-0022-matrices-transforms.mp4 (dur ~ 186.3s)
    "opt-0022-matrices-transforms.mp4": [
        (
            "s1_warp",
            1.0,
            34.2,
            "Chào bạn! Đừng chỉ nhìn ma trận như một bảng số tĩnh lặng — hãy xem nó như một cỗ máy biến hình không gian! "
            "Xét ma trận A có hàng một là hai, một và hàng hai là một, hai tác động lên mặt phẳng R hai. "
            "Cột thứ nhất của A là ảnh của vector đơn vị e một, kéo tới tọa độ hai, một. "
            "Cột thứ hai là ảnh của e hai, vươn tới một, hai. "
            "Toàn bộ lưới tọa độ, hình vuông đơn vị màu vàng và hình tròn hồng đều bị kéo giãn đều đặn thành hình bình hành và hình elip."
        ),
        (
            "s2_det",
            36.0,
            78.0,
            "Con số định thức det của ma trận cho ta biết hệ số phóng đại diện tích và khả năng nghịch đảo. "
            "Với ma trận A vừa rồi, định thức bằng hai nhân hai trừ một nhân một bằng ba khác không, nên A giữ nguyên hai chiều và khả nghịch hoàn toàn. "
            "Ngược lại, xét ma trận B có hàng một là hai, một và hàng hai là bốn, hai, gấp đôi hàng một. "
            "Khi biến đổi sang B, định thức bằng hai nhân hai trừ một nhân bốn bằng đúng không! "
            "Cả mặt phẳng bị ép bẹp dúm xuống thành một đường thẳng, vector trong không gian hạch bị triệt tiêu về không nên không thể đảo ngược."
        ),
        (
            "s3_solve",
            80.0,
            123.5,
            "Nhờ định thức bằng ba khác không, ta giải được hệ phương trình A x bằng b với b bằng bốn, năm. "
            "Tính ma trận nghịch đảo A trừ một bằng một phần ba nhân hai, âm một và âm một, hai, ta thu ngay nghiệm duy nhất x bằng một, hai. "
            "Kiểm tra bằng hình học tổ hợp cột cực kỳ đẹp: "
            "lấy một lần cột thứ nhất của A là hai, một, rồi cộng tiếp hai lần cột thứ hai là hai, bốn. "
            "Mũi tên nối đuôi nhau chạm khít vào đúng đích b bằng bốn, năm!"
        ),
        (
            "s4_gallery",
            125.3,
            161.8,
            "Thú vị hơn nữa, mọi ma trận phức tạp trong tối ưu hóa đều có thể phân rã thành bốn phép biến đổi hai chiều cơ bản. "
            "Đầu tiên là phép co giãn theo trục với hệ số một phẩy bốn lăm và không phẩy bảy hai. "
            "Thứ hai là phép quay chín mươi độ, bảo toàn độ dài và góc. "
            "Thứ ba là phép phản xạ qua đường phân giác y bằng x, cũng là phép biến đổi trực giao. "
            "Cuối cùng là phép trượt ngang với hệ số không phẩy tám lăm, làm nghiêng hình nhưng giữ nguyên diện tích vì định thức bằng một."
        ),
        (
            "s5_summary",
            163.6,
            185.0,
            "Tổng kết bài học về ma trận và biến đổi tuyến tính: "
            "cột thứ j của A chính là ảnh của vector cơ sở e j; "
            "trị tuyệt đối định thức đo hệ số phóng đại thể tích và khác không tương đương khả nghịch; "
            "giải hệ A x bằng b chính là tìm trọng số tổ hợp tuyến tính các cột của A để tạo ra b; "
            "và dạng toàn phương hay rủi ro danh mục đầu tư đều dựa trên ma trận đối xứng."
        ),
    ],

    # 9. opt-0023-eigen-conditioning.mp4 (dur ~ 186.1s)
    "opt-0023-eigen-conditioning.mp4": [
        (
            "s1_sweep",
            1.0,
            35.3,
            "Chào bạn! Khi ma trận Hessian H có hàng một là năm, hai và hàng hai là hai, hai tác động lên vòng tròn đơn vị, "
            "hầu hết các vector trắng u đều bị xoay lệch hướng thành vector hồng H u. "
            "Nhưng hãy quan sát kỹ khi ta quét đủ ba trăm sáu mươi độ: có đúng hai hướng đặc biệt không hề bị xoay! "
            "Hướng thứ nhất dọc theo v một bằng hai, một: ảnh H v một giữ nguyên phương và giãn dài đúng sáu lần, nên lambda một bằng sáu. "
            "Hướng thứ hai dọc theo v hai bằng âm một, hai, vuông góc với v một, và giữ nguyên độ dài với lambda hai bằng một."
        ),
        (
            "s2_spectral",
            37.1,
            79.2,
            "Kiểm tra nhanh hai trị riêng bằng vết và định thức: tổng năm cộng hai bằng bảy đúng bằng sáu cộng một; "
            "định thức năm nhân hai trừ hai nhân hai bằng sáu đúng bằng sáu nhân một. "
            "Vì H đối xứng, Định lý Phổ khẳng định H phân rã thành Q nhân Lambda nhân Q chuyển vị, với hai trục riêng trực giao nhau. "
            "Về mặt hình học, biến đổi H gồm ba bước mượt mà: "
            "Q chuyển vị xoay hình tròn về hệ trục riêng, Lambda chỉ việc kéo giãn sáu lần theo một trục và giữ một lần trục kia, "
            "rồi Q xoay trả lại không gian gốc."
        ),
        (
            "s3_kappa",
            81.0,
            124.5,
            "Phổ trị riêng của Hessian quyết định trực tiếp tốc độ của Gradient Descent qua chỉ số điều kiện kappa bằng lambda max chia lambda min. "
            "Ở khung bên trái, khi kappa bằng một, các đường mức là vòng tròn đều nên Gradient Descent chỉ cần hai bước đã về thẳng tâm. "
            "Sang khung bên phải với ma trận H vừa xét, kappa bằng sáu chia một bằng sáu, biến đường mức thành thung lũng elip dẹt. "
            "Với cùng thuật toán, điểm chạy phải mất tới mười sáu bước zíc zắc dội qua lại hai bên sườn mới tiến được về đáy!"
        ),
        (
            "s4_gershgorin",
            126.3,
            161.6,
            "Với ma trận lớn, làm sao biết mọi trị riêng đều dương để hàm lồi mà không cần giải đa thức bậc ba hay bậc cao? "
            "Định lý đĩa Gershgorin cho câu trả lời tức thì: mỗi đĩa có tâm nằm trên đường chéo và bán kính bằng tổng trị tuyệt đối các phần tử ngoài đường chéo cùng hàng. "
            "Với ma trận ba nhân ba trong ví dụ, ba đĩa D ba quanh ba, D một quanh bốn và D hai quanh năm đều nằm gọn trong đoạn hai phẩy bảy đến năm phẩy bốn. "
            "Tất cả đều nằm bên phải số không, suy ra mọi trị riêng đều dương và ma trận xác định dương ngay lập tức!"
        ),
        (
            "s5_summary",
            163.5,
            184.8,
            "Tóm tắt bốn ý cốt lõi về trị riêng và vector riêng: "
            "phương trình H v bằng lambda v tìm ra các trục giữ nguyên phương và chỉ bị co giãn bởi hệ số lambda; "
            "ma trận đối xứng luôn có trị riêng thực và hệ trục riêng trực giao; "
            "mọi trị riêng dương tương đương ma trận xác định dương và hàm lồi mạnh; "
            "và chỉ số điều kiện kappa càng lớn thì Gradient Descent càng zíc zắc chậm chạp."
        ),
    ],
}
