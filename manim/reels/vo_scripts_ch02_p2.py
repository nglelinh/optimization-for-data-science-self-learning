"""Vietnamese narration scripts for Chapter 02 Part 2 Manim reels (VieNeu-TTS)."""

# VO_SCRIPTS maps MP4 filename -> list of (sid, start_sec, max_end_sec, spoken_text)
# All math symbols are spelled out as natural spoken Vietnamese.

VO_SCRIPTS = {
    "opt-0222-convex-cone-examples.mp4": [
        (
            "s1_soc",
            1.2,
            40.0,
            "Chào bạn! Trong bài học này, chúng ta cùng khám phá bộ ba hình nón quyền lực của tối ưu lồi. "
            "Đầu tiên là hình nón chuẩn, hay nón bậc hai, thường gọi vui là nón kem: "
            "tập hợp các cặp x, t sao cho chuẩn hai của x nhỏ hơn hoặc bằng t. "
            "Ở mỗi độ cao t không âm, mặt cắt ngang chính là hình cầu Euclid bán kính t, "
            "và mọi tia đi từ đỉnh không không hướng lên trên đều nằm trọn bên trong nón. "
            "Đây là nền tảng cho bài toán quy hoạch nón bậc hai dùng mô tả rủi ro phương sai.",
        ),
        (
            "s2_normal_cone",
            42.8,
            82.0,
            "Tiếp theo là hình nón pháp tuyến N C tại điểm x thuộc tập lồi C, "
            "gồm các vector g tạo góc tù với mọi bước dịch chuyển vào trong C. "
            "Hình dạng của nón pháp tuyến thay đổi rất thú vị theo vị trí điểm x: "
            "khi x nằm ở phần trong, nón pháp tuyến chỉ gồm đúng vector không; "
            "khi chạm biên trơn trên cạnh, ta có duy nhất một tia pháp tuyến hướng ra ngoài; "
            "còn tại đỉnh nhọn góc vuông, nón pháp tuyến mở rộng thành cả một hình quạt chín mươi độ, "
            "nơi điều kiện tối ưu đòi hỏi trừ gradient của f phải nằm trong nón pháp tuyến.",
        ),
        (
            "s3_psd_cone",
            84.5,
            130.0,
            "Thứ ba là hình nón ma trận nửa xác định dương S cộng hai, "
            "gồm các ma trận đối xứng hai nhân hai có x không âm, z không âm và x nhân z lớn hơn hoặc bằng y bình phương. "
            "Xét ví dụ cụ thể: ma trận A có hàng một là bốn, hai và hàng hai là hai, một, "
            "có giá trị riêng năm và không, định thức bằng không nên nằm ngay trên biên của nón. "
            "Ma trận B đường chéo một và bốn có hai giá trị riêng dương nên nằm hẳn bên trong. "
            "Khi cộng lại, C bằng A cộng B có vết bằng mười, định thức bằng hai mươi mốt, "
            "giá trị riêng là bảy và ba đều dương, nằm trọn bên trong hình nón.",
        ),
        (
            "s4_why_convex",
            132.5,
            160.5,
            "Vì sao hình nón ma trận nửa xác định dương luôn là tập lồi? "
            "Bởi định nghĩa tương đương nói rằng ma trận X thuộc S cộng n khi và chỉ khi "
            "z chuyển vị nhân X nhân z lớn hơn hoặc bằng không với mọi vector z. "
            "Với mỗi vector z cố định, bất đẳng thức đó là một nửa không gian tuyến tính theo X. "
            "Giao của vô số nửa không gian lồi luôn tạo thành một tập lồi đóng, "
            "giúp quy hoạch bán xác định giải được trong thời gian đa thức.",
        ),
        (
            "s5_summary",
            163.0,
            184.0,
            "Tóm lại bộ ba hình nón cốt lõi: "
            "nón bậc hai chuẩn hai của x nhỏ hơn hoặc bằng t dùng cho S O C P; "
            "nón pháp tuyến N C tại x quyết định điều kiện dừng tối ưu tại biên hoặc đỉnh nhọn; "
            "và hình nón ma trận nửa xác định dương S cộng n đóng với phép cộng, "
            "là nền móng của quy hoạch bán xác định.",
        ),
    ],
    "opt-0230-preserve-convexity.mp4": [
        (
            "s1_intersection",
            1.2,
            36.0,
            "Chào bạn! Làm thế nào để nhận biết nhanh một tập phức tạp có lồi hay không? "
            "Phép toán đầu tiên luôn bảo toàn tính lồi là phép giao: "
            "giao của họ bất kỳ các tập lồi, dù hữu hạn như đa diện hay vô hạn như nón ma trận nửa xác định dương, đều luôn lồi. "
            "Quan sát phần giao giữa hai hình tròn S một và S hai, mọi đoạn thẳng nối hai điểm đều nằm trọn bên trong. "
            "Ngược lại, phép hợp S một hợp S hai nói chung không bảo toàn tính lồi, "
            "vì khi tách hai hình tròn ra, trung điểm đoạn nối lập tức rơi ra ngoài.",
        ),
        (
            "s2_affine",
            38.5,
            76.0,
            "Phép toán thứ hai là ánh xạ affine f x bằng A x cộng b. "
            "Cả ảnh trực tiếp f của C lẫn nghịch ảnh f mũ trừ một của D đều giữ nguyên tính lồi, "
            "vì các phép co giãn, kéo xiên, xoay và tịnh tiến đều biến đoạn thẳng thành đoạn thẳng. "
            "Từ đây ta suy ra tổng Minkowski S một cộng S hai cũng bảo toàn tính lồi, "
            "như khi trượt hình tròn dọc theo chu vi hình vuông tạo ra hình vuông bo góc. "
            "Trong thực tế, tập nghiệm của bất đẳng thức ma trận tuyến tính chính là nghịch ảnh affine của S cộng n.",
        ),
        (
            "s3_perspective",
            78.5,
            119.5,
            "Phép toán thứ ba là hàm phối cảnh P z, t bằng z chia t với t dương, giống như phép chiếu qua lỗ kim lên màn ảnh t bằng một. "
            "Xét ví dụ trong bài học: điểm u một có tọa độ hai, một cho giá trị P bằng hai; "
            "điểm u hai có tọa độ mười hai, ba cho giá trị P bằng bốn. "
            "Tại trung điểm ứng với theta bằng không phẩy năm, ta được u mid là bảy, hai, "
            "nên P tại trung điểm là bảy chia hai bằng ba phẩy năm, chứ không phải ba. "
            "Lý do là trọng số tổ hợp lồi đã biến đổi thành muy bằng không phẩy hai lăm, "
            "và không phẩy hai lăm nhân hai cộng không phẩy bảy lăm nhân bốn đúng bằng ba phẩy năm.",
        ),
        (
            "s4_linear_frac",
            122.3,
            157.5,
            "Kết hợp ánh xạ affine rồi đưa qua hàm phối cảnh, ta thu được hàm phân thức tuyến tính: "
            "f x bằng A x cộng b chia cho c chuyển vị x cộng d, trên miền mẫu số dương. "
            "Quan sát lưới hình vuông đơn vị biến hình dần thành một tứ giác: "
            "mọi cạnh thẳng và đoạn chéo vẫn hoàn toàn thẳng tắp. "
            "Do đó cả ảnh xuôi lẫn nghịch ảnh qua hàm phân thức tuyến tính đều lồi, "
            "giúp ta giải các bài toán tối ưu tỷ số lợi nhuận trên rủi ro.",
        ),
        (
            "s5_summary",
            160.2,
            182.8,
            "Tóm lại bốn phép toán vàng bảo toàn tính lồi: "
            "một là phép giao bất kỳ, còn phép hợp thì không; "
            "hai là ánh xạ affine cùng tổng Minkowski; "
            "ba là hàm phối cảnh z chia t biến đoạn thẳng thành đoạn thẳng; "
            "và bốn là hàm phân thức tuyến tính ghép giữa affine và phối cảnh.",
        ),
    ],
    "opt-0240-generalized-inequalities.mp4": [
        (
            "s1_proper_cone",
            1.2,
            36.8,
            "Chào bạn! Làm sao so sánh hai vector hay hai ma trận như so sánh hai số thực? "
            "Ta cần khái niệm hình nón thích hợp K với đủ bốn điều kiện: lồi, đóng, đặc và nhọn. "
            "Đặc nghĩa là phần trong khác rỗng, tức chứa được một quả cầu mở; "
            "còn nếu góc mở co về không độ thành một tia một chiều thì mất tính đặc. "
            "Nhọn nghĩa là K giao với trừ K chỉ gồm điểm gốc không, không chứa cả đường thẳng; "
            "nếu mở rộng tới một trăm tám mươi độ thành nửa mặt phẳng thì mất tính nhọn. "
            "Đủ bốn điều kiện này, phép so sánh tổng quát sẽ có tính phản xạ, phản đối xứng và bắc cầu.",
        ),
        (
            "s2_partial_order",
            39.2,
            77.5,
            "Với hình nón thích hợp K bằng góc phần tư không âm hai chiều, "
            "ta định nghĩa x nhỏ hơn hoặc bằng y theo K khi hiệu y trừ x thuộc K, tức từng tọa độ của y không nhỏ hơn x. "
            "Điểm khác biệt lớn so với trục số thực là hai vector có thể không so sánh được với nhau. "
            "Khi điểm y quay quanh x: vào góc phần tư trên phải x cộng K thì x nhỏ hơn hoặc bằng y; "
            "vào góc dưới trái x trừ K thì y nhỏ hơn hoặc bằng x; "
            "còn ở hai góc chéo còn lại, ta không thể xếp thứ tự chúng, nên đây gọi là thứ tự bộ phận.",
        ),
        (
            "s3_loewner",
            80.0,
            123.5,
            "Áp dụng lên hình nón ma trận nửa xác định dương S cộng hai, ta có thứ tự Loewner. "
            "Xét ba ma trận trong bài học: A có hàng một là ba, một và hàng hai là một, hai; "
            "B là ma trận đường chéo hai và một; C là ma trận đường chéo ba và không. "
            "Hiệu A trừ B là ma trận toàn một, có giá trị riêng là hai và không đều không âm, "
            "nằm ngay trên biên của nón nên B nhỏ hơn hoặc bằng A. "
            "Trong khi đó, C trừ B có hai giá trị riêng trái dấu là dương một và âm một, "
            "rơi ra ngoài cả nón dương lẫn nón âm, nên B và C không so sánh được.",
        ),
        (
            "s4_min_minimal",
            126.0,
            160.5,
            "Từ thứ tự bộ phận nảy sinh hai khái niệm hoàn toàn khác nhau trong tối ưu đa mục tiêu. "
            "Bên trái là phần tử tối tiểu, khi toàn bộ tập S một nằm trọn trong x một cộng K: "
            "x một nhỏ hơn mọi điểm khác và luôn là duy nhất. "
            "Bên phải là phần tử cực tiểu, hay điểm tối ưu Pareto, khi vùng x trừ K chỉ cắt tập S hai tại đúng x: "
            "không có điểm nào vượt trội hơn nó. "
            "Trên một tập lồi tròn, vô số điểm cực tiểu nối lại tạo thành cả một đường cong biên Pareto.",
        ),
        (
            "s5_summary",
            162.8,
            182.0,
            "Tóm tắt bốn ý chính: "
            "hình nón thích hợp cần đủ lồi, đóng, đặc và nhọn; "
            "bất đẳng thức tổng quát định nghĩa thứ tự bộ phận qua hiệu thuộc K; "
            "thứ tự Loewner kiểm tra qua dấu các giá trị riêng của hiệu ma trận; "
            "và phân biệt rõ phần tử tối tiểu duy nhất với biên cực tiểu Pareto.",
        ),
    ],
    "opt-0250-separating-supporting-hyperplanes.mp4": [
        (
            "s1_sep_hp",
            1.2,
            40.3,
            "Chào bạn! Định lý siêu phẳng phân tách khẳng định rằng hai tập lồi rời nhau "
            "luôn có thể ngăn cách bởi một siêu phẳng. "
            "Xét ví dụ trong bài học: hình tròn C bán kính một tâm không không, "
            "và hình tròn D bán kính một tâm bốn không. "
            "Khi tìm cặp điểm gần nhau nhất giữa hai hình tròn, ta thu được c sao bằng một không và d sao bằng ba không, "
            "khoảng cách bằng hai. "
            "Lấy vector pháp tuyến a bằng d sao trừ c sao là hai không, đi qua trung điểm m là hai không, "
            "ta có ngay siêu phẳng phân tách chặt hai x một bằng bốn, tức đường thẳng x một bằng hai với lề rộng một mỗi bên.",
        ),
        (
            "s2_strict_trap",
            42.8,
            78.2,
            "Để phân tách nghiêm ngặt theo nghĩa bất đẳng thức ngặt ở hai phía, "
            "ta cần C và D lồi, đóng, rời nhau và có ít nhất một tập bị chặn. "
            "Nếu cả hai tập đều không bị chặn, hãy xem phản ví dụ: "
            "tập C nằm trên đường hyperbol y lớn hơn hoặc bằng một trên x với x dương, và tập D là nửa mặt phẳng y nhỏ hơn hoặc bằng không. "
            "Hai tập này lồi, đóng và hoàn toàn rời nhau, nhưng khi x tiến ra vô cùng, khoảng cách một trên x tiến về không, "
            "nên đường thẳng y bằng không chỉ tách yếu được chúng chứ không thể tách chặt.",
        ),
        (
            "s3_nonconvex",
            80.6,
            119.0,
            "Điều kiện cả hai tập phải lồi cũng hoàn toàn bắt buộc. "
            "Quan sát một hình trăng khuyết C không lồi ôm lấy hình tròn D nằm gọn ở phần lõm bên trong: "
            "rõ ràng C và D không có điểm chung nào. "
            "Thế nhưng khi ta quay một đường thẳng ứng viên đủ ba trăm sáu mươi độ tiếp xúc quanh hình tròn D, "
            "mọi đường thẳng đều cắt xuyên qua phần sừng của trăng khuyết C hoặc chạm vào D. "
            "Không tồn tại bất kỳ siêu phẳng nào phân tách được hai tập khi tính lồi bị phá vỡ.",
        ),
        (
            "s4_supporting",
            121.5,
            159.0,
            "Chuyển sang định lý siêu phẳng hỗ trợ: tại mọi điểm biên x không của một tập lồi C, "
            "luôn tồn tại pháp tuyến a khác không sao cho toàn bộ tập C nằm về một phía. "
            "Hãy so sánh hai trường hợp trên màn hình. "
            "Bên trái là đường tròn có biên trơn: tại mỗi điểm biên chỉ có duy nhất một tiếp tuyến hỗ trợ, "
            "ứng với một hướng pháp tuyến ngoài. "
            "Bên phải là đỉnh nhọn của tam giác: tại đỉnh này ta có cả một hình quạt gồm vô số siêu phẳng hỗ trợ xoay liên tục.",
        ),
        (
            "s5_summary",
            161.4,
            180.5,
            "Tóm lại hai định lý trụ cột của hình học lồi: "
            "hai tập lồi rời nhau luôn có siêu phẳng phân tách, và sẽ tách chặt nếu cả hai đóng kèm một tập bị chặn; "
            "tại mọi điểm biên của một tập lồi luôn có ít nhất một siêu phẳng hỗ trợ; "
            "đây chính là nền tảng cho máy vector hỗ trợ S V M, bổ đề Farkas và đối ngẫu mạnh Slater.",
        ),
    ],
    "opt-0260-dual-cones-overview.mp4": [
        (
            "s1_dual_def",
            1.2,
            38.8,
            "Chào bạn! Hình nón đối ngẫu K sao của một hình nón K là tập hợp mọi vector y "
            "có tích vô hướng y chuyển vị nhân x không âm với mọi x thuộc K. "
            "Về mặt hình học, y thuộc K sao khi và chỉ khi y tạo một góc nhọn hoặc vuông, "
            "tức nhỏ hơn hoặc bằng chín mươi độ, với tất cả các tia nằm trong K. "
            "Khi vector y quay đủ một vòng quanh gốc tọa độ, ngay lúc nó tạo góc tù với một tia của K, "
            "tích vô hướng chuyển sang âm và y rơi ra ngoài K sao. "
            "Đặc biệt, K sao là giao của vô số nửa không gian nên luôn lồi và đóng.",
        ),
        (
            "s2_witness",
            41.1,
            80.0,
            "Ứng dụng trực tiếp nhất của K sao là kiểm tra một vector x có thuộc K hay không qua nhân chứng đối ngẫu. "
            "Trên góc phần tư không âm hai chiều, K và K sao trùng nhau. "
            "Với x bằng hai, ba: dù ta chọn bất kỳ lambda nào trong K sao, tích vô hướng cũng luôn dương, chứng tỏ x thuộc K. "
            "Ngược lại, với x bằng hai, âm một: khi quét lambda, ta tìm thấy ngay một nhân chứng là không, một thuộc K sao "
            "cho tích vô hướng bằng âm một nhỏ hơn không, lập tức bác bỏ x thuộc K.",
        ),
        (
            "s3_self_dual",
            82.5,
            121.3,
            "Trong tối ưu hóa hình nón có ba hình nón kinh điển mang tính tự đối ngẫu, tức K sao bằng chính K. "
            "Thứ nhất là góc phần tư không âm trong quy hoạch tuyến tính. "
            "Thứ hai là nón bậc hai chuẩn l hai với góc mở đúng chín mươi độ, như mô hình ba chiều đang xoay: "
            "hai tia đối diện trên biên vuông góc nhau nên K sao khớp khít với K. "
            "Thứ ba là nón ma trận nửa xác định dương S cộng n theo tích vô hướng vết X Y, nền tảng của quy hoạch bán xác định.",
        ),
        (
            "s4_scalarize",
            123.8,
            158.8,
            "Sức mạnh lớn nhất của K sao là vô hướng hóa bài toán tối ưu đa mục tiêu. "
            "Thay vì loay hoay so sánh các vector theo thứ tự bộ phận trong không gian nhiều chiều, "
            "ta chỉ cần chọn một vector trọng số dương lambda nằm trong phần trong của K sao, "
            "rồi giải bài toán vô hướng quen thuộc là cực tiểu hóa lambda chuyển vị nhân x trên tập khả thi S. "
            "Khi quét hướng lambda trong K sao, tiếp tuyến tương ứng sẽ trượt dọc và quét trọn toàn bộ biên tối ưu Pareto.",
        ),
        (
            "s5_summary",
            161.2,
            180.5,
            "Tóm lại bốn điểm cốt lõi về tổng quan hình nón đối ngẫu: "
            "K sao tập hợp các hướng góc nhọn với K và luôn là hình nón lồi đóng; "
            "chỉ cần một nhân chứng trong K sao là đủ bác bỏ tư cách thành viên của K; "
            "ba hình nón tự đối ngẫu là R cộng n, nón chuẩn l hai và S cộng n; "
            "và trọng số trong K sao giúp vô hướng hóa tìm trực tiếp biên Pareto.",
        ),
    ],
    "opt-0261-dual-cones.mp4": [
        (
            "s1_breathing",
            1.2,
            40.5,
            "Chào bạn! Một tính chất hình học cực đẹp của hình nón đối ngẫu là quy luật đảo chiều bao hàm. "
            "Nếu góc mở của hình nón K là hai alpha, thì góc mở của hình nón đối ngẫu K sao đúng bằng một trăm tám mươi độ trừ hai alpha. "
            "Hãy quan sát nhịp thở đối ngẫu: khi K co hẹp lại còn ba mươi sáu độ, K sao phình to ra tới một trăm bốn mươi bốn độ; "
            "ngược lại, khi K mở rộng ra, K sao lập tức thu hẹp lại. "
            "Tức là K một nằm trong K hai sẽ kéo theo K hai sao nằm trong K một sao, và nếu K lồi đóng thì đối ngẫu hai lần quay về chính K.",
        ),
        (
            "s2_supporting",
            43.0,
            80.5,
            "Hãy xem mối liên hệ giữa hình nón đối ngẫu và siêu phẳng hỗ trợ ngay tại gốc tọa độ không. "
            "Một vector y thuộc K sao khi và chỉ khi nửa không gian y chuyển vị nhân x lớn hơn hoặc bằng không "
            "chứa trọn toàn bộ hình nón K bên trong nó. "
            "Lúc này, vector đối trừ y chính là pháp tuyến hướng ra ngoài của một siêu phẳng hỗ trợ cho K tại gốc. "
            "Ngược lại, nếu ta xoay vector z ra khỏi K sao, đường biên nửa không gian lập tức cắt xuyên qua lòng hình nón K.",
        ),
        (
            "s3_norm_cones",
            83.0,
            124.0,
            "Quy luật đối ngẫu còn tỏa sáng rực rỡ trên các hình nón chuẩn. "
            "Nếu K là hình nón gắn với một chuẩn bất kỳ, thì K sao chính là hình nón gắn với chuẩn đối ngẫu của chuẩn đó. "
            "Ta biết chuẩn l hai tự đối ngẫu, nên nón tròn l hai tự đối ngẫu. "
            "Còn cặp chuẩn l vô cực và l một thì đối ngẫu lẫn nhau! "
            "Trên không gian ba chiều đang xoay, nón l vô cực màu xanh lam là một hình chóp đáy vuông, "
            "còn đối ngẫu của nó là nón l một màu hồng mang dáng hình chóp đáy thoi nằm gọn bên trong.",
        ),
        (
            "s4_num_check",
            126.5,
            161.8,
            "Hãy kiểm chứng bằng số cụ thể từ bài học: trên lát cắt t bằng một của nón l vô cực, miền x là hình vuông trừ một đến một. "
            "Cho vector y bằng hai, âm ba. Để tích vô hướng y chuyển vị nhân x đạt giá trị nhỏ nhất trên hình vuông, "
            "ta chọn các dấu ngược lại với y, rơi vào đỉnh bất lợi nhất x sao bằng âm một, một, cho tích bằng âm năm. "
            "Với s bằng năm, điểm v là hai, âm ba, năm thỏa âm năm cộng năm bằng không nên thuộc K sao. "
            "Hạ s xuống bốn, giá trị tại đỉnh âm một, một tụt xuống âm một, nên điểm w bị loại ngay.",
        ),
        (
            "s5_summary",
            164.2,
            183.5,
            "Tóm tắt bốn tính chất trọng tâm của hình nón đối ngẫu: "
            "K sao luôn lồi đóng vì là giao các nửa không gian; "
            "phép lấy đối ngẫu đảo chiều bao hàm và thỏa song đối ngẫu khi K lồi đóng; "
            "đối ngẫu của nón chuẩn là nón của chuẩn đối ngẫu; "
            "và trong khi R cộng n, l hai, S cộng n tự đối ngẫu, thì nón l vô cực đối ngẫu với nón l một.",
        ),
    ],
    "opt-0262-dual-generalized-inequalities.mp4": [
        (
            "s1_minimum",
            1.2,
            38.5,
            "Chào bạn! Khi sử dụng bất đẳng thức tổng quát theo hình nón thích hợp K, "
            "ta nhận được tiêu chuẩn đối ngẫu: x nhỏ hơn hoặc bằng y theo K khi và chỉ khi "
            "lambda chuyển vị nhân x nhỏ hơn hoặc bằng lambda chuyển vị nhân y với mọi lambda không âm theo K sao. "
            "Đặc biệt hơn, một điểm x là phần tử tối tiểu của tập S khi và chỉ khi với mọi vector lambda dương ngặt trong K sao, "
            "x luôn là nghiệm cực tiểu duy nhất của bài toán lambda chuyển vị nhân z. "
            "Trên hình, dù hướng pháp tuyến lambda quét hết góc phần tư mở, siêu phẳng vẫn luôn chốt chặt tại đúng đỉnh x min.",
        ),
        (
            "s2_four_pts",
            40.8,
            83.2,
            "Còn đối với phần tử cực tiểu Pareto, ta áp dụng bài toán vô hướng hóa trên ví dụ bốn phương án trong bài học: "
            "p một là một bốn, p hai là hai hai, p ba là bốn một, và p bốn là ba ba. "
            "Dễ thấy p bốn bị p hai vượt trội ở cả hai tiêu chí nên không bao giờ là cực tiểu. "
            "Bây giờ quét ba vector trọng số dương: "
            "với lambda bằng một, một, giá trị tại bốn điểm là năm, bốn, năm, sáu nên đường mức chạm p hai đầu tiên; "
            "chọn lambda bằng ba, một, giá trị nhỏ nhất là bảy tại p một; "
            "còn với lambda bằng một, ba, nghiệm tối ưu chuyển sang p ba.",
        ),
        (
            "s3_nonconvex_dent",
            85.8,
            123.5,
            "Một lưu ý cực kỳ quan trọng: chiều ngược của định lý vô hướng hóa chỉ đúng khi tập S lồi! "
            "Quan sát một tập S không lồi có một vùng lõm màu hồng hướng về phía gốc tọa độ. "
            "Mọi điểm nằm trong vùng lõm này đều là điểm cực tiểu Pareto hợp lệ vì không có điểm nào trong S tốt hơn chúng cả. "
            "Tuy nhiên, khi ta đẩy một đường thẳng mức có pháp tuyến dương từ ngoài vào, "
            "nó luôn chạm hai mỏm lồi phía ngoài trước và nhảy cóc qua toàn bộ vùng lõm ở giữa.",
        ),
        (
            "s4_production",
            126.0,
            162.5,
            "Ứng dụng thực tế kinh điển của vô hướng hóa là bài toán biên sản xuất hiệu quả. "
            "Giả sử doanh nghiệp cần hai tài nguyên đầu vào là lao động x một và điện năng x hai, "
            "với tập phương án khả thi P nằm phía trên đường cong lồi màu xanh. "
            "Khi đơn giá tài nguyên là lambda một và lambda hai dương, bài toán tối thiểu tổng chi phí tìm điểm tiếp xúc trên biên. "
            "Mỗi lần tỷ giá lambda một trên lambda hai thay đổi, điểm vận hành tối ưu x sao sẽ trượt mượt mà dọc theo biên hiệu quả.",
        ),
        (
            "s5_summary",
            165.0,
            184.2,
            "Tóm lại bốn ý chính về bất đẳng thức tổng quát đối ngẫu: "
            "so sánh theo K tương đương so sánh mọi hình chiếu dương theo K sao; "
            "phần tử tối tiểu là nghiệm duy nhất cho mọi lambda dương ngặt; "
            "phần tử Pareto tìm được bằng cách giải bài toán vô hướng với một lambda dương ngặt; "
            "và chỉ khi tập khả thi lồi thì vô hướng hóa mới không bỏ sót vùng lõm.",
        ),
    ],
    "opt-0270-convex-sets-applications.mp4": [
        (
            "s1_softmax",
            1.2,
            45.0,
            "Chào bạn! Tập lồi xuất hiện ở khắp mọi nơi trong trí tuệ nhân tạo hiện đại từ năm hai nghìn không trăm hai hai đến nay. "
            "Ứng dụng đầu tiên là đơn hình xác suất delta ba, miền đầu ra của hàm Softmax và cơ chế Attention trong các mô hình ngôn ngữ lớn. "
            "Xét ví dụ vector logit ba lớp z bằng hai, một, không. "
            "Ở nhiệt độ chuẩn tau bằng một, xác suất đầu ra là không phẩy sáu sáu năm, không phẩy hai bốn năm và không phẩy không chín không. "
            "Khi hạ nhiệt độ xuống tau bằng không phẩy năm, phân phối dồn mạnh về không phẩy tám sáu bảy ở lớp đầu tiên; "
            "còn khi tau tiến về không, điểm xác suất chạm đỉnh argmax một không không.",
        ),
        (
            "s2_neural_collapse",
            47.5,
            82.5,
            "Ứng dụng thứ hai là hiện tượng Neural Collapse ở giai đoạn cuối khi huấn luyện mạng sâu. "
            "Các nghiên cứu lý thuyết chỉ ra rằng vector đặc trưng trung bình của từng lớp không phân bố lộn xộn, "
            "mà tự động đẩy nhau ra xa tối đa trên mặt cầu đơn vị để đạt đối xứng hoàn hảo. "
            "Với ba lớp trên mặt phẳng, ba vector hội tụ về ba đỉnh của một tam giác đều tạo với nhau các góc đúng một trăm hai mươi độ. "
            "Mọi cấu hình khung đơn hình đều góc này đều là cực tiểu toàn cục của hàm mất mát Cross-Entropy.",
        ),
        (
            "s3_wasserstein_dro",
            85.0,
            123.3,
            "Ứng dụng thứ ba là tối ưu hóa bền vững theo phân phối Wasserstein, gọi tắt là D R O, "
            "giúp mô hình học máy chống chịu tốt khi dữ liệu thực tế bị lệch khỏi dữ liệu huấn luyện. "
            "Quả cầu Wasserstein bán kính epsilon quanh phân phối thực nghiệm P mũ gồm mọi phân phối Q có chi phí dịch chuyển khối lượng không vượt quá epsilon. "
            "Vì quả cầu này là một tập lồi, bài toán tìm phân phối xấu nhất Q sao trên biên "
            "có thể quy đổi gọn về một bài toán tối ưu lồi giải được chính xác.",
        ),
        (
            "s4_fairness",
            125.8,
            161.3,
            "Ứng dụng thứ tư là công bằng thuật toán trong học máy có trách nhiệm. "
            "Ràng buộc ngang bằng nhân khẩu học yêu cầu chênh lệch tỷ lệ dự đoán dương giữa hai nhóm A và B "
            "không vượt quá ngưỡng cho phép epsilon. "
            "Hai bất đẳng thức tuyến tính này cắt hình vuông xác suất thành một dải đa diện lồi dọc theo đường chéo. "
            "Nếu một mô hình ứng viên x không rơi ra ngoài dải khi siết chặt epsilon, "
            "biên của đa diện chính là siêu phẳng phân tách chứng nhận mô hình đó vi phạm tiêu chuẩn công bằng.",
        ),
        (
            "s5_summary",
            163.8,
            183.0,
            "Tóm lại ba miền lồi dẫn dắt học máy hiện đại: "
            "đơn hình xác suất điều khiển bởi nhiệt độ Softmax và cấu trúc hình học Neural Collapse; "
            "quả cầu Wasserstein làm tập bất định lồi cho tối ưu hóa bền vững; "
            "và polytope công bằng biểu diễn qua giao của đơn hình với các ràng buộc tuyến tính.",
        ),
    ],
    "opt-0280-convex-sets-quiz.mp4": [
        (
            "s1_weights",
            1.2,
            41.0,
            "Chào bạn! Trước khi làm hai mươi lăm câu trắc nghiệm Chương hai, hãy nắm chắc ba trục phân biệt cốt lõi. "
            "Trục thứ nhất là nhận diện họ tập hợp dựa vào điều kiện của các trọng số theta. "
            "Xét tổ hợp theta một x một cộng theta hai x hai: "
            "nếu chỉ yêu cầu tổng bằng một với theta thực bất kỳ, ta quét trọn cả đường thẳng vô tận, đó là tập affine. "
            "Khi siết thêm điều kiện trọng số không âm, tức theta nằm từ không đến một, ta chỉ giữ lại đoạn thẳng nối hai điểm, đó là tập lồi. "
            "Còn nếu bỏ điều kiện tổng bằng một nhưng vẫn giữ các trọng số không âm, tập hợp mở thành hình quạt các tia từ gốc không, gọi là nón lồi.",
        ),
        (
            "s2_three_sets",
            43.6,
            84.2,
            "Hãy thực hành chẩn đoán nhanh ba tập hợp trong không gian hai chiều từ bài học. "
            "Tập A là giao của hình tròn bán kính hai với nửa không gian x một cộng x hai lớn hơn hoặc bằng một: "
            "vì cả hai đều lồi nên phép giao A chắc chắn là tập lồi. "
            "Tập B là hợp của hai hình tròn bán kính một có tâm tại không không và ba không: "
            "trung điểm một phẩy năm không nằm ngoài cả hai hình tròn nên B không lồi. "
            "Còn tập C gồm các điểm có x hai lớn hơn hoặc bằng trị tuyệt đối của x một là một hình chữ V đóng với phép cộng và nhân dương, tức một nón lồi.",
        ),
        (
            "s3_p_norm",
            86.6,
            123.6,
            "Bây giờ là hai cái bẫy kinh điển ở Câu mười hai và Câu hai mươi hai. "
            "Ở Câu mười hai, hình cầu đơn vị theo chuẩn p luôn lồi với mọi p lớn hơn hoặc bằng một, "
            "từ chuẩn vô cực hình vuông, đến p bằng hai hình tròn, rồi p bằng một hình thoi. "
            "Nhưng ngay khi p nhỏ hơn một, chẳng hạn p bằng không phẩy năm, biên hình bị hõm sâu vào trong, "
            "khiến đoạn nối hai điểm rơi ra ngoài nên không phải chuẩn và không lồi. "
            "Ở Câu hai mươi hai, điểm một một viết thành không phẩy hai lăm A cộng không phẩy hai lăm B cộng không phẩy năm C nên nằm trong bao lồi tam giác.",
        ),
        (
            "s4_ops_hp",
            126.0,
            161.2,
            "Trục thứ hai và thứ ba giúp bạn tránh nhầm lẫn ở các câu mười ba đến mười lăm và câu hai mươi lăm. "
            "Về phép toán bảo toàn tính lồi: giao, affine và phối cảnh luôn giữ tính lồi; còn phép hợp và phép hiệu nói chung bị hỏng. "
            "Về hai định lý siêu phẳng: bên trái là siêu phẳng phân tách dùng cho hai tập lồi rời nhau, ngăn cách chúng về hai phía. "
            "Còn bên phải là siêu phẳng hỗ trợ dùng cho một tập lồi duy nhất ngay tại một điểm biên x không, chạm tiếp tuyến vào tập hợp.",
        ),
        (
            "s5_summary",
            163.6,
            182.8,
            "Chốt nhanh bảng ghi nhớ cho bài Quiz Chương hai: "
            "một là kiểm tra điều kiện trọng số để phân biệt affine, lồi và nón lồi; "
            "hai là phép giao, affine, phối cảnh bảo toàn lồi còn hợp và hiệu thì không; "
            "ba là hình cầu p chuẩn lồi khi p lớn hơn hoặc bằng một và lõm khi p nhỏ hơn một; "
            "bốn là phân tách hai tập rời nhau, hỗ trợ tại biên một tập.",
        ),
    ],
    "opt-0290-convex-sets-exercises.mp4": [
        (
            "s1_poly_dual",
            1.2,
            42.5,
            "Chào bạn! Trong video thực hành Chương hai, ta cùng giải bốn dạng bài tập trọng tâm bằng tay. "
            "Bài mẫu đầu tiên: tìm hình nón đối ngẫu của hình nón đa diện K sinh bởi hai vector v một bằng một không và v hai bằng một hai. "
            "Một vector y thuộc K sao khi và chỉ khi nó có tích vô hướng không âm với cả hai tia sinh: "
            "y một lớn hơn hoặc bằng không cho tia biên w một bằng không một vuông góc với v một; "
            "và y một cộng hai y hai không âm cho tia biên w hai bằng hai, âm một vuông góc với v hai. "
            "Kết quả góc của K xấp xỉ sáu mươi ba phẩy bốn độ thì góc của K sao đúng bằng một trăm mười sáu phẩy sáu độ, tổng tròn một trăm tám mươi độ.",
        ),
        (
            "s2_ex3_sep",
            45.0,
            82.5,
            "Bài tập ba: dựng siêu phẳng phân tách chặt giữa đơn hình tam giác C có x một cộng x hai nhỏ hơn hoặc bằng một với x không âm, "
            "và điểm đơn lẻ D tại hai, hai. "
            "Do tính đối xứng, hình chiếu gần nhất từ hai, hai lên đơn hình C chính là trung điểm cạnh huyền x sao bằng không phẩy năm, không phẩy năm, "
            "với khoảng cách bằng ba chia căn hai. "
            "Vector pháp tuyến cùng phương với một, một nên siêu phẳng có dạng x một cộng x hai bằng b. "
            "Mọi giá trị b nằm trong khoảng mở một đến bốn đều tách chặt, và trung trực lề cực đại nằm tại b bằng hai phẩy năm.",
        ),
        (
            "s3_ex4_ex9",
            85.0,
            123.8,
            "Chuyển sang Bài tập bốn và Bài tập chín. "
            "Bên trái, bao lồi của cung parabol t, t bình phương với t từ âm một đến một "
            "được lấp đầy bởi mọi dây cung nằm ngang, tạo thành miền x một bình phương nhỏ hơn hoặc bằng x hai và nhỏ hơn hoặc bằng một. "
            "Bên phải minh họa định lý Carathéodory trong không gian hai chiều: "
            "mọi điểm trong bao lồi chỉ cần tối đa ba đỉnh để biểu diễn. "
            "Chẳng hạn tâm không không của hình thoi ban đầu dùng bốn trọng số một phần tư, "
            "có thể rút gọn chỉ còn một nửa tại một không cộng một nửa tại âm một không.",
        ),
        (
            "s4_ex6_proj",
            126.2,
            160.5,
            "Bài tập sáu xét phép chiếu Euclidean từ một điểm ngoài x không lên hai tập lồi đóng quen thuộc. "
            "Bên trái, để chiếu lên quả cầu chuẩn l hai bán kính r, ta chỉ cần co vector x không dọc theo phương bán kính về độ dài r, "
            "tức nhân r với x không chia chuẩn hai của x không. "
            "Bên phải, khi chiếu lên hình hộp chuẩn l vô cực từ trừ r đến r, lời giải cực kỳ gọn nhẹ: "
            "ta chỉ việc cắt từng tọa độ của x không vào trong đoạn trừ r đến r bằng hàm clip. "
            "Đây chính là bước nền tảng của thuật toán hạ gradient chiếu.",
        ),
        (
            "s5_summary",
            163.0,
            182.2,
            "Tóm lại bốn kỹ năng thực hành cốt lõi của Chương hai: "
            "tính nón đối ngẫu đa diện bằng cách kiểm tra tích vô hướng trên các tia sinh; "
            "dựng siêu phẳng phân tách qua hình chiếu gần nhất và mặt trung trực; "
            "dùng định lý Carathéodory rút gọn biểu diễn bao lồi xuống tối đa n cộng một đỉnh; "
            "và tính nhanh phép chiếu lên cầu l hai bằng co bán kính hoặc lên hộp l vô cực bằng phép cắt tọa độ.",
        ),
    ],
}
