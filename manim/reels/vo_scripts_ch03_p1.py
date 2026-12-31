"""Vietnamese narration scripts for Chapter 03 Part 1 (9 reels) using VieNeu-TTS.

VO_SCRIPTS maps each MP4 filename to a list of:
    (segment_id, start_sec, max_end_sec, spoken_text)
All math symbols are spelled out naturally in spoken Vietnamese.
"""

VO_SCRIPTS = {
    "convexity-tests_vi.mp4": [
        (
            "s1_chord",
            1.5,
            49.0,
            "Hàm lồi là gì nhỉ? Theo bài ba chấm một chấm một, lấy hai điểm x và y bất kỳ, "
            "trộn chúng với tỉ lệ thê-ta, thì giá trị của hàm tại điểm trộn không được vượt quá phần trộn của hai giá trị. "
            "Nhìn hình cho dễ: dây cung nối hai điểm trên đồ thị luôn nằm phía trên đồ thị. "
            "Lấy x bằng một, y bằng ba như ví dụ trong bài. Thê-ta bằng không phẩy năm, điểm giữa là hai, "
            "f của hai bằng bốn, còn dây cung cho năm. Bốn nhỏ hơn năm, đúng rồi. "
            "Đó cũng chính là bất đẳng thức Jensen với hai điểm. "
            "Giờ thử với hàm hình chữ W, g bằng x mũ bốn trừ ba x bình. "
            "Dây cung từ âm một phẩy năm tới một phẩy năm nằm ở âm một phẩy sáu tám bảy năm, "
            "nhưng tại không, hàm bằng không, cao hơn hẳn. Chỉ một chỗ vi phạm là đủ: g không lồi.",
        ),
        (
            "s2_tangent",
            51.3,
            91.0,
            "Cách thứ hai là điều kiện bậc nhất: với hàm khả vi, lồi nghĩa là tiếp tuyến tại mọi điểm đều nằm dưới toàn bộ đồ thị. "
            "Với x bình, lấy f y trừ tiếp tuyến thì được đúng y trừ x không, tất cả bình phương, không bao giờ âm. "
            "Kéo x không đi đâu cũng vậy. "
            "Và có một hệ quả rất quan trọng: nếu đạo hàm bằng không, tiếp tuyến nằm ngang, "
            "nên mọi giá trị khác đều lớn hơn hoặc bằng. Điểm dừng của hàm lồi chính là cực tiểu toàn cục. "
            "Còn với hàm chữ W, tiếp tuyến tại không phẩy năm lại cắt lên trên đồ thị: "
            "tại y bằng không, tiếp tuyến cho không phẩy năm sáu hai năm, lớn hơn g không bằng không. Phép thử thất bại.",
        ),
        (
            "s3_hessian",
            93.3,
            128.5,
            "Cách thứ ba là điều kiện bậc hai: hàm khả vi hai lần thì lồi khi và chỉ khi nó luôn cong lên, tức f hai phẩy không âm. "
            "x bình có f hai phẩy bằng hai ở mọi nơi. "
            "Còn g hai phẩy bằng mười hai x bình trừ sáu lại âm khi trị tuyệt đối của x nhỏ hơn không phẩy bảy không bảy. "
            "Đoạn màu cam chính là chỗ cong xuống, cũng là nơi dây cung và tiếp tuyến thất bại. "
            "Nhiều biến thì sao? Thay đạo hàm bậc hai bằng ma trận Hessian, và đòi mọi trị riêng không âm. "
            "Ví dụ bài bốn chấm ba: x một bình cộng x một x hai cộng hai x hai bình có trị riêng ba cộng trừ căn hai, đều dương, nên lồi. "
            "Còn x một bình trừ x hai bình có trị riêng âm hai, là hình yên ngựa, không lồi.",
        ),
        (
            "s4_epigraph",
            131.2,
            170.0,
            "Cách thứ tư là nhìn epigraph, tức là toàn bộ vùng nằm trên đồ thị. "
            "Hàm lồi khi và chỉ khi vùng này là một tập lồi. "
            "Với hàm chữ W, epigraph có hai cái túi: hai điểm vàng nằm trong, nhưng trung điểm màu cam lại rơi xuống dưới đồ thị, ra ngoài tập. "
            "Ngoài ra, tập mức dưới của hàm lồi cũng luôn lồi; tập g nhỏ hơn hoặc bằng âm một là hai đoạn rời nhau, nên g không lồi. "
            "Nhưng cẩn thận nhé, chiều ngược lại thì sai: căn của trị tuyệt đối x có mọi tập mức dưới là một đoạn, "
            "vậy mà tại không phẩy năm giá trị là không phẩy bảy không bảy, lớn hơn trung bình không phẩy năm. Tập mức lồi chưa đủ.",
        ),
        (
            "s5_summary",
            172.2,
            188.0,
            "Tóm lại có bốn cách kiểm tra: dây cung nằm trên, tiếp tuyến nằm dưới, "
            "Hessian nửa xác định dương, và epigraph lồi. Còn tập mức dưới lồi chỉ là điều kiện cần, chưa đủ.",
        ),
    ],
    "opt-0300-convex-functions-overview.mp4": [
        (
            "s1_jensen",
            1.2,
            39.5,
            "Chào bạn! Trong Chương Ba về hàm lồi, hãy bắt đầu với phép màu đầu tiên trên parabol f x bằng x bình: "
            "mọi dây cung nối hai điểm bất kỳ trên đồ thị luôn nằm phía trên đồ thị. "
            "Đó chính là bất đẳng thức Jensen bậc không, không cần đến đạo hàm: "
            "với mọi thê-ta từ không đến một, giá trị của f tại điểm trộn thê-ta x một cộng một trừ thê-ta x hai "
            "luôn nhỏ hơn hoặc bằng phần trộn thê-ta f x một cộng một trừ thê-ta f x hai. "
            "Nhìn đoạn thẳng màu xanh lá trên màn hình: độ chênh giữa dây cung vàng và parabol luôn không âm.",
        ),
        (
            "s2_tangent",
            42.2,
            81.0,
            "Phép màu thứ hai là đặc trưng bậc nhất: tiếp tuyến tại bất kỳ điểm nào cũng là một chặn dưới toàn cục cho toàn bộ đồ thị. "
            "Thử kiểm tra f x bằng x bình tại x bằng một. Phương trình tiếp tuyến là T y bằng hai y trừ một. "
            "Khi trượt y tới ba, ta thấy f ba bằng chín, lớn hơn hẳn T ba bằng năm, chênh lệch đúng bằng bốn. "
            "Tổng quát hơn, hiệu giữa f y và tiếp tuyến T y bằng đúng y trừ một tất cả bình phương, nên luôn không âm với mọi y trên R.",
        ),
        (
            "s3_counter",
            83.7,
            125.0,
            "Để thấy tính chất chặn dưới này quý giá thế nào, hãy xét phản ví dụ không lồi g x bằng x mũ ba tại x bằng một. "
            "Tiếp tuyến tại đây là T g y bằng ba y trừ hai. "
            "Khi ta trượt y về phía âm, đến y bằng âm ba, hàm thật g âm ba tụt xuống âm hai mươi bảy, "
            "trong khi tiếp tuyến vẫn ở âm mười một. "
            "Đồ thị đã đâm xuyên xuống dưới tiếp tuyến! Chỉ cần một điểm vi phạm như vậy là đủ kết luận g x bằng x mũ ba không lồi.",
        ),
        (
            "s4_pillars",
            127.7,
            158.6,
            "Nhìn chiếc bát parabol ba chiều đang xoay: một đáy duy nhất màu vàng ở chính giữa. "
            "Toàn bộ Chương Ba được xây trên bốn nhánh trụ cột: "
            "thứ nhất là ba đặc trưng vàng gồm Jensen bậc không, tiếp tuyến bậc một, và Hessian nửa xác định dương ở bậc hai; "
            "thứ hai là các quy tắc bảo toàn tính lồi như tổng dương, cực đại và phối cảnh; "
            "thứ ba là hàm liên hợp Fenchel; và thứ tư là mở rộng sang hàm giả lồi và hàm lồi logarit.",
        ),
        (
            "s5_summary",
            161.3,
            183.0,
            "Tóm lại ba đặc trưng vàng của hàm lồi: Jensen bậc không với dây cung nằm trên; "
            "tiếp tuyến bậc một luôn là chặn dưới toàn cục; và ma trận Hessian nửa xác định dương ở bậc hai. "
            "Ý nghĩa lớn nhất là mọi cực tiểu địa phương đều là cực tiểu toàn cục.",
        ),
    ],
    "opt-0310-basic-properties.mp4": [
        (
            "s1_jensen",
            1.2,
            39.5,
            "Chào bạn! Có ba cách khác nhau để chứng minh hàm bậc hai f x một, x hai "
            "bằng x một bình cộng x một x hai cộng x hai bình là hàm lồi. "
            "Cách thứ nhất dùng hình học và bất đẳng thức Jensen trực tiếp trên các đường đồng mức elip nghiêng. "
            "Lấy hai điểm vàng x bằng hai, không và y bằng không, hai, cùng nằm trên đường đồng mức f bằng bốn. "
            "Khi trượt điểm trộn z dọc theo đoạn thẳng nối x và y, trung điểm z bằng một, một rơi sâu vào bên trong, "
            "cho giá trị f bằng ba, nhỏ hơn bốn. Mọi điểm trên đoạn nối đều không vượt quá bốn.",
        ),
        (
            "s2_hessian",
            42.2,
            81.3,
            "Cách thứ hai dùng giải tích với ma trận Hessian H bằng hai một, một hai. "
            "Ta có vết của H bằng bốn, định thức bằng bốn trừ một bằng ba dương. "
            "Hai giá trị riêng là lam-đa một bằng ba và lam-đa hai bằng một, đều dương chặt, nên Hessian xác định dương ở mọi nơi. "
            "Khi mũi tên đơn vị v quay đủ ba trăm sáu mươi độ, độ cong v chuyển vị H v luôn dao động giữa một và ba, "
            "chứng tỏ hàm không chỉ lồi mà còn một lồi mạnh.",
        ),
        (
            "s3_slice",
            84.0,
            121.4,
            "Một công cụ cực mạnh khác là định lý cắt lát một chiều: "
            "một hàm nhiều biến f lồi khi và chỉ khi mọi lát cắt theo đường thẳng g t bằng f của x không cộng t v "
            "đều là hàm lồi theo biến vô hướng t. "
            "Khi ta xoay đường cắt qua mọi góc quanh x không, parabol con g t ở phía dưới luôn ngửa lên "
            "với đạo hàm bậc hai g hai phẩy luôn dương. "
            "Nhờ mẹo cắt lát này mà ta có thể chứng minh dễ dàng những hàm ma trận phức tạp như trừ log định thức X là hàm lồi.",
        ),
        (
            "s4_sos",
            124.1,
            161.0,
            "Cách thứ ba nhanh nhất, chỉ mất ba giây: tách tổng bình phương! "
            "Viết lại x một bình cộng x một x hai cộng x hai bình thành "
            "một phần hai x một bình, cộng một phần hai x hai bình, cộng một phần hai x một cộng x hai tất cả bình. "
            "Cả ba số hạng trên biểu đồ cột đều là bình phương của hàm tuyến tính nên hiển nhiên lồi. "
            "Tổng các hàm lồi là hàm lồi, nên ta kết luận ngay f lồi trên R hai mà không cần tính định thức hay trị riêng nào.",
        ),
        (
            "s5_summary",
            163.7,
            185.3,
            "Tóm tắt bốn công cụ nhận diện hàm lồi: "
            "Jensen và epigraph dùng được cho cả hàm không trơn; "
            "Hessian nửa xác định dương kiểm tra nhanh độ cong mọi hướng; "
            "cắt lát một chiều đưa hàm ma trận về một biến; "
            "và tách tổng bình phương giúp nhìn ra tính lồi ngay lập tức.",
        ),
    ],
    "opt-0312-convex-function-examples.mp4": [
        (
            "s1_power",
            1.2,
            41.7,
            "Chào bạn! Hãy khám phá bảng tuần hoàn các hàm lồi nguyên tử, bắt đầu từ họ hàm lũy thừa x mũ p trên miền x dương. "
            "Đạo hàm bậc hai là p nhân p trừ một, nhân x mũ p trừ hai, nên dấu của p nhân p trừ một quyết định tất cả. "
            "Khi p nhỏ hơn hoặc bằng không, hoặc p lớn hơn hoặc bằng một, đồ thị cong lên màu xanh ngọc: hàm lồi. "
            "Khi p nằm giữa không và một, đồ thị cong xuống màu san hô: hàm lõm. "
            "Riêng tại p bằng không và p bằng một, hàm hằng và hàm tuyến tính vừa lồi vừa lõm.",
        ),
        (
            "s2_lse",
            44.4,
            87.7,
            "Ví dụ thứ hai rất hay gặp trong học máy: hàm log-sum-exp, f bằng lô-ga-rít tự nhiên của e mũ x một cộng e mũ x hai. "
            "Hàm này mài tròn góc nhọn của hàm max x một, x hai. "
            "Thử dọc theo lát cắt x một cộng x hai bằng hai: tại hai đầu không, hai và hai, không, "
            "log-sum-exp bằng khoảng hai phẩy một hai bảy. "
            "Tại trung điểm một, một, giá trị hạ xuống một cộng lốc hai, xấp xỉ một phẩy sáu chín ba, nhỏ hơn hai phẩy một hai bảy, thỏa Jensen. "
            "Và hàm luôn bị kẹp chặt giữa max và max cộng lốc hai.",
        ),
        (
            "s3_norm",
            90.4,
            126.7,
            "Gia đình thứ ba là mọi chuẩn lờ p của vector x với p lớn hơn hoặc bằng một. "
            "Nhờ tính thuần nhất dương và bất đẳng thức tam giác, mọi chuẩn đều là hàm lồi. "
            "Điều này kéo theo hình cầu đơn vị của chuẩn lờ p luôn là một tập lồi: "
            "khi p tăng từ một, qua hai, lên vô cùng, hình cầu biến hình từ hình thoi của Lasso, "
            "sang hình tròn của Ridge, rồi thành hình vuông của chuẩn vô cùng, và dây cung vàng luôn nằm gọn bên trong.",
        ),
        (
            "s4_indicator",
            129.4,
            163.1,
            "Cuối cùng là cặp đôi hàm chỉ thị và hàm hỗ trợ. "
            "Với tập lồi C từ âm một phẩy năm đến một phẩy năm, hàm chỉ thị I C bằng không khi x nằm trong C, "
            "và dựng tường cộng vô cùng ngay khi x bước ra ngoài. "
            "Hàm chỉ thị lồi khi và chỉ khi C lồi, giúp ta nhúng thẳng mọi ràng buộc vào hàm mục tiêu. "
            "Còn hàm hỗ trợ I C sao bằng sup của x chuyển vị y trên C thì luôn lồi, ngay cả khi C không lồi.",
        ),
        (
            "s5_summary",
            165.8,
            187.4,
            "Tóm tắt bảng tuần hoàn hàm lồi nguyên tử: "
            "một chiều có e mũ a x, x mũ p, trừ lốc x và x lốc x; "
            "nhiều chiều có dạng bậc hai và bình phương tối thiểu; "
            "cùng mọi chuẩn lờ p, log-sum-exp, hàm chỉ thị tập lồi và hàm hỗ trợ.",
        ),
    ],
    "opt-0320-operations-preserve-convexity.mp4": [
        (
            "s1_wsum",
            1.2,
            40.2,
            "Chào bạn! Làm sao các thư viện như CVXPY kiểm tra tính lồi tức thì mà không cần tính Hessian? "
            "Bí mật nằm ở các phép toán bảo toàn tính lồi của quy hoạch lồi kỷ luật. "
            "Quy tắc đầu tiên: tổng trọng số không âm. Khi f một bằng x bình và f hai bằng e mũ trừ x đều lồi, "
            "thì tổ hợp w một f một cộng w hai f hai luôn lồi với mọi trọng số w một, w hai không âm. "
            "Tương tự, hợp thành affine f của A x cộng b chỉ kéo giãn hay tịnh tiến miền, nên vẫn giữ nguyên tính lồi.",
        ),
        (
            "s2_max",
            42.9,
            87.7,
            "Quy tắc thứ hai: cực đại từng điểm. Hãy xem ví dụ ba nhánh trong bài: "
            "f x bằng max của hai x trừ một, x bình trừ hai x cộng hai, và e mũ trừ x. "
            "Dù đường bao màu vàng có góc nhọn không trơn, nó vẫn lồi tuyệt đối vì epigraph của hàm max chính là giao của các epigraph lồi. "
            "Tại x bằng không, nhánh giữa thắng với f bằng hai. "
            "Tại x bằng một, góc nhọn cho đáy toàn cục f bằng một. "
            "Tại x bằng hai, nhánh tuyến tính thắng với f bằng ba. Trung điểm một vẫn nằm dưới dây cung hai phẩy năm.",
        ),
        (
            "s3_comp",
            90.4,
            122.7,
            "Quy tắc thứ ba là hợp thành vô hướng h của g x. "
            "Nếu hàm trong g lồi, còn hàm ngoài h vừa lồi vừa không giảm, thì hàm hợp h của g x chắc chắn lồi. "
            "Trên màn hình, g x bằng không phẩy sáu nhân x trừ không phẩy ba tất cả bình là một parabol lồi. "
            "Khi đưa qua hàm mũ e mũ g x, vốn lồi và đồng biến, đồ thị màu tím dốc hơn hẳn nhưng vẫn giữ nguyên tính lồi chặt. "
            "Còn nếu g lõm dương thì kết hợp với h lồi nghịch biến như một trên g x cũng cho hàm lồi.",
        ),
        (
            "s4_persp",
            125.4,
            156.1,
            "Quy tắc thứ tư là phép biến đổi phối cảnh: từ hàm lồi f x, ta tạo hàm g x, t bằng t nhân f của x trên t với t dương. "
            "Chẳng hạn, từ f x bằng x bình, ta thu được g x, t bằng x bình trên t, lồi đồng thời theo cả hai biến x và t. "
            "Khi t tăng lên, parabol x bình trên t mở rộng dần nhưng luôn cong lên. "
            "Tương tự, áp dụng phối cảnh cho hàm trừ lốc x sẽ sinh ra hàm entropy tương đối t lốc t trên x, nền tảng của khoảng cách KL.",
        ),
        (
            "s5_summary",
            158.8,
            180.5,
            "Tóm lại bốn quy tắc vàng bảo toàn tính lồi: "
            "tổng trọng số không âm và hợp thành affine; "
            "cực đại từng điểm và lấy cận trên sup; "
            "hợp thành đơn điệu đúng chiều; "
            "và phép phối cảnh t nhân f của x trên t cũng như lấy inf theo một khối biến.",
        ),
    ],
    "opt-0330-conjugate-function.mp4": [
        (
            "s1_gap",
            1.2,
            45.1,
            "Chào bạn! Hàm liên hợp Fenchel f sao tại y là một khái niệm cực kỳ đẹp, "
            "được định nghĩa bằng cận trên của y x trừ f x theo biến x. "
            "Hãy nhìn trực quan trên ví dụ f x bằng hai x bình tại độ dốc cố định y bằng bốn. "
            "Ta vẽ đường thẳng bốn x màu vàng, rồi quét x để đo khoảng cách thẳng đứng bốn x trừ hai x bình. "
            "Đạo hàm bằng bốn trừ bốn x bằng không cho điểm cực đại tại x sao bằng một, và độ chênh lớn nhất đúng bằng hai. "
            "Kéo đường bốn x xuống hai đơn vị, ta được tiếp tuyến bốn x trừ hai chạm sát parabol tại đúng x bằng một.",
        ),
        (
            "s2_dual",
            47.8,
            90.1,
            "Bây giờ ta quét độ dốc y chạy từ âm bốn đến dương bốn. "
            "Với mỗi độ dốc y, tiếp tuyến chạm parabol f x bằng hai x bình tại x sao bằng y trên bốn, "
            "và độ chênh cực đại tính ra đúng bằng y bình trên tám. "
            "Hãy để ý độ cong bị nghịch đảo: hàm gốc hai x bình có hệ số bốn nên rất hẹp, "
            "còn hàm liên hợp f sao y bằng y bình trên tám có hệ số một phần tư nên mở rất rộng. "
            "Vì là cận trên của họ các hàm tuyến tính theo y, f sao luôn là hàm lồi đóng, bất kể f ban đầu có lồi hay không.",
        ),
        (
            "s3_fy",
            92.8,
            129.5,
            "Từ định nghĩa liên hợp, ta có ngay bất đẳng thức Fenchel-Young: f x cộng f sao y luôn lớn hơn hoặc bằng x chuyển vị y. "
            "Cố định y bằng bốn với f sao bốn bằng hai để kiểm chứng trên biểu đồ cột. "
            "Tại x bằng ba, vế trái là mười tám cộng hai bằng hai mươi, lớn hơn hẳn vế phải ba nhân bốn bằng mười hai. "
            "Khi trượt x về đúng điểm tối ưu x bằng một, vế trái bằng bốn và vế phải cũng bằng bốn: dấu bằng xảy ra đúng lúc y bằng f phẩy của x.",
        ),
        (
            "s4_abs",
            132.2,
            163.1,
            "Xét thêm một ví dụ kinh điển: liên hợp của hàm trị tuyệt đối f x bằng trị tuyệt đối x. "
            "Khi độ dốc y có trị tuyệt đối nhỏ hơn hoặc bằng một, đường thẳng y x luôn nằm dưới chữ V, "
            "nên khoảng cách lớn nhất là không, đạt tại gốc tọa độ. "
            "Nhưng hễ trị tuyệt đối y vượt quá một, đường y x vượt lên trên chữ V và độ chênh vọt ra cộng vô cùng. "
            "Vậy liên hợp của trị tuyệt đối x chính là hàm chỉ thị của đoạn âm một đến một.",
        ),
        (
            "s5_summary",
            165.8,
            187.4,
            "Tóm tắt bốn tính chất kỳ diệu của hàm liên hợp Fenchel: "
            "f sao y là cực đại của y chuyển vị x trừ f x; "
            "f sao luôn là hàm lồi đóng; "
            "bất đẳng thức Fenchel-Young đạt dấu bằng khi y là dưới vi phân tại x; "
            "và liên hợp kép f hai sao trả về đúng f khi f đóng và lồi.",
        ),
    ],
    "opt-0340-quasiconvex-overview.mp4": [
        (
            "s1_sublevel",
            1.2,
            42.7,
            "Chào bạn! Khi rời khỏi thế giới hàm lồi, lớp hàm tự nhiên tiếp theo là hàm giả lồi: "
            "tất cả các tập mức dưới S an-pha gồm những điểm x có f x nhỏ hơn hoặc bằng an-pha đều phải là tập lồi. "
            "Hãy xem ví dụ f x bằng căn của trị tuyệt đối x. "
            "Khi quét ngưỡng ngang an-pha âm, tập mức dưới là tập rỗng, hiển nhiên lồi. "
            "Khi an-pha không âm, tập mức dưới là đoạn đóng từ trừ an-pha bình đến cộng an-pha bình, luôn là một đoạn thẳng liền mạch, "
            "không bao giờ bị tách đôi, nên căn trị tuyệt đối x là hàm giả lồi.",
        ),
        (
            "s2_notcvx",
            45.4,
            83.3,
            "Nhưng hãy cẩn thận: căn của trị tuyệt đối x là hàm giả lồi, chứ không phải hàm lồi! "
            "Ta kiểm chứng ngay bằng phép thử dây cung trên đoạn từ x bằng không đến y bằng bốn. "
            "Tại trung điểm z bằng hai, giá trị hàm là căn hai, xấp xỉ một phẩy bốn một bốn. "
            "Trong khi đó, điểm giữa trên dây cung vàng chỉ bằng trung bình cộng của không và hai, tức là một phẩy không. "
            "Vì một phẩy bốn một bốn lớn hơn một, đồ thị nhô lên trên dây cung, vi phạm bất đẳng thức Jensen, nhưng vẫn chỉ có một đáy duy nhất tại không.",
        ),
        (
            "s3_bisect",
            86.0,
            124.5,
            "Vì sao hàm giả lồi vẫn giải tối ưu toàn cục rất hiệu quả? Câu trả lời là thuật toán chia đôi dựa trên tập mức dưới lồi. "
            "Biết giá trị tối ưu p sao nằm trong khoảng l đến u, ở mỗi bước ta thử ngưỡng giữa t bằng l cộng u chia đôi, "
            "rồi giải một bài toán khả thi lồi xem tập S t có khác rỗng hay không. "
            "Nếu có điểm thỏa mãn, ta hạ trần u xuống t; nếu rỗng, ta nâng sàn l lên t. "
            "Khoảng chứa nghiệm co một nửa sau mỗi vòng và đạt độ chính xác ép-xi-lon cực nhanh theo hàm lốc cơ số hai.",
        ),
        (
            "s4_counter",
            127.2,
            158.4,
            "Còn hàm nào thì không giả lồi? Hãy xem hàm hai thung lũng g x bằng x bình trừ một tất cả bình. "
            "Khi mức cắt an-pha lớn hơn hoặc bằng một, tập mức dưới vẫn là một đoạn liền duy nhất. "
            "Nhưng ngay khi an-pha hạ xuống dưới một, phần dưới nhát cắt bị xé thành hai hòn đảo rời rạc quanh âm một và dương một. "
            "Hợp của hai đoạn rời nhau không còn là tập lồi, nên hàm hai đáy này không phải hàm giả lồi.",
        ),
        (
            "s5_summary",
            161.1,
            182.8,
            "Tóm lại về hàm giả lồi: miền xác định lồi và mọi tập mức dưới đều lồi; "
            "mọi hàm lồi đều giả lồi, nhưng chiều ngược lại không đúng như căn trị tuyệt đối x; "
            "trên một chiều, đồ thị chỉ đơn điệu hoặc có một đáy duy nhất; "
            "và tối ưu hàm giả lồi giải được bằng chia đôi qua chuỗi bài toán khả thi lồi.",
        ),
    ],
    "opt-0341-quasiconvex-definition.mp4": [
        (
            "s1_linfrac",
            1.2,
            47.5,
            "Chào bạn! Hãy cùng khảo sát bốn họ hàm giả lồi kinh điển, bắt đầu từ hàm phân thức tuyến tính "
            "f x bằng hai x cộng một chia x cộng một trên miền x lớn hơn âm một. "
            "Tính đạo hàm bậc hai ta thấy f hai phẩy âm, tức là hàm lõm chặt, hoàn toàn không lồi. "
            "Thế nhưng khi viết tập mức dưới f x nhỏ hơn hoặc bằng an-pha rồi nhân chéo với mẫu số dương x cộng một, "
            "ta thu được bất đẳng thức tuyến tính hai trừ an-pha nhân x nhỏ hơn hoặc bằng an-pha trừ một. "
            "Tại an-pha bằng một phẩy năm, tập mức dưới là nửa khoảng từ âm một đến một, là tập lồi. Hàm này thực chất giả tuyến tính.",
        ),
        (
            "s2_log",
            50.2,
            85.1,
            "Ví dụ thứ hai làm rõ sự khác biệt giữa giả lồi, giả lõm và giả tuyến tính trên hàm lô-ga-rít tự nhiên lốc x. "
            "Với mọi ngưỡng an-pha, tập mức dưới lốc x nhỏ hơn hoặc bằng an-pha là khoảng từ không đến e mũ an-pha, một đoạn lồi, nên lốc x giả lồi. "
            "Đồng thời, tập mức trên lốc x lớn hơn hoặc bằng an-pha là nửa đường thẳng từ e mũ an-pha tới cộng vô cùng, cũng là tập lồi, nên lốc x giả lõm. "
            "Vừa giả lồi vừa giả lõm khiến lốc x trở thành hàm giả tuyến tính.",
        ),
        (
            "s3_ceil",
            87.8,
            122.7,
            "Tính giả lồi thậm chí không đòi hỏi hàm phải liên tục! "
            "Hãy xem hàm bậc thang làm tròn lên ceil x, với vô số bước nhảy rời rạc tại các số nguyên. "
            "Khi ta quét đường cắt ngang an-pha, điều kiện ceil x nhỏ hơn hoặc bằng an-pha tương đương với x nhỏ hơn hoặc bằng phần nguyên dưới của an-pha. "
            "Đó luôn là một tia lồi kéo dài về âm vô cùng, nên ceil x vẫn là hàm giả tuyến tính. "
            "Tương tự, độ dài chỉ số khác không lớn nhất của một vector cũng có tập mức dưới là không gian con, nên giả lồi.",
        ),
        (
            "s4_ratio",
            125.4,
            160.3,
            "Ví dụ thứ tư xuất hiện trong hình học và xử lý tín hiệu: "
            "tỉ số khoảng cách chuẩn hai từ x đến a chia cho khoảng cách từ x đến b, trên nửa không gian gần a hơn b. "
            "Bất đẳng thức tập mức dưới tương đương với bình phương khoảng cách tới a nhỏ hơn hoặc bằng an-pha bình nhân bình phương khoảng cách tới b. "
            "Với mọi an-pha nhỏ hơn một, đây chính là phương trình của một hình cầu Euclid tâm nghiêng về phía a, luôn lồi; "
            "khi an-pha tiến tới một, hình cầu phình to thành nửa không gian.",
        ),
        (
            "s5_summary",
            163.0,
            184.5,
            "Tóm tắt bốn họ hàm giả lồi quan trọng: "
            "phân thức tuyến tính trên miền mẫu dương là hàm giả tuyến tính; "
            "mọi hàm đơn điệu trên R như lốc x, x mũ ba hay hàm làm tròn lên đều giả tuyến tính; "
            "độ dài hiệu dụng của vector là hàm giả lồi; "
            "và tỉ số khoảng cách tạo ra các tập mức dưới dạng hình cầu.",
        ),
    ],
    "opt-0342-quasiconvex-properties.mp4": [
        (
            "s1_modjensen",
            1.2,
            47.0,
            "Chào bạn! Làm sao kiểm tra tính giả lồi mà không cần vẽ từng tập mức dưới? "
            "Câu trả lời là bất đẳng thức Jensen biến đổi: tại mọi điểm trộn trên đoạn nối x và y, "
            "giá trị hàm không được vượt quá trần max của f x và f y, thay vì trung bình cộng. "
            "Thử ngay trên hàm lốc x với x bằng một, y bằng e bình, xấp xỉ bảy phẩy ba tám chín. "
            "Tại trung điểm z bằng bốn phẩy một chín năm, f z xấp xỉ một phẩy bốn ba bốn. "
            "Giá trị này lớn hơn dây cung một phẩy không nên trượt Jensen thường, nhưng vẫn nhỏ hơn hẳn trần max bằng hai, nên đạt chuẩn giả lồi.",
        ),
        (
            "s2_3shapes",
            49.7,
            90.2,
            "Trên một chiều, mọi hàm liên tục giả lồi đều phải thuộc đúng một trong ba hình dạng đơn giản: "
            "dạng thứ nhất là hàm không giảm trên toàn miền, như lốc x hay x mũ ba; "
            "dạng thứ hai là hàm không tăng trên toàn miền, như e mũ trừ x; "
            "và dạng thứ ba là giảm dần tới một đáy c duy nhất rồi tăng trở lại, tức là hàm đơn đỉnh tại c. "
            "Không thể có hai thung lũng tách rời, vì phần đỉnh nhô lên ở giữa sẽ phá vỡ ngay bất đẳng thức trần max.",
        ),
        (
            "s3_plateau",
            92.9,
            129.7,
            "Tuy nhiên, có một cạm bẫy sống còn phân biệt hàm giả lồi với hàm lồi: vùng bằng phẳng! "
            "Hãy quan sát viên bi trượt xuống trên đồ thị màu tím: "
            "đoạn từ một đến hai nằm phẳng ngang ở độ cao bằng không. "
            "Mọi điểm bên trong đoạn một hai đều có đạo hàm bằng không và lân cận không cao hơn, "
            "nên đều là cực tiểu địa phương khiến thuật toán tìm kiếm dễ mắc kẹt. "
            "Thế nhưng đáy toàn cục thực sự lại nằm sâu hơn ở x sao bằng không với giá trị âm một!",
        ),
        (
            "s4_bump",
            132.4,
            159.6,
            "Nhìn lại cơ chế vì sao Jensen biến đổi cấm tuyệt đối việc xuất hiện hai đáy tách rời: "
            "ta cố định hai đầu mút và từ từ nâng một ngọn đồi nhỏ ở chính giữa. "
            "Chừng nào đỉnh đồi ở không còn nằm dưới đường nét đứt trần max của hai đầu, hàm vẫn giả lồi. "
            "Nhưng ngay khoảnh khắc f không vượt quá trần max, bất đẳng thức Jensen biến đổi bị vi phạm tức thì và đường cong chuyển sang màu đỏ.",
        ),
        (
            "s5_summary",
            162.3,
            184.0,
            "Tóm tắt các tính chất cốt lõi của hàm giả lồi: "
            "Jensen biến đổi thay trung bình bằng trần max của f x và f y; "
            "trên một chiều chỉ có ba dạng: không giảm, không tăng hoặc đơn đỉnh; "
            "và luôn cảnh giác bẫy vùng bằng phẳng tạo cực tiểu địa phương khác cực tiểu toàn cục.",
        ),
    ],
}
