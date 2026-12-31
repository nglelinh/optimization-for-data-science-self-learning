"""Vietnamese narration scripts for Chapter 05 Part 2 (05-03 through 05-10) using VieNeu-TTS."""

# Each key maps an MP4 filename to a list of (sid, start_sec, max_end_sec, spoken_text).
# All math symbols and acronyms are written naturally in spoken Vietnamese.

VO_SCRIPTS = {
    "opt-0503-qcqp.mp4": [
        (
            "s1_tangency",
            1.2,
            41.0,
            "Chào bạn! Trong bài học quy hoạch toàn phương có ràng buộc bậc hai, gọi tắt là Q C Q P, "
            "hãy xét bài toán chiếu điểm a có tọa độ ba, bốn lên đĩa tròn tâm gốc bán kính bằng hai, "
            "tức là cực tiểu hóa chuẩn lờ hai bình phương của x trừ ba bốn, với điều kiện x một bình cộng x hai bình nhỏ hơn hoặc bằng bốn. "
            "Vì độ dài của a bằng năm lớn hơn hai, điểm tự do nằm ngoài miền khả thi. "
            "Khi ta phồng dần đường đồng mức tròn tâm ba bốn lên, tại bán kính r bằng ba, đường tròn vừa chạm tiếp xúc đĩa tại x sao bằng một phẩy hai, một phẩy sáu, cho giá trị tối ưu f không sao bằng chín."
        ),
        (
            "s2_kkt",
            44.2,
            82.5,
            "Bây giờ ta kiểm chứng điều kiện K K T dọc theo biên đường tròn. "
            "Véc-tơ đỏ là gradient của f không bằng hai lần x trừ a, luôn hướng ra khỏi tâm a. "
            "Véc-tơ xanh là gradient của g một bằng hai x, đóng vai trò pháp tuyến hướng ra ngoài hình tròn. "
            "Khi điểm x trượt quanh biên, chỉ tại đúng điểm tối ưu một phẩy hai, một phẩy sáu, "
            "hai véc-tơ này mới ngược hướng hoàn toàn với hệ số cô-sin bằng âm một, "
            "tức là gradient f không cộng một phẩy năm lần gradient g một bằng không, khớp hệ số lambda sao bằng một phẩy năm."
        ),
        (
            "s3_ellipsoids",
            85.2,
            121.5,
            "Mở rộng ra bài toán Q C Q P lồi tổng quát, mỗi ràng buộc bậc hai một phần hai x chuyển vị P y x cộng q y chuyển vị x cộng r y nhỏ hơn hoặc bằng không, "
            "với ma trận P y nửa xác định dương, đều mô tả một hình elip lồi. "
            "Khi có nhiều ràng buộc cùng lúc, miền khả thi chính là phần giao của các hình elip đó. "
            "Nhờ tính chất bảo toàn tập lồi, phần giao này luôn luôn lồi, giúp Q C Q P bao hàm chặt chẽ cả quy hoạch tuyến tính và quy hoạch bậc hai."
        ),
        (
            "s4_3d_cut",
            124.8,
            161.5,
            "Nhìn trong không gian ba chiều, hàm mục tiêu f không là một mặt parabol lồi có đáy nằm tại ba, bốn, không. "
            "Ràng buộc đĩa tròn kéo thẳng đứng lên thành một hình trụ tròn bán kính hai. "
            "Khi hình trụ cắt xuyên qua mặt parabol, giao tuyến màu xanh lam hiện ra trên thành trụ, "
            "và điểm thấp nhất trên đường cong cắt đó chính là nghiệm tối ưu một phẩy hai, một phẩy sáu với độ cao f không sao bằng chín."
        ),
        (
            "s5_summary",
            164.6,
            184.5,
            "Tóm lại cho bài không năm gạch không ba: "
            "một bài Q C Q P lồi khi P không và mọi ma trận P y đều nửa xác định dương. "
            "Nghiệm tại biên thỏa mãn phương trình K K T cân bằng hai gradient. "
            "Và thông qua phân rã Cholesky, mọi Q C Q P lồi đều nằm gọn trong lớp quy hoạch nón bậc hai."
        ),
    ],

    "opt-0504-socp.mp4": [
        (
            "s1_cone3d",
            1.2,
            38.5,
            "Chào bạn! Hôm nay ta khám phá quy hoạch nón bậc hai, viết tắt là S O C P. "
            "Hình ảnh trung tâm là nón Lo-ren, hay còn gọi là nón kem trong không gian ba chiều: "
            "tập các điểm x một, x hai, t sao cho căn bậc hai của x một bình cộng x hai bình nhỏ hơn hoặc bằng t. "
            "Đỉnh nón nhọn tại gốc tọa độ và miệng nón mở rộng dần theo chiều cao t không âm. "
            "Đây là một nón lồi, đóng, nhọn và tự đối ngẫu. Khi chuẩn lờ hai của u vượt quá t, điểm lập tức chuyển đỏ vì vi phạm biên nón."
        ),
        (
            "s2_algebra",
            41.0,
            81.5,
            "Làm sao đưa ràng buộc bậc hai x bình nhỏ hơn hoặc bằng t về đúng dạng nón chuẩn? "
            "Bí quyết nằm ở hằng đẳng thức bốn t bằng t cộng một tất cả bình trừ t trừ một tất cả bình. "
            "Nhờ đó, x bình nhỏ hơn hoặc bằng t tương đương chuẩn lờ hai của cặp hai x, t trừ một nhỏ hơn hoặc bằng t cộng một. "
            "Thử tại t bằng bốn: khi x bằng hai, căn của bốn bình cộng ba bình bằng năm, khớp đúng bốn cộng một. "
            "Còn khi x bằng ba, căn bốn mươi lăm xấp xỉ sáu phẩy bảy một lớn hơn năm, vi phạm ngay."
        ),
        (
            "s3_robust_lp",
            83.8,
            121.0,
            "Ứng dụng kinh điển của S O C P là tối ưu bền vững khi dữ liệu có nhiễu hình elip: a bằng a ngang cộng P u, với chuẩn của u nhỏ hơn hoặc bằng một. "
            "Để bất đẳng thức a chuyển vị x nhỏ hơn hoặc bằng b đúng với mọi nhiễu, ta chỉ cần khống chế trường hợp xấu nhất. "
            "Và giá trị lớn nhất của tích vô hướng khi u quay tròn chính bằng a ngang chuyển vị x cộng chuẩn lờ hai của P chuyển vị x. "
            "Vô số ràng buộc nhiễu đã được nén gọn thành đúng một ràng buộc nón S O C P duy nhất."
        ),
        (
            "s4_morph",
            123.6,
            159.5,
            "Về mặt hình học, mọi bài toán Q C Q P lồi với ma trận P y xác định dương đều biến đổi trực tiếp thành S O C P. "
            "Bằng cách phân tích trị riêng P y bằng Q y nhân lam-đa bình nhân Q y chuyển vị rồi hoàn thiện bình phương, "
            "ta đang thực chất xoay các trục tọa độ và co giãn các bán trục elip nghiêng thành một đĩa tròn chuẩn tâm gốc. "
            "Nhờ vậy, ta có chuỗi bao hàm nghiêm ngặt từ quy hoạch tuyến tính, bậc hai, Q C Q P tới S O C P."
        ),
        (
            "s5_summary",
            162.2,
            182.2,
            "Ghi nhớ ba điểm vàng của S O C P: "
            "dạng chuẩn cực tiểu hóa f chuyển vị x với các ràng buộc chuẩn của A y x cộng b y nhỏ hơn hoặc bằng c y chuyển vị x cộng d y; "
            "phép biến đổi vàng u bình nhỏ hơn hoặc bằng v nhân w sang chuẩn của hai u, v trừ w nhỏ hơn hoặc bằng v cộng w; "
            "và tính tự đối ngẫu giúp các bộ giải như Cla-ra-bel giải cực nhanh."
        ),
    ],

    "opt-0505-sdp.mp4": [
        (
            "s1_psd_cone",
            1.2,
            38.5,
            "Chào bạn! Bước sang quy hoạch nửa xác định S D P, biến số của ta không còn là véc-tơ mà là ma trận đối xứng X nửa xác định dương. "
            "Với ma trận hai nhân hai gồm các phần tử a, b, b, c, điều kiện nửa xác định dương tương đương a không âm, c không âm và định thức a c trừ b bình không âm. "
            "Trong không gian ba chiều, đây là nón ma trận S cộng hai: vừa có mặt biên cong trơn nơi định thức bằng không ứng với ma trận hạng một, vừa có các gờ nhọn đặc trưng."
        ),
        (
            "s2_eig_example",
            41.0,
            83.5,
            "Xét ví dụ cực tiểu hóa trị riêng lớn nhất của ma trận A phụ thuộc x có dạng một cộng x, hai ở hàng một, và hai, ba trừ x ở hàng hai. "
            "Ta chuyển bài toán thành bất đẳng thức ma trận tuyến tính t nhân I trừ A của x nửa xác định dương. "
            "Theo tiêu chuẩn Sin-vét-xtơ, điều kiện này cho ra t trừ hai bình phương trừ x trừ một bình phương lớn hơn hoặc bằng bốn. "
            "Khi quét biến x, trị riêng lớn nhất hạ dần và chạm đáy duy nhất tại x sao bằng một, cho giá trị tối ưu t sao bằng bốn."
        ),
        (
            "s3_schur",
            85.8,
            124.5,
            "Tại sao S D P lại chứa trọn vẹn S O C P? Câu trả lời nằm ở bổ đề bù Sua. "
            "Ràng buộc nón chuẩn lờ hai của u nhỏ hơn hoặc bằng t tương đương hoàn toàn với ma trận khối ba nhân ba M gồm t I, u, u chuyển vị và t phải nửa xác định dương. "
            "Ba trị riêng của ma trận khối này chính là t, t cộng chuẩn u, và t trừ chuẩn u. "
            "Do đó, mọi trị riêng không âm khi và chỉ khi t trừ chuẩn u lớn hơn hoặc bằng không, tức u nằm gọn trong đĩa bán kính t."
        ),
        (
            "s4_relaxation",
            127.0,
            162.5,
            "Một sức mạnh đột phá khác của S D P là nới lỏng các bài toán tổ hợp khó như Max-Cut. "
            "Với biến rời rạc x y thuộc tập trừ một và cộng một, ta đặt ma trận X bằng x nhân x chuyển vị với đường chéo bằng một, X nửa xác định dương và hạng của X bằng một. "
            "Chỉ cần bỏ duy nhất ràng buộc phi lồi hạng bằng một, ta thu được ngay một bài S D P lồi hoàn toàn trên tập Spectrahedron mượt mà, "
            "nền tảng của thuật toán Gô-man Uyn-liêm-xơn nổi tiếng."
        ),
        (
            "s5_summary",
            165.0,
            185.0,
            "Tổng kết bài không năm gạch không năm: "
            "S D P tối ưu hàm vết tuyến tính của C X với ràng buộc vết A y X bằng b y và X nửa xác định dương, hoặc dạng bất đẳng thức ma trận tuyến tính L M I. "
            "Đây là đỉnh cao của chuỗi bao hàm từ quy hoạch tuyến tính, bậc hai, S O C P tới S D P, với bộ công cụ chủ lực là bù Sua và nới lỏng hạng một."
        ),
    ],

    "opt-0506-conic-programming.mp4": [
        (
            "s1_dictionary",
            1.2,
            41.5,
            "Chào bạn! Nếu các chương trước tách riêng quy hoạch tuyến tính, S O C P và S D P, thì quy hoạch nón C P hợp nhất tất cả dưới một ngôn ngữ máy duy nhất: "
            "cực tiểu hóa c chuyển vị x với điều kiện G x cộng s bằng h và véc-tơ bù s thuộc nón K. "
            "Chỉ cần thay đổi đúng một ký hiệu nón K: chọn góc phần tư không âm ta được L P; chọn nón bậc hai ta được S O C P; chọn nón ma trận ta được S D P; "
            "và chọn nón mũ K exp, ta xử lý luôn cả hồi quy logistic lẫn entropy."
        ),
        (
            "s2_mixed_example",
            44.2,
            83.5,
            "Hãy xem ví dụ bài toán hỗn hợp: cực tiểu hóa trừ x một trừ x hai với điều kiện x một, x hai không âm và chuẩn lờ hai của x nhỏ hơn hoặc bằng hai. "
            "Trên mặt phẳng, miền khả thi chính là một phần tư đĩa tròn nằm ở góc phần tư thứ nhất với bán kính bằng hai. "
            "Khi ta quét đường mức tuyến tính trừ x một trừ x hai tiến dần ra ngoài, "
            "đường thẳng chạm tiếp xúc cung tròn tại đúng điểm tối ưu x sao bằng căn hai, căn hai, đạt giá trị f sao bằng trừ hai căn hai, xấp xỉ âm hai phẩy tám ba."
        ),
        (
            "s3_cartesian",
            86.0,
            125.0,
            "Bây giờ ta đóng gói toàn bộ ví dụ này vào tích Đề-các hai nón K bằng R cộng bình phương nhân Q ba. "
            "Hai thành phần đầu của véc-tơ bù s một, s hai chính là x một, x hai nằm trong góc phần tư không âm. "
            "Ba thành phần sau s ba, s bốn, s năm bằng hai, x một, x hai nằm trong nón bậc hai Q ba vì căn của s bốn bình cộng s năm bình nhỏ hơn hoặc bằng s ba. "
            "Tại nghiệm tối ưu, cả năm thanh giá trị khớp đẹp với chuẩn vừa chạm đúng hai."
        ),
        (
            "s4_duality",
            127.4,
            163.5,
            "Nhờ cấu trúc nón đối xứng, mọi bài toán gốc trên nón K đều có một bài toán đối ngẫu tương ứng trên nón đối ngẫu K sao. "
            "Khi các bộ giải điểm trong hiện đại như Cla-ra-bel, S C S hay MO-SEK chạy, chúng đồng thời thu hẹp khoảng cách giữa giá trị mục tiêu gốc và đối ngẫu. "
            "Ngay khi khe hở đối ngẫu s chuyển vị z tiến về không, bộ giải chính thức chứng nhận ta đã tìm được nghiệm tối ưu toàn cục, tức âm hai phẩy tám ba."
        ),
        (
            "s5_summary",
            166.0,
            186.0,
            "Tóm tắt bài không năm gạch không sáu: "
            "quy hoạch nón là ngôn ngữ trung gian mà mọi bộ giải tối ưu lồi hiện đại sử dụng. "
            "Bằng cách ghép tích Đề-các giữa góc phần tư dương, nón bậc hai, nón nửa xác định và nón mũ, "
            "chỉ một kiến trúc thuật toán đối ngẫu nón duy nhất đã đủ sức giải quyết hầu hết mọi mô hình khoa học dữ liệu."
        ),
    ],

    "opt-0507-dcp-cvxpy.mp4": [
        (
            "s1_dcp_tree",
            1.2,
            40.0,
            "Chào bạn! Khi dùng thư viện C V X P Y, vì sao biểu thức căn của x bình cộng bốn dù hoàn toàn lồi nhưng vẫn bị báo lỗi D C P Error? "
            "Hãy nhìn vào cây biểu thức: x là afin, x bình cộng bốn là hàm lồi, rồi hàm căn bậc hai lại là hàm lõm tăng. "
            "Phép hợp lõm của lồi vi phạm quy tắc D C P nên C V X P Y lập tức từ chối. "
            "Cách sửa rất gọn: viết lại thành chuẩn lờ hai của véc-tơ x, hai. Khi đó cây trở thành lồi của afin, hoàn toàn hợp lệ và biên dịch thành đúng một nón S O C P."
        ),
        (
            "s2_slice",
            42.5,
            82.0,
            "Về giải tích, đạo hàm bậc hai của căn x bình cộng bốn luôn dương với mọi x nên hàm lồi chặt và đạt cực tiểu duy nhất bằng hai tại x sao bằng không. "
            "Còn về hình học nón, bất đẳng thức căn x bình cộng hai bình nhỏ hơn hoặc bằng t thực chất là một lát cắt phẳng đi qua nón bậc hai Q ba tại chiều thứ ba bằng hai. "
            "Khi điểm trượt dọc theo đường cong hyperbol này, tiếp tuyến luôn nằm dưới đồ thị và đáy lồi hiện ra ngay tại x bằng không."
        ),
        (
            "s3_lasso",
            84.5,
            129.5,
            "Sang thực hành với mô hình hồi quy thưa Lát-xô, giả sử véc-tơ thật chỉ có bốn thành phần khác không trong bốn mươi chiều. "
            "Khi hệ số phạt lam-đa bằng không, tức bình phương tối thiểu thông thường, nhiễu lập tức tràn vào các tọa độ lẽ ra phải bằng không. "
            "Khi tăng dần lam-đa lên không phẩy hai mươi, chuẩn lờ một tạo hiệu ứng co rút ngưỡng mềm, ép sạch các thành phần nhiễu về không và khôi phục chính xác cấu trúc thưa ban đầu. "
            "Nếu tăng lam-đa quá cao tới không phẩy năm lăm, mô hình sẽ co rút quá mức làm lệch cả các hệ số thật."
        ),
        (
            "s4_svm",
            132.2,
            169.0,
            "Tiếp theo là máy véc-tơ hỗ trợ S V M biên cứng trên hai cụm điểm tách biệt tuyến tính. "
            "Bài toán cực tiểu hóa một phần hai chuẩn lờ hai bình phương của w tương đương với việc tối đa hóa bề rộng lề hai chia chuẩn w giữa hai đường biên song song. "
            "Khi ta xoay góc siêu phẳng phân cách đến góc bốn mươi lăm độ, lề được mở rộng cực đại, "
            "và những điểm chạm đúng hai đường biên đứt nét chính là các Support Vectors quyết định toàn bộ nghiệm."
        ),
        (
            "s5_summary",
            171.2,
            179.8,
            "Nhớ ba nguyên tắc D C P: ưu tiên lồi của afin, sửa căn bậc hai bằng chuẩn lờ hai, và lưu ý D C P là điều kiện đủ để lồi chứ không phải điều kiện cần."
        ),
    ],

    "opt-0508-canonical-applications.mp4": [
        (
            "s1_clarabel",
            1.2,
            42.5,
            "Chào bạn! Trong bài ứng dụng hiện đại, hãy gặp Cla-ra-bel, bộ giải mặc định mới của C V X P Y từ năm hai nghìn không trăm hai mươi bốn. "
            "Thay vì tách riêng bài toán bậc hai và bài toán nón, Cla-ra-bel giải trực tiếp hàm mục tiêu toàn phương trên tích Đề-các đa nón gồm góc phần tư dương, "
            "nón bậc hai, nón nửa xác định, nón mũ và nón lũy thừa. "
            "Nhờ kỹ thuật nhúng tự đối ngẫu đồng nhất, sai số hội tụ giảm theo cấp số nhân từ mười mũ không phẩy năm xuống dưới mười mũ trừ tám chỉ sau khoảng mười bốn bước lặp."
        ),
        (
            "s2_dro",
            44.7,
            86.0,
            "Ứng dụng thứ hai là tối ưu hóa danh mục đầu tư hiện đại. "
            "Từ đường biên hiệu quả Markowitz cổ điển, các hệ thống thực tế như cvxportfolio bổ sung thêm phí giao dịch chuẩn lờ một và tác động thị trường bậc ba phần hai, tạo ra vùng không giao dịch quanh danh mục hiện tại. "
            "Đặc biệt, với tối ưu bền vững theo phân phối Vát-xơ-xtain bán kính ép-xi-lon, ta tạo được một vòng bảo vệ chống lại sự dịch chuyển phân phối tương lai, giúp danh mục an toàn hơn khi thị trường biến động."
        ),
        (
            "s3_relu_sdp",
            88.7,
            130.5,
            "Trong an toàn trí tuệ nhân tạo, làm sao chứng minh mạng nơ-ron không bị đánh lừa bởi nhiễu đối nghịch? "
            "Xét hàm kích hoạt Re-lu y bằng max của không và z trên đoạn từ trừ một đến hai. "
            "Miền nới lỏng tam giác tuyến tính truyền thống quá lỏng lẻo, cho độ bền vững trên dữ liệu MNIST gần như bằng không phần trăm. "
            "Bằng cách mã hóa đẳng thức y nhân y trừ z bằng không vào ma trận Gram ba nhân ba nửa xác định dương, nới lỏng S D P ôm sát đồ thị Re-lu và đẩy độ bền vững được chứng nhận lên tới tám mươi hai phần trăm."
        ),
        (
            "s4_lista",
            133.2,
            171.0,
            "Cuối cùng là cầu nối giữa tối ưu hóa lồi và học sâu mang tên Algorithm Unrolling, tiêu biểu là mạng L I S T A. "
            "Thuật toán I S T A cổ điển cần hàng chục vòng lặp co rút ngưỡng mềm để giải bài toán Lát-xô, nên đường sai số màu đỏ giảm khá chậm. "
            "Bằng cách mở cuộn sáu bước lặp thành sáu tầng mạng nơ-ron có trọng số học được từ dữ liệu, mạng L I S T A đường màu xanh đạt sai số cực thấp chỉ sau đúng sáu tầng suy luận."
        ),
        (
            "s5_summary",
            173.2,
            184.0,
            "Tóm lại: quy hoạch nón hiện đại kết nối liền mạch từ bộ giải Cla-ra-bel, tài chính bền vững Vát-xơ-xtain, xác minh mạng Re-lu bằng S D P tới mở cuộn thuật toán L I S T A."
        ),
    ],

    "opt-0509-canonical-quiz.mp4": [
        (
            "s1_hierarchy",
            1.2,
            47.5,
            "Chào bạn! Hôm nay ta cùng luyện phản xạ nhận diện nhanh các lớp bài toán chuẩn qua hệ thống vòng tròn lồng nhau: "
            "từ trong ra ngoài là quy hoạch tuyến tính L P, đến quy hoạch bậc hai lồi Q P, rồi Q C Q P, nón bậc hai S O C P, quy hoạch nửa xác định S D P và bao trùm ngoài cùng là quy hoạch nón C P. "
            "Mỗi lớp đứng trong đều là trường hợp riêng của lớp đứng ngoài, nên nguyên tắc vàng là luôn chọn lớp hẹp nhất phù hợp để giải nhanh và chính xác nhất."
        ),
        (
            "s2_prob_a",
            49.5,
            91.0,
            "Thử thách đầu tiên, bài A: cực tiểu hóa chuẩn lờ vô cùng của A x trừ b. "
            "Thoạt nhìn dấu chuẩn vô cùng hay giá trị tuyệt đối dễ khiến ta tưởng đây là bài toán phi tuyến phức tạp. "
            "Nhưng bằng phép biến đổi epigraph đặt biến phụ t kẹp giữa trừ t và cộng t cho từng phần dư r y, "
            "toàn bộ bài toán chỉ còn hàm mục tiêu t và các bất đẳng thức tuyến tính. Do đó đáp án chính xác là quy hoạch tuyến tính L P!"
        ),
        (
            "s3_prob_b",
            93.0,
            136.5,
            "Bài B: cực tiểu hóa x một bình cộng x hai bình với điều kiện x một cộng x hai bằng một. "
            "Ở đây, hàm mục tiêu là dạng toàn phương lồi ứng với ma trận đơn vị xác định dương, còn ràng buộc là một đường thẳng afin tuyến tính. "
            "Khi trượt điểm trên đường thẳng này, vòng tròn đồng mức nhỏ nhất tiếp xúc đường thẳng tại điểm chính giữa không phẩy năm, không phẩy năm với giá trị tối ưu không phẩy năm. "
            "Đây là mẫu mực của quy hoạch bậc hai lồi Q P!"
        ),
        (
            "s4_prob_c",
            138.8,
            172.5,
            "Bài C là một cái bẫy kinh điển: cực tiểu hóa x một cộng x hai trên nửa đĩa phải x một bình cộng x hai bình nhỏ hơn hoặc bằng một và x một không âm. "
            "Mục tiêu hoàn toàn tuyến tính, nhưng đừng vội chọn L P hay Q P vì biên của miền khả thi là một cung tròn cong! "
            "Khi quét đường mức xuống đỉnh dưới không, trừ một, ràng buộc bậc hai bắt buộc ta phải xếp bài toán này vào lớp Q C Q P hoặc S O C P."
        ),
        (
            "s5_summary",
            174.4,
            183.5,
            "Nhớ quy tắc ba bước: phẳng và tuyến tính là L P; mục tiêu bậc hai trên đa diện là Q P; biên cong hay chuẩn lờ hai là Q C Q P hoặc S O C P; còn biến ma trận là S D P."
        ),
    ],

    "opt-0510-canonical-exercises.mp4": [
        (
            "s1_diet_lp",
            1.2,
            45.0,
            "Chào bạn! Hãy cùng giải bốn bài tập thực hành kinh điển của chương năm. "
            "Bài một là bài toán khẩu phần ăn quy hoạch tuyến tính: cực tiểu hóa chi phí hai x một cộng ba x hai với hai ràng buộc dinh dưỡng hai x một cộng x hai lớn hơn hoặc bằng mười, và x một cộng ba x hai lớn hơn hoặc bằng mười hai. "
            "Miền khả thi là đa giác không bị chặn ở góc phần tư thứ nhất. Khi hạ dần đường mức chi phí từ ba mươi tư xuống, đường thẳng chạm đỉnh giao điểm của hai ràng buộc tại ba phẩy sáu, hai phẩy tám, cho chi phí tối thiểu mười lăm phẩy sáu đô la."
        ),
        (
            "s2_markowitz",
            47.2,
            89.5,
            "Bài hai là danh mục Markowitz hai tài sản có lợi suất kỳ vọng mười hai phần trăm và mười phần trăm, cùng ma trận hiệp phương sai với độ lệch chuẩn lần lượt hai mươi và ba mươi phần trăm. "
            "Khi quét tỷ trọng x một từ không lên một, ở mức chia đều năm mươi phần trăm, rủi ro xích-ma là mười chín phẩy bốn phần trăm. "
            "Tiếp tục tìm điểm cực tiểu hóa phương sai, ta đạt đáy rủi ro mười bảy phẩy tám phần trăm tại x một sao xấp xỉ không phẩy bảy hai bảy. Nhánh phía trên điểm này chính là đường biên hiệu quả."
        ),
        (
            "s3_robust_ls",
            91.7,
            132.0,
            "Bài ba so sánh hồi quy Ridge dạng Q P và bình phương tối thiểu bền vững dạng S O C P, với hàm mục tiêu chuẩn lờ hai của A x trừ b cộng không phẩy một nhân chuẩn lờ hai của x. "
            "Từ nghiệm bình phương tối thiểu thông thường một phẩy ba sáu không, một phẩy không bốn không, thành phần phạt chuẩn bậc hai của S O C P kéo nghiệm co rút mạnh hơn một chút so với Ridge, "
            "hội tụ về nghiệm bền vững một phẩy ba hai sáu, không phẩy chín tám ba với giá trị tối ưu xấp xỉ không phẩy bảy bốn ba."
        ),
        (
            "s4_mat_comp",
            134.2,
            173.0,
            "Bài bốn là hoàn thiện ma trận đối xứng ba nhân ba khuyết hai phần tử x một ba và x ba ba sao cho vết của X nhỏ nhất và X nửa xác định dương. "
            "Điều kiện định thức của X không âm dẫn đến bất đẳng thức mười sáu x ba ba lớn hơn hoặc bằng năm x một ba bình trừ bốn x một ba cộng bốn. "
            "Quét theo parabol biên, ta tìm được cực tiểu tại x một ba sao bằng không phẩy bốn, suy ra x ba ba sao bằng không phẩy hai và vết tối ưu bằng chín phẩy hai, nằm đúng trên biên nón."
        ),
        (
            "s5_summary",
            175.0,
            184.0,
            "Chốt lại bốn đáp án chuẩn: khẩu phần mười lăm phẩy sáu đô; Markowitz rủi ro tối thiểu mười bảy phẩy tám phần trăm; S O C P bền vững không phẩy bảy bốn ba; và vết ma trận chín phẩy hai."
        ),
    ],
}
