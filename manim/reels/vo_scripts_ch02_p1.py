"""Vietnamese narration scripts (VieNeu-TTS) for Chapter 02 Part 1 reels (9 videos).

Each entry in VO_SCRIPTS maps an MP4 filename to a list of
(sid, start_sec, max_end_sec, spoken_text) tuples aligned with the exact
Act/beat timestamps of the corresponding Manim script.
"""

VO_SCRIPTS = {
    "convex-sets-hulls_vi.mp4": [
        (
            "s1_def",
            0.5,
            13.2,
            "Chào bạn! Một tập hợp C được gọi là tập lồi nếu với mọi cặp điểm x một, x hai thuộc C, "
            "đoạn thẳng nối hai điểm đó, tức theta x một cộng một trừ theta nhân x hai với theta từ không đến một, "
            "luôn nằm trọn hoàn toàn bên trong C.",
        ),
        (
            "s2_hull",
            14.0,
            28.6,
            "Từ định nghĩa này ta có tổ hợp lồi, với các trọng số không âm có tổng bằng một. "
            "Bao lồi của tập S là giao của mọi tập lồi chứa S, giống như sợi dây thun căng quanh các chiếc đinh. "
            "Những ví dụ chuẩn gồm đa diện, hình cầu chuẩn và đơn hình simplex.",
        ),
    ],
    "opt-0200-convex-sets-overview.mp4": [
        (
            "s1_room",
            1.2,
            41.5,
            "Chào bạn! Hãy tưởng tượng bạn đứng trong một căn phòng và nhìn sang người bạn cùng phòng: "
            "liệu đường thẳng nối hai người có bị bức tường chắn mất không? "
            "Ở bên trái là hình vuông đơn vị C từ không đến một bình phương: "
            "dù chọn hai điểm x, y bất kỳ nào, đoạn thẳng nối chúng vẫn nằm trọn trong C, nên C là tập lồi. "
            "Còn bên phải là hình chữ L S, bỏ đi góc phần tư phía trên bên phải. "
            "Khi lấy x bằng không phẩy năm, một phẩy tám và y bằng một phẩy tám, không phẩy năm cùng thuộc S, "
            "trung điểm z bằng một phẩy mười lăm, một phẩy mười lăm lại rơi ngay vào góc khuyết, chứng tỏ S không lồi.",
        ),
        (
            "s2_hierarchy",
            43.8,
            84.0,
            "Từ một công thức duy nhất theta một x một cộng theta hai x hai, chỉ cần bật tắt các điều kiện trọng số, "
            "ta sinh ra ba họ hình học lớn. "
            "Khi tổng theta một cộng theta hai bằng một và theta tự do, ta có đường thẳng vô hạn của tập affine. "
            "Siết thêm theta không âm, đường thẳng thu hẹp thành đoạn thẳng của tập lồi. "
            "Còn bỏ điều kiện tổng bằng một nhưng giữ theta không âm, ta thu được chùm tia của hình nón lồi. "
            "Từ đây xuất hiện các tập lồi kinh điển như đa diện trong quy hoạch tuyến tính, ellipsoid trong quy hoạch bậc hai, và nón ma trận trong quy hoạch bán xác định.",
        ),
        (
            "s3_epigraph",
            86.2,
            125.0,
            "Bây giờ là mối liên kết vàng giữa tập lồi và hàm lồi thông qua tập trên đồ thị epigraph. "
            "Một hàm số f là hàm lồi khi và chỉ khi vùng nằm phía trên đồ thị của nó, tức tập các điểm có tung độ lớn hơn hoặc bằng f x, là một tập lồi. "
            "Bên trái với parabol f x bằng x bình phương, mọi dây cung nối hai điểm trên đồ thị đều nằm gọn bên trong vùng tô xanh. "
            "Ngược lại bên phải với hàm hai đáy, khi hạ dây cung ngang qua phần gồ lên ở giữa, "
            "điểm giữa dây cung bị rơi ra ngoài vùng trên đồ thị, nên hàm này không lồi.",
        ),
        (
            "s4_ops_sep",
            127.2,
            159.0,
            "Nửa sau của chương hai trang bị cho ta hai công cụ cực kỳ mạnh mẽ. "
            "Thứ nhất là các phép toán bảo toàn tính lồi: giao của hai tập lồi luôn là một tập lồi, "
            "giúp ta xây dựng những miền khả thi phức tạp từ các ràng buộc đơn giản, và ảnh affine A x cộng b cũng luôn giữ nguyên tính lồi. "
            "Thứ hai, khi hai tập lồi tách rời nhau hoàn toàn như hai hình tròn đang trượt ra xa, "
            "ta luôn dựng được ít nhất một siêu phẳng a chuyển vị nhân x bằng b phân tách rạch ròi hai tập đó.",
        ),
        (
            "s5_summary",
            161.2,
            183.0,
            "Tóm lại bốn ý cốt lõi của Chương hai: "
            "tập C lồi khi mọi đoạn thẳng nối hai điểm bất kỳ đều nằm trọn trong C; "
            "chỉ cần một đoạn cắt ra ngoài như hình chữ L là đủ kết luận không lồi; "
            "toàn bộ chương xoay quanh bốn nhánh là phân cấp tổ hợp, tập kinh điển, phép bảo toàn và siêu phẳng phân tách; "
            "cuối cùng, epigraph nối trực tiếp hình học tập lồi với hàm lồi.",
        ),
    ],
    "opt-0210-affine-and-convex.mp4": [
        (
            "s1_subspace",
            1.2,
            37.5,
            "Chào bạn! Hãy hình dung công thức z bằng theta một x một cộng theta hai x hai như một bảng điều khiển có hai công tắc. "
            "Công tắc thứ nhất là tổng theta một cộng theta hai bằng một; công tắc thứ hai là theta một, theta hai đều lớn hơn hoặc bằng không. "
            "Ở trạng thái không, cả hai công tắc đều tắt: hai trọng số chạy hoàn toàn tự do trên tập số thực. "
            "Với hai vector x một bằng một, không và x hai bằng không, hai, tổ hợp tuyến tính z quét khắp cả mặt phẳng R hai và luôn đi qua gốc tọa độ không không. "
            "Đây chính là không gian con tuyến tính.",
        ),
        (
            "s2_affine",
            39.8,
            79.0,
            "Bây giờ ta bật công tắc thứ nhất: tổng theta một cộng theta hai bằng một, nhưng vẫn cho phép trọng số mang dấu âm. "
            "Tập hợp các điểm z tạo thành toàn bộ đường thẳng hai x một cộng x hai bằng hai, kéo dài vô hạn về cả hai phía. "
            "Hãy thử chọn theta một bằng hai và theta hai bằng âm một: "
            "ta tính được z affine bằng hai nhân một, không trừ một nhân không, hai, kết quả là hai, âm hai. "
            "Kiểm tra lại hai nhân hai cộng âm hai đúng bằng hai, nằm trọn trên đường thẳng nhưng vượt ra ngoài đoạn nối x một, x hai.",
        ),
        (
            "s3_convex",
            81.2,
            117.0,
            "Tiếp theo, ta bật cả hai công tắc cùng lúc: tổng trọng số bằng một và mỗi trọng số đều không âm. "
            "Việc khóa theta lớn hơn hoặc bằng không lập tức cắt bỏ hai tia kéo dài ra vô cực, chỉ giữ lại duy nhất đoạn thẳng nối x một và x hai. "
            "Khi chọn theta một bằng không phẩy năm và theta hai bằng không phẩy năm, "
            "ta thu được z lồi bằng không phẩy năm, một, chính là trung điểm cân bằng năm mươi phần trăm giữa hai phương án. "
            "Mọi tổ hợp lồi đều nằm gọn trong đoạn nối này.",
        ),
        (
            "s4_cone",
            119.2,
            160.5,
            "Cuối cùng, ta tắt công tắc tổng bằng một và chỉ bật công tắc thứ hai: theta một, theta hai lớn hơn hoặc bằng không. "
            "Không còn bị ràng buộc tổng bằng một, hai vector có thể co giãn tự do để lấp đầy toàn bộ góc phần tư không âm R cộng hai. "
            "Ví dụ với theta một bằng hai và theta hai bằng một, ta được z nón bằng hai, hai. "
            "Thay vào phương trình đường thẳng cũ, hai nhân hai cộng hai bằng sáu, khác hai, chứng tỏ điểm này đã thoát khỏi đường thẳng ban đầu để đi vào miền nón.",
        ),
        (
            "s5_summary",
            162.8,
            185.0,
            "Tóm lại bảng hai công tắc rất dễ nhớ: "
            "cả hai tắt cho không gian con tuyến tính; "
            "chỉ bật tổng bằng một cho tập affine là đường thẳng vô hạn; "
            "bật cả hai cho tập lồi là đoạn thẳng khép kín; "
            "và chỉ bật không âm cho hình nón lồi là chùm tia xuất phát từ gốc tọa độ.",
        ),
    ],
    "opt-0211-line-segment-ray.mp4": [
        (
            "s1_line",
            1.2,
            40.8,
            "Chào bạn! Ba đối tượng hình học sơ cấp nhất là đường thẳng, đoạn thẳng và tia thực chất đều sinh ra từ cùng một tham số theta. "
            "Xét hai điểm x một bằng một, hai và x hai bằng năm, bốn. "
            "Với công thức x theta bằng theta x một cộng một trừ theta nhân x hai, khi theta chạy tự do trên toàn bộ tập số thực, "
            "điểm x theta quét dọc theo cả đường thẳng vô hạn. "
            "Chẳng hạn tại theta bằng một phẩy năm, nằm ngoài đoạn không một, "
            "ta tính được x tại một phẩy năm bằng âm một, một, vượt quá đầu mút x một về phía bên trái.",
        ),
        (
            "s2_segment",
            43.2,
            84.8,
            "Khi ta giới hạn tham số theta nằm trong đoạn từ không đến một, điểm x theta bị giữ chặt giữa hai đầu mút x một và x hai, tạo thành đoạn thẳng. "
            "Tại theta bằng một, điểm đứng ngay tại x một; còn khi theta bằng không, điểm trùng với x hai. "
            "Thử tại theta bằng không phẩy hai lăm: ta có không phẩy hai lăm nhân một, hai cộng không phẩy bảy lăm nhân năm, bốn, kết quả là bốn, ba phẩy năm. "
            "Vì trọng số một trừ theta bằng không phẩy bảy lăm gấp ba lần theta, điểm nằm gần x hai hơn gấp ba lần so với x một.",
        ),
        (
            "s3_ray",
            87.0,
            128.5,
            "Đối tượng thứ ba là tia, được viết gọn theo điểm gốc x một và vector chỉ phương v bằng x hai trừ x một, tức bốn, hai. "
            "Với t lớn hơn hoặc bằng không, điểm x theo t bằng x một cộng t nhân v xuất phát từ x một tại t bằng không và đi qua x hai tại t bằng một. "
            "Khi kéo dài tới t bằng hai, ta được một, hai cộng hai lần bốn, hai, bằng chín, sáu. "
            "Trong các thuật toán tối ưu hóa, đây chính là công thức tìm kiếm theo đường thẳng: từ điểm hiện tại bước theo hướng giảm d với kích thước bước t không âm.",
        ),
        (
            "s4_compare",
            130.8,
            160.5,
            "Nhìn song song cả ba miền tham số, ta thấy ngay cách miền giá trị quyết định hình dạng không gian. "
            "Theta thuộc tập số thực tạo ra đường thẳng kéo dài vô tận hai đầu, làm khuôn mẫu cho tập affine. "
            "Theta từ không đến một khóa chặt hai đầu mút thành đoạn thẳng, làm khuôn mẫu cho tập lồi. "
            "Còn t lớn hơn hoặc bằng không mở ra tia đơn hướng, làm khuôn mẫu cho hình nón và các hướng vô hạn trong tối ưu hóa.",
        ),
        (
            "s5_summary",
            162.8,
            184.5,
            "Tóm lại chỉ cần nhớ ba công thức: "
            "đường thẳng dùng theta thuộc R không bị chặn; "
            "đoạn thẳng dùng theta từ không đến một nối kín hai đầu mút; "
            "và tia dùng x không cộng t nhân v với t không âm theo một hướng v khác không, ứng dụng trực tiếp vào bước nhảy tìm kiếm đường thẳng.",
        ),
    ],
    "opt-0212-affine-set.mp4": [
        (
            "s1_test",
            1.2,
            41.0,
            "Chào bạn! Một tập hợp C được gọi là tập affine nếu đường thẳng nối hai điểm bất kỳ trong C luôn nằm trọn hoàn toàn trong C. "
            "Xét ví dụ đường thẳng C gồm các điểm thỏa mãn x một cộng hai x hai bằng bốn. "
            "Lấy hai điểm thuộc C là p bằng bốn, không và q bằng không, hai. "
            "Thử chọn theta bằng ba, suy ra một trừ theta bằng âm hai, ta tính được z bằng ba nhân bốn, không trừ hai nhân không, hai, ra mười hai, âm bốn. "
            "Kiểm tra nhanh: mười hai cộng hai nhân âm bốn bằng bốn, nên z vẫn thuộc C. Ngược lại, mọi tập bị chặn như hình tròn không bao giờ là tập affine.",
        ),
        (
            "s2_shift",
            43.4,
            84.8,
            "Một tính chất cấu trúc tuyệt đẹp của tập affine là mọi tập affine C đều viết được dưới dạng x không cộng V, tức là tịnh tiến một không gian con tuyến tính V. "
            "Nếu chọn x không bằng bốn, không thuộc C rồi dịch cả đường thẳng về gốc tọa độ không, "
            "ta thu được không gian con V gồm các vector có v một cộng hai v hai bằng không, chính là đường thẳng sinh bởi vector âm hai, một. "
            "Dù bạn dịch V theo điểm p bằng bốn, không hay theo điểm q bằng không, hai, ta vẫn thu được chính xác cùng một tập C ban đầu, với số chiều affine bằng một.",
        ),
        (
            "s3_reduce",
            87.2,
            127.2,
            "Tính chất C bằng x không cộng V mang lại lợi ích cực lớn trong tối ưu hóa: giảm chiều bài toán và khử ràng buộc đẳng thức. "
            "Thay vì giải bài toán hai biến có ràng buộc x một cộng hai x hai bằng bốn, ta tham số hóa thành x theo t bằng bốn trừ hai t, phẩy t. "
            "Mọi giá trị t thực đều tự động thỏa mãn ràng buộc! "
            "Khi tìm điểm gần gốc tọa độ nhất trên C, tức cực tiểu hóa chuẩn bình phương của x theo t, đạo hàm bằng không cho ngay t sao bằng một phẩy sáu, "
            "và nghiệm tối ưu là không phẩy tám, một phẩy sáu, vuông góc với đường thẳng C.",
        ),
        (
            "s4_hull3d",
            129.6,
            160.2,
            "Cuối cùng là khái niệm bao affine của một tập S, ký hiệu aff S, là tập affine nhỏ nhất chứa S, tạo bởi mọi tổ hợp có tổng trọng số bằng một. "
            "Với hai điểm phân biệt, bao affine là đường thẳng một chiều đi qua chúng. "
            "Với ba điểm không thẳng hàng trong không gian ba chiều, bao affine chính là toàn bộ mặt phẳng nghiêng hai chiều chứa tam giác đó. "
            "Đây cũng là nền tảng để định nghĩa phần trong tương đối trong điều kiện Slater.",
        ),
        (
            "s5_summary",
            162.5,
            184.5,
            "Tóm tắt bốn ý cốt lõi về tập affine: "
            "tập C là affine khi đóng dưới mọi tổ hợp có tổng trọng số bằng một; "
            "mọi tập affine đều tách được thành x không cộng không gian con V duy nhất; "
            "tập nghiệm của hệ phương trình tuyến tính A x bằng b luôn là tập affine; "
            "và tham số hóa x không cộng F t giúp khử hoàn toàn ràng buộc đẳng thức tuyến tính.",
        ),
    ],
    "opt-0214-convex-cone.mp4": [
        (
            "s1_cone",
            1.2,
            37.8,
            "Chào bạn! Hãy hình dung một chùm ánh sáng đèn pin phát ra từ gốc tọa độ không: đó chính là trực giác của hình nón. "
            "Một tập C được gọi là hình nón nếu với mọi điểm x thuộc C và mọi hệ số theta lớn hơn hoặc bằng không, tích theta x vẫn nằm trong C. "
            "Nghĩa là bạn có thể kéo dài vector x ra gấp đôi khi theta bằng hai, hoặc thu co hoàn toàn về gốc tọa độ khi theta bằng không, mà điểm vẫn không thoát ra khỏi C. "
            "Do đó, mọi hình nón khác rỗng chắc chắn phải chứa gốc tọa độ không.",
        ),
        (
            "s2_counter",
            40.2,
            80.5,
            "Nhưng cẩn thận: một hình nón chưa chắc đã là tập lồi! "
            "Hãy xét tập U gồm hợp của hai nửa trục dương trong mặt phẳng. "
            "Nếu lấy điểm ba, không nhân với theta không âm bất kỳ, ta được ba theta, không, vẫn nằm trên trục hoành, nên U đúng là một hình nón. "
            "Tuy nhiên, khi lấy x một bằng một, không và x hai bằng không, một cùng thuộc U rồi cộng lại với trọng số theta một bằng theta hai bằng một, "
            "tổng thu được là điểm một, một nằm lơ lửng giữa mặt phẳng và không thuộc U. Vậy U là hình nón nhưng không lồi.",
        ),
        (
            "s3_hull",
            82.8,
            122.5,
            "Bây giờ, nếu ta lấy tất cả mọi tổ hợp nón theta một nhân một, không cộng theta hai nhân không, một với theta một, theta hai không âm, "
            "các tia sáng sẽ quét đầy toàn bộ góc phần tư thứ nhất R cộng hai. "
            "Tập hợp K vừa lấp đầy này gọi là bao nón của U, ký hiệu cone U. "
            "K vừa là hình nón, vừa là tập lồi, vì mọi tổ hợp không âm của hai điểm bất kỳ trong góc phần tư thứ nhất đều ở lại bên trong nó. "
            "Nói cách khác, cone U là hình nón lồi nhỏ nhất chứa tập U.",
        ),
        (
            "s4_3dconic",
            124.8,
            160.5,
            "Trong không gian nhiều chiều, hình nón lồi chính là xương sống thống nhất ba lớp bài toán tối ưu quan trọng nhất hiện nay. "
            "Với nón không âm R cộng n, ta có quy hoạch tuyến tính LP. "
            "Với nón bậc hai tròn xoay như hình ba chiều đang quay, ta có quy hoạch nón bậc hai SOCP. "
            "Và mở rộng lên không gian ma trận, nón ma trận bán xác định dương S cộng n tạo nên quy hoạch bán xác định SDP.",
        ),
        (
            "s5_summary",
            162.8,
            184.5,
            "Tóm tắt bài học về hình nón: "
            "hình nón đóng dưới phép nhân với số không âm theta, nhưng chưa chắc lồi; "
            "hình nón lồi đòi hỏi đóng dưới mọi tổ hợp không âm theta một x một cộng theta hai x hai; "
            "tập hai nửa trục dương U là phản ví dụ kinh điển và bao nón của nó là R cộng hai; "
            "đây là nền tảng cho bất đẳng thức tổng quát và lý thuyết đối ngẫu nón.",
        ),
    ],
    "opt-0215-hyperplane-halfspace.mp4": [
        (
            "s1_slicer",
            1.2,
            40.5,
            "Chào bạn! Hãy tưởng tượng siêu phẳng a chuyển vị nhân x bằng b như một lưỡi dao phẳng vô hạn cắt đôi không gian R hai thành hai nửa. "
            "Viết dưới dạng trực giao a chuyển vị nhân x trừ x không bằng không, ta thấy ngay mọi vector nằm trên siêu phẳng đều vuông góc với vector pháp tuyến a. "
            "Ở đây, vector a quyết định hướng nghiêng của lưỡi dao, còn hằng số b dịch chuyển vị trí lưỡi dao tịnh tiến dọc theo phương a. "
            "Phía cùng chiều với a là nửa không gian dương a chuyển vị x lớn hơn hoặc bằng b, còn phía ngược lại là nửa không gian âm.",
        ),
        (
            "s2_example",
            42.8,
            87.5,
            "Cùng giải ví dụ cụ thể trong bài học: siêu phẳng H có phương trình ba x một cộng bốn x hai bằng mười, và điểm gốc x không là không, không. "
            "Trước hết, chuẩn Euclid của vector pháp tuyến a bằng ba, bốn là căn của ba bình cộng bốn bình, đúng bằng năm. "
            "Do đó, khoảng cách ngắn nhất từ gốc tọa độ tới siêu phẳng là trị tuyệt đối của không trừ mười chia cho năm, bằng hai. "
            "Khi thổi phồng đường tròn từ gốc tọa độ tới bán kính r bằng hai, đường tròn chạm tiếp tuyến siêu phẳng tại đúng hình chiếu vuông góc x sao bằng một phẩy hai, một phẩy sáu.",
        ),
        (
            "s3_3d",
            90.0,
            129.0,
            "Trong không gian ba chiều R ba, siêu phẳng không còn là đường thẳng nữa mà trở thành một mặt phẳng hai chiều quen thuộc. "
            "Ví dụ hai trong bài học là mặt phẳng x một trừ hai x hai cộng x ba bằng bốn, với vector pháp tuyến a bằng một, âm hai, một vuông góc mặt phẳng. "
            "Mặt phẳng này cắt ba trục tọa độ lần lượt tại bốn, không, không; không, âm hai, không; và không, không, bốn. "
            "Tổng quát trong R mũ n, siêu phẳng luôn là một tập affine đóng có số chiều n trừ một.",
        ),
        (
            "s4_svm",
            131.5,
            160.8,
            "Tại sao siêu phẳng lại xuất hiện khắp nơi trong Khoa học Dữ liệu và Học máy? "
            "Bởi vì mọi bộ phân loại tuyến tính hay mạng nơ-ron đều dùng siêu phẳng a chuyển vị x bằng b làm ranh giới phân tách hai lớp dữ liệu dương và âm. "
            "Trong mô hình máy vector hỗ trợ SVM, độ rộng lề an toàn giữa hai lớp tỷ lệ nghịch với chuẩn của a là hai chia chuẩn a. "
            "Còn trong tối ưu có ràng buộc, tại nghiệm tối ưu, vector gradient luôn song song với pháp tuyến a.",
        ),
        (
            "s5_summary",
            163.0,
            184.8,
            "Tóm tắt bốn công thức vàng về siêu phẳng: "
            "siêu phẳng a chuyển vị x bằng b với a khác không là tập affine chiều n trừ một; "
            "hai nửa không gian a chuyển vị x nhỏ hơn hoặc bằng b và lớn hơn hoặc bằng b đều là tập lồi đóng; "
            "khoảng cách từ x không tới H bằng trị tuyệt đối a chuyển vị x không trừ b chia chuẩn a; "
            "và hình chiếu vuông góc được tính trực tiếp bằng cách bước ngược theo hướng pháp tuyến a.",
        ),
    ],
    "opt-0220-important-examples.mp4": [
        (
            "s1_test4",
            1.2,
            51.0,
            "Chào bạn! Để nắm vững các tập lồi kinh điển, hãy thử đặt cùng một điểm x bằng không phẩy năm, không phẩy năm vào bốn miền khả thi khác nhau. "
            "Thứ nhất, với hình cầu Euclid đơn vị B hai, chuẩn l hai của x bằng căn không phẩy năm, xấp xỉ không phẩy bảy không bảy, nhỏ hơn một, nên x nằm gọn bên trong. "
            "Thứ hai, với hình thoi đơn vị B một theo chuẩn l một, tổng trị tuyệt đối bằng không phẩy năm cộng không phẩy năm, đúng bằng một, tức x nằm ngay trên biên. "
            "Thứ ba, với đơn hình xác suất delta hai, x không âm và tổng tọa độ bằng một, nên x thuộc đơn hình. "
            "Nhưng thứ tư, với nửa không gian hai x một cộng x hai nhỏ hơn hoặc bằng một, giá trị vế trái bằng một phẩy năm lớn hơn một, nên x bị đẩy ra ngoài.",
        ),
        (
            "s2_lp",
            53.8,
            92.2,
            "Bây giờ ta nhóm các tập lồi kinh điển thành ba họ gạch xây chính. "
            "Nhóm đầu tiên là họ tuyến tính của quy hoạch tuyến tính LP, gồm siêu phẳng, nửa không gian, đa diện và đơn hình. "
            "Mỗi bất đẳng thức tuyến tính cắt bỏ một nửa không gian; giao hữu hạn của chúng tạo thành một đa diện P lồi như hình ngũ giác đang vẽ. "
            "Khi tối ưu hóa một hàm mục tiêu tuyến tính theo hướng mũi tên vàng xoay quanh, nghiệm tối ưu của LP luôn nhảy qua lại và đạt được tại chính các đỉnh của đa diện.",
        ),
        (
            "s3_norm",
            94.8,
            131.8,
            "Nhóm thứ hai là họ chuẩn và bậc hai, đóng vai trò trung tâm trong học máy và thống kê. "
            "Hình cầu chuẩn B p gồm các điểm có chuẩn l p nhỏ hơn hoặc bằng một luôn là tập lồi với mọi p lớn hơn hoặc bằng một. "
            "Khi p bằng một, hình thoi có các góc nhọn nằm trên trục tọa độ, giúp tạo ra nghiệm thưa trong hồi quy Lasso. "
            "Khi p tăng lên hai, biên trở thành hình tròn trơn đều mọi hướng như trong hồi quy Ridge. "
            "Và khi p tiến ra vô cùng, hình cầu biến thành hình vuông giới hạn biên độ từng tọa độ.",
        ),
        (
            "s4_conic",
            134.2,
            167.2,
            "Nhóm thứ ba là phân cấp tối ưu hóa nón ngày càng tổng quát: LP nằm trong SOCP, và SOCP nằm trong SDP. "
            "Cấp cơ bản nhất là LP với nón góc phần tư không âm R cộng n. "
            "Mở rộng ra là quy hoạch nón bậc hai SOCP sử dụng nón chuẩn Euclid có chuẩn x nhỏ hơn hoặc bằng t. "
            "Và tổng quát nhất trong ba lớp này là quy hoạch bán xác định SDP làm việc trên nón các ma trận đối xứng bán xác định dương S cộng n.",
        ),
        (
            "s5_summary",
            169.8,
            191.5,
            "Tóm lại bộ sưu tập tập lồi kinh điển gồm ba nhóm trụ cột: "
            "nhóm tuyến tính gồm siêu phẳng, nửa không gian, đa diện và đơn hình cho LP; "
            "nhóm chuẩn và bậc hai gồm hình cầu Euclid, chuẩn l một, l vô cùng và ellipsoid cho QP; "
            "nhóm hình nón gồm R cộng n, nón bậc hai và nón ma trận S cộng n. "
            "Nhận diện đúng khối gạch sẽ giúp bạn chọn ngay bộ giải tối ưu nhất.",
        ),
    ],
    "opt-0221-convex-sets-examples.mp4": [
        (
            "s1_ellipsoid",
            1.2,
            42.8,
            "Chào bạn! Hãy đi sâu vào hình học chi tiết của bốn họ tập lồi chủ lực, bắt đầu từ ellipsoid. "
            "Xét ví dụ bài học: ellipsoid tâm x c bằng một, không với ma trận P đường chéo chín và bốn, tương ứng phương trình x một trừ một tất cả bình chia chín cộng x hai bình chia bốn nhỏ hơn hoặc bằng một. "
            "Về mặt hình học, đây chính là ảnh của hình cầu đơn vị khi kéo giãn theo hai bán trục căn chín bằng ba, căn bốn bằng hai rồi tịnh tiến tâm về một, không. "
            "Kiểm tra điểm p bằng ba, một cho giá trị bốn phần chín cộng một phần tư bằng hai mươi lăm phần ba mươi sáu, nhỏ hơn một nên nằm trong; "
            "còn điểm q bằng bốn, một cho một phẩy hai lăm lớn hơn một nên nằm ngoài.",
        ),
        (
            "s2_normball",
            45.2,
            87.2,
            "Tiếp theo, tại sao hình cầu chuẩn l p chỉ lồi khi p lớn hơn hoặc bằng một? "
            "Hãy quan sát khi p bằng không phẩy năm, nhỏ hơn một: biên bị lõm vào trong thành hình sao bốn cánh. "
            "Dây cung nối điểm một, không và không, một lập tức cắt xuyên ra bên ngoài, nên tập này không lồi vì vi phạm bất đẳng thức tam giác. "
            "Ngay khi p chạm mốc một, biên duỗi thẳng thành hình thoi và bắt đầu lồi. "
            "Từ đó trở đi, với p bằng hai là hình tròn hay p tiến ra vô cùng là hình vuông, mọi đoạn thẳng nối hai điểm bất kỳ luôn nằm trọn bên trong.",
        ),
        (
            "s3_halfspace",
            89.6,
            122.2,
            "Thứ ba, chứng minh nửa không gian đóng a chuyển vị x nhỏ hơn hoặc bằng b luôn là tập lồi rất ngắn gọn. "
            "Giả sử x một và x hai cùng thuộc nửa không gian, tức a chuyển vị x một nhỏ hơn hoặc bằng b và a chuyển vị x hai nhỏ hơn hoặc bằng b. "
            "Với mọi theta từ không đến một, nhờ tính tuyến tính của tích vô hướng và tính không âm của hai trọng số, "
            "a chuyển vị nhân tổ hợp lồi của chúng cũng nhỏ hơn hoặc bằng theta b cộng một trừ theta nhân b, đúng bằng b. "
            "Tuy nhiên nửa không gian không phải tập affine vì nó có biên chặn một phía.",
        ),
        (
            "s4_simplex",
            124.6,
            160.2,
            "Cuối cùng là đơn hình, tiếng Anh là simplex, đa diện đơn giản nhất có phần trong khác rỗng trong không gian R mũ n, được tạo bởi bao lồi của k cộng một điểm độc lập affine. "
            "Trong không gian không chiều nó là một điểm; một chiều là đoạn thẳng; hai chiều là tam giác; và ba chiều là khối tứ diện bốn đỉnh như hình đang quay. "
            "Đặc biệt trong khoa học dữ liệu, đơn hình xác suất delta n là bao lồi của các vector đơn vị chuẩn, nơi mỗi điểm biểu diễn duy nhất một phân phối xác suất.",
        ),
        (
            "s5_summary",
            162.6,
            184.2,
            "Tóm tắt bốn họ ví dụ chủ lực: "
            "siêu phẳng và nửa không gian đều là tập lồi đóng; "
            "đa diện là giao hữu hạn các nửa không gian, còn đơn hình là bao lồi của các đỉnh độc lập affine; "
            "hình cầu chuẩn l p lồi với mọi p lớn hơn hoặc bằng một; "
            "và ellipsoid là hình cầu đơn vị được kéo giãn theo căn bậc hai giá trị riêng của ma trận P.",
        ),
    ],
}
