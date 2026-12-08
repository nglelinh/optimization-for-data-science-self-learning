"""Vietnamese narration scripts for Chapter 06 Part 2 (8 Manim reels).

Each entry maps MP4 filename -> list of (sid, start_sec, max_end_sec, spoken_text).
All math symbols and formulas are spelled out naturally in spoken Vietnamese.
"""

VO_SCRIPTS = {
    "opt-0635-conditions-practicalities.mp4": [
        (
            "s1_sandwich",
            1.0,
            36.5,
            "Chào bạn! Trong bài sáu gạch không ba gạch năm, ta xét các điều kiện hội tụ và tính thực tiễn của hạ gradient. "
            "Với bài toán bình phương tối thiểu ép bê-ta bằng một nửa chuẩn hai của y trừ ích bê-ta bình phương, "
            "giả sử ma trận ích là đường chéo hai và không phẩy năm. "
            "Khi đó ma trận Hét-xi-an hằng số bằng ích chuyển vị nhân ích, tức đường chéo bốn và không phẩy hai lăm. "
            "Ta có hằng số trơn L bằng bốn phẩy không là giá trị riêng lớn nhất, và hằng số lồi mạnh mờ bằng không phẩy hai lăm. "
            "Nhờ vậy, đường cong hàm ép luôn bị kẹp chặt giữa hai parabol cận dưới mờ và cận trên L tại mọi điểm.",
        ),
        (
            "s2_ridge",
            39.0,
            78.5,
            "Điều gì xảy ra khi số chiều p lớn hơn số mẫu n? "
            "Khi đó ích chuyển vị nhân ích suy biến, mờ bằng không và đường đồng mức bị kéo dẹt vô hạn. "
            "Giải pháp kinh điển là cộng thêm số hạng điều chuẩn Rít-gi một nửa lam-đa nhân chuẩn hai của bê-ta bình phương. "
            "Với lam-đa bằng không phẩy bảy lăm, ma trận Hét-xi-an mới tăng thêm không phẩy bảy lăm đơn vị, trở thành đường chéo bốn phẩy bảy lăm và một phẩy không. "
            "Chỉ số điều kiện kap-pa lập tức giảm từ mười sáu xuống còn bốn phẩy bảy lăm, tức cải thiện hơn ba phẩy ba lần, giúp đường đồng mức tròn trịa và hội tụ nhanh hơn hẳn.",
        ),
        (
            "s3_stopping",
            81.5,
            120.5,
            "Trong thực tế ta không hề biết giá trị tối ưu ép sao, vậy làm sao dám dừng vòng lặp? "
            "Câu trả lời là dùng bất đẳng thức Pê-Lờ: sai số ép trừ ép sao luôn nhỏ hơn hoặc bằng một phần hai mờ mới nhân chuẩn gradient bình phương. "
            "Với mờ mới bằng một phẩy không sau khi thêm Rít-gi, khi chuẩn gradient giảm chạm ngưỡng không phẩy không hai, "
            "ta có ngay chứng chỉ sai số ép trừ ép sao nhỏ hơn hoặc bằng không phẩy năm nhân không phẩy không hai bình phương, tức không phẩy không không không hai. "
            "Thực hành tốt là kết hợp thêm kiểm tra độ biến thiên hàm, bước nhảy biến và giới hạn số vòng lặp tối đa.",
        ),
        (
            "s4_3d_bowl",
            123.5,
            157.5,
            "Nhìn trong không gian ba chiều, khi p lớn hơn n và chưa có Rít-gi, thung lũng có đáy phẳng khiến nghiệm không duy nhất. "
            "Ngay khi cộng độ cong dương mờ lớn hơn không từ điều chuẩn Rít-gi, mặt hàm cong vút lên thành một chiếc chảo parabol có đáy cực tiểu duy nhất. "
            "Đừng quên ưu điểm lớn của hạ gradient: mỗi bước chỉ tốn chi phí cỡ n nhân p phép tính, rẻ hơn rất nhiều so với phương pháp Niu-tơn tốn cỡ p lập phương.",
        ),
        (
            "s5_summary",
            160.5,
            182.5,
            "Tóm lại bốn điểm cốt lõi của bài học: "
            "độ trơn L và lồi mạnh mờ được xác định từ bình phương giá trị kỳ dị của ma trận ích; "
            "chỉ số điều kiện kap-pa bằng L chia mờ quyết định tốc độ hội tụ; "
            "Rít-gi giúp cứu trường hợp p lớn hơn n; "
            "và chuẩn gradient nhỏ hơn hoặc bằng căn của hai mờ ép-xi-lon là chứng chỉ dừng an toàn.",
        ),
    ],
    "opt-0636-can-we-do-better.mp4": [
        (
            "s1_lower_bound",
            1.0,
            36.5,
            "Chào bạn! Hạ gradient thông thường đạt tốc độ ô lớn của một trên ca trên hàm lồi trơn. Liệu ta có thể làm nhanh hơn nữa không? "
            "Trong mô hình hộp đen bậc nhất, ở bước thứ ca, nghiệm ích ca chỉ có thể nằm trong không gian sinh bởi điểm xuất phát và các gradient đã quan sát trước đó. "
            "Nét-xte-rốp đã xây dựng một hàm bậc hai dạng chuỗi khớp nối cực kỳ khéo léo: mỗi lần gọi hàm chỉ đánh thức được thêm tối đa một tọa độ mới khác không. "
            "Vì thế, mọi thuật toán bậc nhất đều bị chặn bởi cận dưới lý thuyết ô lớn của một trên ca bình phương.",
        ),
        (
            "s2_race",
            39.0,
            78.5,
            "Hãy xem cuộc đua tốc độ giữa hạ gradient thường và phương pháp tăng tốc Nét-xte-rốp khi cần đạt sai số mục tiêu ép-xi-lon bằng mười mũ trừ bốn. "
            "Với tốc độ ô lớn của một trên ép-xi-lon, hạ gradient thường phải chạy cỡ mười nghìn vòng lặp mới chạm đích. "
            "Trong khi đó, thuật toán tăng tốc Nét-xte-rốp đạt tốc độ tối ưu ô lớn của một trên căn ép-xi-lon, nên chỉ cần căn bậc hai của mười nghìn, tức đúng một trăm vòng lặp. "
            "Nhanh hơn gấp một trăm lần mà chi phí tính toán mỗi bước gần như không đổi.",
        ),
        (
            "s3_lookahead",
            81.5,
            120.5,
            "Bí quyết của Nét-xte-rốp nằm ở một bước nhìn trước miễn phí. "
            "Thay vì tính gradient ngay tại điểm hiện tại ích ca, thuật toán lấy đà theo quán tính bê-ta ca để nhảy tới điểm nhìn trước y ca bằng ích ca cộng bê-ta ca nhân hiệu ích ca trừ ích ca trừ một. "
            "Sau đó mới tính gradient tại y ca rồi cập nhật ích ca cộng một bằng y ca trừ tê nhân gradient tại y ca, với hệ số bê-ta ca xấp xỉ ca trừ một chia ca cộng hai. "
            "Nhờ nhìn trước, quỹ đạo Nét-xte-rốp bẻ cong mượt mà và lướt thẳng vào tâm thung lũng thay vì đi dích dắc.",
        ),
        (
            "s4_canyon",
            123.5,
            157.5,
            "Xét trong không gian ba chiều một hẻm núi lồi mạnh có điều kiện rất xấu với kap-pa bằng mười nghìn. "
            "Hạ gradient thường phụ thuộc tuyến tính vào kap-pa, nên hệ số co mỗi bước chỉ là một trừ một phần mười nghìn, bằng không phẩy chín chín chín chín. "
            "Ngược lại, Nét-xte-rốp chỉ phụ thuộc vào căn bậc hai của kap-pa, tức bằng một trăm, nên hệ số co cải thiện thành một trừ một phần một trăm, bằng không phẩy chín chín. "
            "Số vòng lặp để đạt cùng độ chính xác giảm đúng một trăm lần.",
        ),
        (
            "s5_summary",
            160.5,
            182.5,
            "Tóm tắt định lý cận dưới Nét-xte-rốp: "
            "sai số ở bước ca luôn lớn hơn hoặc bằng ba L chuẩn ích không trừ ích sao bình phương chia ba mươi hai nhân ca cộng một tất cả bình. "
            "Phương pháp tăng tốc Nét-xte-rốp chạm đúng cận dưới tối ưu này: ô lớn của một trên căn ép-xi-lon cho hàm lồi trơn, và ô lớn của căn kap-pa nhân lô-ga-rít một trên ép-xi-lon cho hàm lồi mạnh.",
        ),
    ],
    "opt-0640-gradient-boosting.mp4": [
        (
            "s1_init",
            1.0,
            34.5,
            "Chào bạn! Hôm nay ta khám phá Gradient Boosting dưới góc nhìn hạ gradient trong không gian hàm số. "
            "Xét ví dụ ba điểm dữ liệu một mười, hai mười hai và ba hai mươi, với tốc độ học ê-ta bằng không phẩy năm. "
            "Ở bước khởi tạo, mô hình hằng số tối ưu ép không là trung bình cộng của mười, mười hai và hai mươi, bằng mười bốn. "
            "Khi dùng hàm mất mát bình phương sai số, âm gradient chính là phần dư y i trừ ép không, tạo thành véc-tơ âm bốn, âm hai, dương sáu, với tổng mất mát ban đầu bằng hai mươi tám.",
        ),
        (
            "s2_m1",
            37.0,
            76.5,
            "Sang vòng lặp mờ bằng một, ta huấn luyện một cây quyết định một tầng, gọi là cây gốc hát một, để khớp vào véc-tơ phần dư vừa tính. "
            "Với ngưỡng chia ích nhỏ hơn hoặc bằng hai phẩy năm, nhánh trái gom trung bình của âm bốn và âm hai thành âm ba, còn nhánh phải giữ dương sáu. "
            "Sau đó ta cộng thêm bước nhảy ê-ta bằng không phẩy năm nhân hát một vào ép không, thu được dự đoán mới ép một là mười hai phẩy năm, mười hai phẩy năm và mười bảy. "
            "Chỉ sau đúng một cây đầu tiên, hàm mất mát đã lao dốc từ hai mươi tám xuống còn bảy phẩy bảy lăm.",
        ),
        (
            "s3_seq",
            79.0,
            118.5,
            "Tiếp tục sang vòng mờ bằng hai, phần dư còn lại là âm hai phẩy năm, âm không phẩy năm và dương ba. "
            "Khớp thêm cây gốc thứ hai với ê-ta bằng không phẩy năm, mất mát tiếp tục giảm sâu xuống còn hai phẩy sáu tám bảy lăm. "
            "Khi ta nối tiếp tám cây luân phiên chia tại ngưỡng một phẩy năm và hai phẩy năm, các bậc thang dự đoán gọt sạch phần dư còn sót lại. "
            "Đây là khác biệt bản chất: Boosting sửa sai tuần tự để giảm độ chệch, còn Bagging chạy song song để giảm phương sai.",
        ),
        (
            "s4_3d_func",
            121.0,
            155.5,
            "Hãy nhìn góc độ hình học ba chiều của hạ gradient trong không gian hàm. "
            "Mỗi mô hình ép là một điểm u có ba tọa độ là giá trị dự đoán tại ba mẫu dữ liệu. "
            "Hướng âm gradient đê bằng y trừ u đóng vai trò mũi tên kéo điểm u tiến thẳng về đích y là mười, mười hai, hai mươi. "
            "Thay vì nhảy thẳng trên dữ liệu huấn luyện, ta khớp cây yếu tê ca theo hướng đê để mô hình tổng quát hóa tốt sang dữ liệu mới.",
        ),
        (
            "s5_summary",
            158.0,
            180.5,
            "Tóm lại thuật toán Gradient Boosting gồm ba bước lặp: "
            "tính phần dư giả là âm đạo hàm riêng của hàm mất mát; "
            "khớp một cây quyết định yếu tê ca theo bình phương tối thiểu vào phần dư đó; "
            "và cập nhật mô hình cộng thêm ê-ta nhân tê ca. "
            "Đây chính là nền móng toán học của ích-gi-bút, lai-gi-bi-em và cát-bút trên dữ liệu dạng bảng.",
        ),
    ],
    "opt-0670-regularization-losses.mp4": [
        (
            "s1_geom2d",
            1.0,
            36.5,
            "Chào bạn! Tại sao điều chuẩn Lát-xô lờ một lại tạo ra nghiệm thưa có nhiều trọng số bằng không, còn Rít-gi lờ hai thì không? "
            "Hãy nhìn hình học hai chiều quanh nghiệm bình phương tối thiểu thông thường vê-đúp ô lờ ét. "
            "Các đường đồng mức hình e-líp mở rộng dần từ tâm đó ra ngoài. "
            "Với miền ràng buộc Rít-gi là hình tròn trơn, e-líp thường tiếp xúc ở điểm nằm ngoài các trục tọa độ. "
            "Ngược lại, miền ràng buộc Lát-xô là hình thoi có các đỉnh nhọn nằm ngay trên trục, nên e-líp va trúng đỉnh một không trước, ép vê-đúp hai bằng đúng không.",
        ),
        (
            "s2_shrink1d",
            39.0,
            77.5,
            "Để thấy rõ cơ chế co trọng số, ta xét bài toán một chiều với hệ số phạt lam-đa bằng một. "
            "Với một đặc trưng mạnh có y bằng ba phẩy không: nghiệm không điều chuẩn là ba, Rít-gi chia cho một cộng lam-đa nên còn một phẩy năm, còn Lát-xô trừ đi lam-đa còn hai phẩy không. "
            "Nhưng với đặc trưng nhiễu yếu có y bằng không phẩy bảy nhỏ hơn lam-đa: Rít-gi vẫn giữ giá trị khác không là không phẩy ba lăm, trong khi toán tử ngưỡng mềm của Lát-xô cắt phăng nó về đúng không.",
        ),
        (
            "s3_losses",
            80.5,
            119.5,
            "Bây giờ ta so sánh ba hàm mất mát phổ biến theo sai số e. "
            "Sai số bình phương trung bình một phần hai e bình phương rất trơn mượt quanh không, nhưng khi gặp điểm ngoại lai có e lớn, giá trị phạt bùng nổ theo bậc hai. "
            "Sai số tuyệt đối trị tuyệt đối e tăng tuyến tính nên rất bền với ngoại lai, nhưng lại bị gãy góc không khả vi tại e bằng không. "
            "Hàm mất mát Hiu-bơ kết hợp cả hai: cong bậc hai mượt mà khi trị tuyệt đối e nhỏ hơn hoặc bằng đên-ta, và tuyến tính ở hai đầu để miễn nhiễm ngoại lai.",
        ),
        (
            "s4_octa",
            122.5,
            156.5,
            "Mở rộng lên không gian ba chiều và p chiều, hình thoi lờ một trở thành khối bát diện đều với sáu đỉnh nhọn, tổng quát là hai p đỉnh nhọn nằm trên các trục tọa độ. "
            "Khi các đặc trưng có tương quan mạnh với nhau, ta dùng I-lát-tíc Nét trộn giữa phạt lờ một và lờ hai để vừa chọn lọc đặc trưng thưa, vừa giữ tính lồi mạnh giúp ổn định nghiệm theo nhóm.",
        ),
        (
            "s5_summary",
            159.5,
            181.5,
            "Tóm tắt bài không sáu gạch không bảy: "
            "Rít-gi lờ hai có nghiệm đóng, co đều mọi trọng số và giúp lồi mạnh; "
            "Lát-xô lờ một dùng ngưỡng mềm để loại bỏ đặc trưng nhiễu về không; "
            "I-lát-tíc Nét kết hợp cả hai ưu điểm; "
            "và hàm mất mát Hiu-bơ là lựa chọn an toàn vừa trơn tại gốc vừa chống ngoại lai.",
        ),
    ],
    "opt-0680-gd-applications.mp4": [
        (
            "s1_eos",
            1.0,
            36.5,
            "Chào bạn! Lý thuyết tối ưu cổ điển cho rằng với bước học cố định ê-ta, hàm mất mát chỉ giảm đơn điệu khi độ sắc nét lam-đa mắc nhỏ hơn hai chia ê-ta. "
            "Tuy nhiên, công trình của Cô-hen và cộng sự tại hội nghị Ai-cờ-lờ-rờ hai nghìn hai mươi mốt chỉ ra hiện tượng Mép Ổn Định trên mạng nơ-ron sâu. "
            "Trong thực tế huấn luyện, độ sắc nét lam-đa mắc tự động tăng vọt lên chạm đúng ngưỡng hai chia ê-ta rồi dao động quanh mép đó. "
            "Mất mát ngắn hạn có thể trồi sụt nhẹ, nhưng xu hướng dài hạn vẫn giảm đều đặn.",
        ),
        (
            "s2_lion",
            39.0,
            78.5,
            "Tiếp theo là bộ tối ưu Lai-ơn, viết tắt của Tiến hóa Động lượng theo Dấu, công bố tại Nơ-ríp hai nghìn hai mươi ba. "
            "Xét véc-tơ cập nhật u gồm không phẩy không một và âm mười, với ê-ta bằng không phẩy một. "
            "Hạ gradient chuẩn dịch chuyển âm không phẩy không không một và dương một phẩy không, tức hai chiều lệch nhau tới một nghìn lần. "
            "Ngược lại, Lai-ơn chỉ lấy dấu sai của u, tạo bước nhảy âm không phẩy một và dương không phẩy một cực kỳ đồng đều theo chuẩn lờ vô cùng, lại tiết kiệm năm mươi phần trăm bộ nhớ so với A-đam đúp.",
        ),
        (
            "s3_schedfree",
            81.5,
            120.5,
            "Xu hướng thứ ba là Tối ưu hóa Không cần Lịch trình của Đơ-pha-di-ô tại Nơ-ríp hai nghìn hai mươi bốn. "
            "Với lịch giảm tốc độ học cô-sin truyền thống, bạn phải đoán trước tổng số bước tê; nếu dừng sớm hơn dự kiến, hiệu năng sẽ kém đi rõ rệt. "
            "Phương pháp Không cần Lịch trình khéo léo nội suy trung bình giữa hai chuỗi cập nhật, giúp mô hình tự động bám sát đường biên tối ưu Pa-rê-tô tại mọi thời điểm dừng mà không cần biết trước tê.",
        ),
        (
            "s4_valley",
            123.5,
            157.5,
            "Về mặt hình học ba chiều, A-rô-ra, Li và Pa-ni-gra-hi năm hai nghìn hai mươi hai đã giải thích cơ chế đằng sau Mép Ổn Định. "
            "Khi chạm ngưỡng hai chia ê-ta, quỹ đạo tham số nảy qua nảy lại giữa hai vách dốc của hẻm núi mất mát. "
            "Chính chuyển động dao động đó tạo ra lực trượt dọc theo đa tạp cực tiểu ở đáy hẻm núi, liên tục làm giảm độ sắc nét và đưa mạng nơ-ron về vùng nghiệm phẳng tổng quát hóa tốt.",
        ),
        (
            "s5_summary",
            160.5,
            182.5,
            "Tóm lại ba xu hướng tối ưu hiện đại từ năm hai nghìn hai mươi mốt đến hai nghìn hai mươi sáu: "
            "Mép Ổn Định cho thấy lam-đa mắc tự neo quanh hai chia ê-ta; "
            "Lai-ơn dùng cập nhật theo dấu động lượng chuẩn lờ vô cùng tiết kiệm bộ nhớ; "
            "và Tối ưu hóa Không cần Lịch trình loại bỏ hoàn toàn việc phải đoán trước tổng số bước huấn luyện.",
        ),
    ],
    "opt-0690-gd-quiz.mp4": [
        (
            "s1_zones",
            1.0,
            36.5,
            "Chào bạn! Trước khi làm bài kiểm tra Chương Sáu, hãy điểm qua bốn cái bẫy trắc nghiệm kinh điển. "
            "Bẫy số một là ba vùng kích thước bước tê trên hàm parabol L-trơn với L bằng một. "
            "Khi tê nhỏ hơn hoặc bằng một trên L, hệ số một trừ tê L không âm nên điểm lặp giảm đơn điệu về một phía. "
            "Khi tê nằm giữa một trên L và hai trên L, quỹ đạo dao động đổi dấu qua lại hai bên nhưng vẫn hội tụ. "
            "Và ngay khi tê lớn hơn hoặc bằng hai trên L, biên độ dao động bật ra ngoài và phân kỳ hoàn toàn.",
        ),
        (
            "s2_worked_quiz",
            39.0,
            78.5,
            "Bẫy số hai là tính nhanh tỷ lệ giảm sai số trên hàm lồi mạnh. "
            "Xét câu hỏi mẫu: hàm ép lồi mạnh với hằng số mờ bằng hai, độ trơn L bằng hai mươi, chạy hạ gradient với bước tê bằng một trên L, tức không phẩy không năm. "
            "Áp dụng công thức hệ số co một trừ mờ nhân tê, ta có một trừ hai nhân không phẩy không năm, chính bằng một trừ mờ chia L, tức không phẩy chín mươi. "
            "Điều này bảo đảm sau mỗi vòng lặp, sai số giảm đi ít nhất mười phần trăm.",
        ),
        (
            "s3_els_sgd",
            81.5,
            120.5,
            "Bẫy số ba và bốn nằm ở tìm kiếm bước chính xác và hạ gradient ngẫu nhiên. "
            "Với tìm kiếm bước chính xác, hai gradient liên tiếp luôn trực giao tạo góc chín mươi độ với nhau, nhưng trên thung lũng hẹp có kap-pa lớn nó vẫn đi dích dắc rất chậm. "
            "Còn hạ gradient ngẫu nhiên ét-gi-đi chỉ tốn chi phí cỡ p mỗi bước. Nếu dùng bước cố định, nó chỉ chui vào một quả cầu nhiễu quanh nghiệm; muốn hội tụ chính xác về ích sao phải giảm bước theo điều kiện Rô-bin Môn-rô.",
        ),
        (
            "s4_3d_rates",
            123.5,
            157.5,
            "Nhìn ba đường cong tốc độ hội tụ đặt cạnh nhau trong không gian ba chiều để không bao giờ nhầm lẫn. "
            "Hàm lồi trơn với hạ gradient thường giảm chậm nhất theo tốc độ một trên ca. "
            "Thuật toán tăng tốc Nét-xte-rốp bẻ cong đường đi xuống nhanh hơn hẳn theo tốc độ một trên ca bình phương. "
            "Và khi có thêm tính chất lồi mạnh mờ, sai số giảm theo cấp số nhân một trừ mờ chia L tất cả mũ ca, hội tụ tuyến tính cực kỳ nhanh.",
        ),
        (
            "s5_summary",
            160.5,
            182.5,
            "Bảng tra nhanh bốn điểm chốt cho bài trắc nghiệm: "
            "phân biệt rạch ròi ba tốc độ một trên ca, một trên ca bình và cấp số nhân một trừ mờ chia L mũ ca; "
            "nhớ hai ngưỡng bước một trên L an toàn và hai trên L phân kỳ; "
            "ét-gi-đi cần tổng tê ca bằng vô cùng và tổng tê ca bình hữu hạn; "
            "và tìm kiếm bước chính xác luôn có hai gradient liên tiếp vuông góc nhau.",
        ),
    ],
    "opt-0695-review-ch00-06.mp4": [
        (
            "s1_bridge1",
            1.0,
            35.5,
            "Chào bạn! Trong bài ôn tập tổng hợp từ Chương Không đến Chương Sáu, ta giải phẫu một bài toán hồi quy Rít-gi duy nhất để nối liền cả bảy chương. "
            "Với ma trận ích là đường chéo một và hai, véc-tơ y bằng hai và năm, hàm mục tiêu là một nửa chuẩn hai ích vê-đúp trừ y bình cộng một nửa chuẩn hai vê-đúp bình. "
            "Ma trận Hét-xi-an hát bằng ích chuyển vị nhân ích cộng ma trận đơn vị, tức đường chéo hai và năm. "
            "Từ Chương Không trị riêng đến Chương Hai nón xác định dương và Chương Ba lồi mạnh, độ cong luôn kẹp giữa hai và năm.",
        ),
        (
            "s2_bridge2",
            38.0,
            76.5,
            "Tiếp tục sang cầu nối Chương Bốn và Chương Năm. "
            "Nhờ tính lồi mạnh toàn cục từ Chương Ba, điều kiện cần bậc nhất ở Chương Bốn là gradient tại vê-đúp sao bằng không trở thành điều kiện đủ cho cực tiểu toàn cục duy nhất. "
            "Giải hệ hai vê-đúp một trừ hai bằng không và năm vê-đúp hai trừ mười bằng không, ta tìm ngay ra nghiệm tối ưu vê-đúp sao có tọa độ một, hai. "
            "Ở Chương Năm, đây chính là một bài toán quy hoạch toàn phương không ràng buộc, đồng thời tương đương ước lượng hậu nghiệm cực đại Gâu-xơ.",
        ),
        (
            "s3_bridge3",
            79.0,
            118.5,
            "Bây giờ ta nối thẳng sang Chương Sáu bằng thuật toán hạ gradient. "
            "Với L bằng năm và mờ bằng hai, chỉ số điều kiện kap-pa chỉ bằng năm chia hai, tức hai phẩy năm. "
            "Ta chọn bước an toàn tê bằng một trên L, tức không phẩy hai. "
            "Hệ số co mỗi bước là một trừ mờ chia L, bằng một trừ hai phần năm, tức không phẩy sáu. "
            "Xuất phát từ gốc không không, chỉ sau đúng mười bốn vòng lặp, không phẩy sáu mũ mười bốn xấp xỉ không phẩy không không không bảy tám, sai số đã giảm hơn một nghìn lần.",
        ),
        (
            "s4_3d_unity",
            121.0,
            155.5,
            "Bức tranh ba chiều này cho thấy toàn bộ các định lý Chương Sáu đều mọc rễ trực tiếp từ nền tảng năm chương đầu. "
            "Chương Không cung cấp đại số tuyến tính và giải tích ma trận; Chương Một chuẩn hóa mô hình; Chương Hai và Ba xây dựng hình học tập lồi và hàm lồi; "
            "Chương Bốn đặt ra điều kiện tối ưu; Chương Năm phân loại các lớp bài toán chuẩn; để rồi Chương Sáu biến tất cả thành thuật toán lặp hội tụ.",
        ),
        (
            "s5_summary",
            158.0,
            180.5,
            "Hãy ghi nhớ bốn cầu nối vàng xuyên suốt bảy chương: "
            "Hét-xi-an xác định dương định nghĩa nón đối xứng dương và hàm lồi bậc hai; "
            "tính lồi biến nghiệm dừng gradient bằng không thành cực tiểu toàn cục; "
            "biến đổi tương đương dựng nên hệ phân cấp các bài toán chuẩn; "
            "và hai hằng số L, mờ quyết định trọn vẹn tốc độ của hạ gradient, động lượng và ét-gi-đi.",
        ),
    ],
    "opt-0699-gd-exercises.mp4": [
        (
            "s1_ex2",
            1.0,
            36.5,
            "Chào bạn! Hãy cùng giải nhanh các bài tập thực hành trọng tâm của Chương Sáu. "
            "Ở bài tập hai, xét hàm ép bằng ích một bình cộng chín ích hai bình, có chỉ số điều kiện kap-pa bằng chín. "
            "Xuất phát từ điểm ba, một với bước tối ưu tê bằng hai chia cho hai cộng mười tám, tức không phẩy một. "
            "Hạ gradient chuẩn đi tới hai phẩy bốn, âm không phẩy tám rồi một phẩy chín hai, không phẩy sáu bốn, co chậm với hệ số không phẩy tám. "
            "Trong khi đó, phương pháp Quả Cầu Nặng với bê-ta bằng không phẩy hai lăm triệt tiêu dao động và co nhanh gấp bội với hệ số không phẩy năm.",
        ),
        (
            "s2_semilogy",
            39.0,
            78.5,
            "Một thói quen vàng khi lập trình tối ưu là vẽ đồ thị sai số ép trừ ép sao theo thang lô-ga-rít cơ số mười trên trục tung. "
            "Trên thang đo này, bất kỳ thuật toán nào hội tụ tuyến tính theo cấp số nhân đều hiện ra thành một đường thẳng tắp. "
            "Với kap-pa bằng một trăm, hạ gradient thường cần khoảng năm mươi tám bước để giảm sai số đi mười lần, tức năm trăm tám mươi bước để đạt mười mũ trừ mười. "
            "Còn Quả Cầu Nặng chỉ mất đúng sáu bước cho mỗi bậc mười, nhanh gấp mười lần.",
        ),
        (
            "s3_cd_lasso",
            81.5,
            120.5,
            "Chuyển sang bài tập năm về hạ tọa độ và bài tập bốn về Lát-xô. "
            "Để cực tiểu luân phiên theo từng trục, ta cập nhật ích một sao bằng ba trừ ích hai chia hai, rồi ích hai sao bằng bốn trừ ích một chia bốn. "
            "Bắt đầu từ không không, quỹ đạo bậc thang đi qua một phẩy năm không, rồi một phẩy năm không phẩy sáu hai lăm, tiến dần về nghiệm đúng tám phần bảy và năm phần bảy. "
            "Còn với toán tử ngưỡng mềm Lát-xô ở mức phạt một trên véc-tơ hai, âm một và không phẩy năm, chỉ một bước cho ngay kết quả một, không, không.",
        ),
        (
            "s4_ex1_3d",
            123.5,
            157.5,
            "Ở bài tập một trong không gian ba chiều với ma trận quy bằng đường chéo một, bốn và mười, bước tối ưu là hai chia cho một cộng mười, bằng hai phần mười một. "
            "Từ điểm xuất phát một, một, một, sau bước đầu tiên ta tới chín phần mười một, ba phần mười một và âm chín phần mười một. "
            "Sang bước thứ hai thành tám mươi mốt phần một trăm hai mươi mốt, chín phần một trăm hai mươi mốt và dương tám mươi mốt phần một trăm hai mươi mốt. "
            "Hệ số co bằng chín phần mười một nên cần khoảng bảy mươi hai vòng lặp để chuẩn nghiệm nhỏ hơn mười mũ trừ sáu.",
        ),
        (
            "s5_summary",
            160.5,
            182.5,
            "Tóm lại bảng chọn thuật toán Chương Sáu: "
            "dùng hạ gradient chuẩn khi bài toán trơn và kap-pa nhỏ; "
            "chuyển sang Quả Cầu Nặng hoặc Nét-xte-rốp khi kap-pa lớn để rút từ kap-pa xuống căn kap-pa; "
            "và chọn hạ gradient gần kề cho Lát-xô hoặc hạ tọa độ cho bài toán rất nhiều chiều.",
        ),
    ],
}
