"""Vietnamese narration scripts for 6 Chapter 04 Part 1 reels (VieNeu-TTS)."""

# Mapping: MP4 filename -> list of (sid, start_sec, max_end_sec, spoken_text)
# All math symbols are spelled out as natural spoken Vietnamese.

VO_SCRIPTS = {
    "first-order-optimality_vi.mp4": [
        (
            "s1_hook_example",
            0.7,
            37.0,
            "Mình bắt đầu với bài toán quen thuộc: cực tiểu một hàm lồi f trên một tập lồi C. "
            "Không có ràng buộc thì đơn giản, chỉ cần gradient bằng không. "
            "Ví dụ một trong bài, giải gradient bằng không ra ngay gốc tọa độ không không, và vì hàm lồi nên thế là xong. "
            "Giờ thêm ràng buộc nhé. Hàm là bình phương khoảng cách tới điểm p bằng một và một phẩy năm, còn C là tam giác. "
            "Tâm p nằm ngoài tam giác, nên nghiệm là điểm x sao không phẩy hai lăm, không phẩy bảy lăm, "
            "chỗ đường mức vàng vừa chạm vào C. Nhưng ở đó gradient đâu có bằng không.",
        ),
        (
            "s2_foc_geometry",
            38.5,
            75.0,
            "Vậy điều kiện đúng là gì? Gradient tại x sao nhân với y trừ x sao phải không âm, với mọi y trong C. "
            "Nói nôm na: đứng ở x sao, đi theo bất kỳ hướng nào mà vẫn ở trong C, thì hàm không giảm được. "
            "Nhìn hình thì C nằm gọn trong một nửa mặt phẳng, và trừ gradient chĩa thẳng ra ngoài, nằm trong nón pháp tuyến. "
            "Nếu x sao nằm hẳn bên trong C, hướng nào cũng đi được, nên gradient buộc phải bằng không. "
            "Ta lại về trường hợp không ràng buộc.",
        ),
        (
            "s3_check_pg",
            76.5,
            121.0,
            "Kiểm tra bằng số nhé. Vì biểu thức tuyến tính theo y, chỉ cần thử ba đỉnh của tam giác. "
            "Điểm A ở bên trong mà gradient khác không, hỏng. "
            "Điểm B nằm trên cạnh, nhưng đi về đỉnh không một thì giá trị âm không phẩy năm, nghĩa là trượt dọc cạnh vẫn giảm được. "
            "Chỉ x sao cho giá trị nhỏ nhất bằng không. "
            "Chạy gradient chiếu thì đại lượng này tăng dần về không, và các điểm dồn về x sao sau khoảng mười bảy bước. "
            "Đổi p sang hai và âm một, nghiệm nằm ở đỉnh một không. "
            "Tại đỉnh, nón pháp tuyến rộng hẳn ra thành cả vùng vàng, và trừ gradient nằm trong đó.",
        ),
        (
            "s4_nonconvex",
            124.5,
            152.0,
            "Còn nếu hàm không lồi thì sao? "
            "Ví dụ hai trong bài có tới chín điểm có gradient bằng không, nhưng chỉ bốn điểm xanh là cực tiểu. "
            "Gốc tọa độ là cực đại, bốn điểm hồng là điểm yên ngựa. "
            "Một biến còn gọn hơn: x mũ ba có đạo hàm bằng không tại không, mà đâu phải cực tiểu. "
            "Chính tính lồi biến điều kiện cần thành điều kiện đủ.",
        ),
        (
            "s5_summary",
            153.3,
            169.0,
            "Ghi nhớ nhé: không ràng buộc thì gradient bằng không. "
            "Có tập lồi C thì gradient nhân với y trừ x sao không âm với mọi y, tức trừ gradient chĩa ra ngoài C. "
            "Không lồi thì đây chỉ là điều kiện cần.",
        ),
    ],
    "opt-0400-convex-opt-basics.mp4": [
        (
            "s1_contours_proj",
            1.0,
            39.2,
            "Chào bạn! Bước vào chương bốn, ta cùng nhìn kiến trúc tổng thể của một bài toán tối ưu hóa lồi. "
            "Xét ví dụ kinh điển: cực tiểu hàm f là bình phương khoảng cách tới điểm ba hai, "
            "trên tam giác khả thi x một cộng x hai nhỏ hơn hoặc bằng ba và hai biến không âm. "
            "Nghiệm tự do ba hai có tổng bằng năm, vượt ra ngoài tam giác nên không hợp lệ. "
            "Khi các đường đồng mức tròn phình to dần từ tâm ba hai, đường tròn đầu tiên chạm vào tam giác "
            "chính tại điểm x sao có tọa độ hai một, với giá trị tối ưu bằng hai.",
        ),
        (
            "s2_active_edge",
            41.0,
            83.3,
            "Bây giờ ta trượt dọc theo cạnh tích cực x một cộng x hai bằng ba để kiểm chứng bằng đại số. "
            "Thay x hai bằng ba trừ x một vào hàm mục tiêu, bài toán hai biến lập tức rút gọn thành hàm một biến phi của x một "
            "bằng hai x một bình trừ tám x một cộng mười. "
            "Quan sát thanh đo chiều cao bên phải: khi x một chạy dọc cạnh, giá trị phi giảm dần rồi chạm đáy duy nhất "
            "khi đạo hàm bốn x một trừ tám bằng không, tức x một sao bằng hai, x hai sao bằng một, và f sao bằng hai.",
        ),
        (
            "s3_vi_condition",
            85.0,
            124.6,
            "Tại nghiệm x sao bằng hai một, vector gradient là âm hai, âm hai, khác hẳn không. "
            "Vậy điều kiện gì chứng nhận x sao là tối ưu? "
            "Đó là bất đẳng thức biến phân bậc nhất: tích vô hướng giữa gradient tại x sao và hướng di chuyển y trừ x sao "
            "luôn lớn hơn hoặc bằng không với mọi điểm khả thi y trong tam giác. "
            "Khi ta quét điểm y đi khắp miền khả thi, góc giữa hai mũi tên luôn nhỏ hơn hoặc bằng chín mươi độ, "
            "tức không còn bất kỳ hướng hợp lệ nào làm hàm giảm thêm được nữa.",
        ),
        (
            "s4_3d_pillars",
            126.5,
            162.0,
            "Nhìn trong không gian ba chiều, hàm mục tiêu là một chiếc bát paraboloid dựng ngay phía trên tam giác khả thi, "
            "với đáy thấp nhất nằm dọc cạnh vàng và viên bi tối ưu phát sáng ở điểm chạm. "
            "Cấu trúc này mở ra bốn trụ cột xuyên suốt chương bốn: "
            "hình học tập khả thi lồi, điều kiện tối ưu bậc một và bậc hai, các phép biến đổi tương đương, "
            "và nghệ thuật nới lỏng lồi cho các bài toán khó.",
        ),
        (
            "s5_summary",
            164.0,
            186.0,
            "Tóm lại bốn ý cốt lõi của bài mở đầu: "
            "mọi cực tiểu địa phương của bài toán lồi đều là cực tiểu toàn cục; "
            "dạng chuẩn gồm hàm mục tiêu lồi, ràng buộc bất đẳng thức lồi và đẳng thức affine; "
            "điều kiện bậc một đòi hỏi gradient nhân y trừ x sao không âm với mọi y khả thi; "
            "và trong ví dụ mẫu, nghiệm tự do ba hai chiếu lên biên thành x sao hai một.",
        ),
    ],
    "opt-0401-basic-terminology.mp4": [
        (
            "s1_domain_vs_feasible",
            1.0,
            39.2,
            "Trong bài bốn chấm một, ta phân biệt rạch ròi miền xác định ngầm D và tập khả thi. "
            "Xét hàm mục tiêu trừ log x một cộng x hai bình, với hai ràng buộc x một cộng x hai nhỏ hơn hoặc bằng hai và x hai không âm. "
            "Vì hàm log chỉ nhận số dương, miền xác định D buộc x một phải lớn hơn không. "
            "Thử điểm không một: nó thỏa mãn cả hai bất đẳng thức nhưng nằm ngay trên đường biên cấm x một bằng không nên không khả thi. "
            "Ngược lại, điểm một và không phẩy năm nằm trọn trong D và thỏa mọi ràng buộc, nên là điểm khả thi hợp lệ.",
        ),
        (
            "s2_optimum_active",
            41.0,
            81.6,
            "Để cực tiểu trừ log x một cộng x hai bình, ta muốn tăng x một lớn nhất có thể và ép x hai về sát không. "
            "Khi trượt các đường mức đi xuống, điểm tối ưu lộ diện tại góc tam giác x sao bằng hai không, "
            "với giá trị tối ưu f sao bằng trừ log hai, xấp xỉ âm không phẩy sáu chín ba một. "
            "Tại điểm này, cả g một và g hai đều bằng không, nghĩa là cả hai ràng buộc đều đang tích cực và giữ chặt lấy nghiệm.",
        ),
        (
            "s3_eps_suboptimal",
            83.5,
            123.5,
            "Trong thực tế tính toán, thuật toán ít khi dừng đúng khít tại nghiệm lý tưởng, nên ta cần khái niệm nghiệm ép-xi-lon cận tối ưu. "
            "Thử điểm khả thi x ngã ở một phẩy chín và không phẩy một: giá trị hàm là âm không phẩy sáu ba một chín, "
            "chỉ lệch khỏi đáy một khoảng đen-ta bằng không phẩy không sáu một hai. "
            "Nếu chọn ngưỡng ép-xi-lon bằng không phẩy một, điểm x ngã nằm gọn trong vùng xanh đạt chuẩn. "
            "Nhưng khi siết ngưỡng xuống không phẩy không năm, vùng hợp lệ thu hẹp lại và điểm này bị loại ngay.",
        ),
        (
            "s4_affine_eq",
            125.5,
            160.9,
            "Vì sao trong bài toán tối ưu hóa lồi, mọi ràng buộc đẳng thức h bằng không bắt buộc phải là hàm affine? "
            "Bởi vì phương trình h bằng không tương đương với việc đồng thời thỏa h nhỏ hơn hoặc bằng không và trừ h nhỏ hơn hoặc bằng không. "
            "Nếu h cong như một vòng tròn màu đỏ, dây cung nối hai điểm trên vòng sẽ rơi ra ngoài, làm tập khả thi mất tính lồi. "
            "Chỉ khi là siêu phẳng affine, mọi dây cung mới nằm gọn bên trong mặt phẳng, bảo toàn trọn vẹn tính lồi.",
        ),
        (
            "s5_summary",
            163.0,
            185.0,
            "Ghi nhớ bốn thuật ngữ nền tảng: "
            "miền xác định D là giao miền xác định của hàm mục tiêu và mọi hàm ràng buộc; "
            "dạng chuẩn gồm bất đẳng thức lồi và đẳng thức affine; "
            "ràng buộc tích cực là ràng buộc đạt dấu bằng tại nghiệm, còn nghiệm ép-xi-lon cận tối ưu có độ lệch không vượt quá ép-xi-lon; "
            "và cực tiểu hóa hàm lồi tương đương cực đại hóa hàm lõm.",
        ),
    ],
    "opt-0402-convex-solution-sets.mp4": [
        (
            "s1_convex_sol_set",
            1.0,
            39.2,
            "Bài bốn chấm hai trả lời một câu hỏi rất thực tế: bài toán lồi có thể có bao nhiêu nghiệm, và tập nghiệm có hình dạng gì? "
            "Xét bài toán A: cực tiểu giá trị tuyệt đối của x một cộng x hai trừ hai trên hình vuông không hai nhân không hai. "
            "Cả hai đỉnh hai không và không hai đều cho giá trị tối ưu bằng không. "
            "Khi lấy tổ hợp lồi z theo tỷ lệ thê-ta giữa hai đỉnh này, tổng hai tọa độ luôn bằng hai nên giá trị hàm vẫn bằng không. "
            "Do đó cả đoạn thẳng nối hai đỉnh đều là nghiệm tối ưu, minh họa tính chất vàng: tập nghiệm luôn là một tập lồi.",
        ),
        (
            "s2_strict_ridge",
            41.0,
            81.1,
            "Bây giờ chuyển sang bài toán B bằng cách cộng thêm số hạng điều chuẩn Ridge không phẩy một nhân tổng bình phương x một bình cộng x hai bình. "
            "Khi hệ số lam-đa tăng từ không lên không phẩy một, các đường tròn đồng tâm quanh gốc tọa độ xuất hiện và bẻ cong hàm mục tiêu, "
            "vì ma trận Hessian lúc này xác định dương thực sự. "
            "Trên đoạn nghiệm cũ, hai đầu mút hai không và không hai có giá trị không phẩy bốn, còn trung điểm một một chỉ có không phẩy hai. "
            "Tập nghiệm lập tức co từ vô số điểm về đúng một nghiệm duy nhất tại một một.",
        ),
        (
            "s3_strict_jensen",
            83.0,
            122.9,
            "Ta cắt dọc theo đường thẳng x một cộng x hai bằng hai để thấy rõ chứng minh phản chứng cho tính duy nhất. "
            "Dọc đường này, hàm của bài toán B trở thành parabol cong lên không phẩy hai nhân t trừ một tất cả bình cộng không phẩy hai. "
            "Nếu giả sử có hai nghiệm phân biệt x và y cùng đạt giá trị thấp nhất f sao, "
            "thì theo bất đẳng thức Jensen chặt, điểm chính giữa của chúng phải có giá trị thấp hơn hẳn dây cung, tức nhỏ hơn f sao. "
            "Điều vô lý này khẳng định hàm lồi chặt chỉ có tối đa một nghiệm duy nhất.",
        ),
        (
            "s4_3d_morph",
            125.0,
            160.5,
            "Quan sát mô phỏng ba chiều biến hình từ chiếc máng phẳng của bài toán A sang chiếc bát lồi chặt của bài toán B. "
            "Đây chính là lý do sâu xa trong học máy: các mô hình hồi quy thiếu hạng hoặc Lasso dùng chuẩn L một thường có đáy phẳng nên nghiệm không duy nhất. "
            "Chỉ cần cộng thêm một lượng nhỏ điều chuẩn Ridge L hai, như trong Elastic Net, "
            "đáy máng được uốn cong nhẹ và đường nghiệm màu vàng co lại thành một điểm duy nhất cực kỳ ổn định.",
        ),
        (
            "s5_summary",
            162.5,
            184.5,
            "Tóm tắt hai tính chất cốt lõi của tập nghiệm lồi: "
            "thứ nhất, tập hợp mọi nghiệm tối ưu của một bài toán lồi luôn là một tập lồi; "
            "thứ hai, nếu hàm mục tiêu lồi chặt thì nghiệm tối ưu nếu tồn tại sẽ là duy nhất. "
            "Từ đáy phẳng vô số nghiệm của bài A, chỉ cần cộng thêm phần bậc hai lồi chặt là ta thu về đúng một nghiệm duy nhất một một.",
        ),
    ],
    "opt-0404-partial-optimization.mp4": [
        (
            "s1_partial_xi",
            1.0,
            41.2,
            "Bài bốn chấm bốn giới thiệu kỹ thuật tối ưu hóa từng phần, nghĩa là giữ cố định một nhóm biến và giải trước nhóm biến còn lại. "
            "Lấy ví dụ SVM biên mềm rút gọn: cực tiểu một phần hai w bình cộng hai xi, "
            "với ràng buộc xi không âm và xi lớn hơn hoặc bằng một trừ hai w. "
            "Hai bất đẳng thức này gộp gọn thành xi lớn hơn hoặc bằng max của không và một trừ hai w. "
            "Vì hệ số của xi là dương hai, với mỗi giá trị w cố định, ta luôn chọn đáy thấp nhất xi sao bằng max của không và một trừ hai w.",
        ),
        (
            "s2_reduced_g",
            43.2,
            83.5,
            "Thế nghiệm theo xi vừa tìm được vào hàm ban đầu, bài toán có ràng buộc hai biến lập tức biến thành bài toán không ràng buộc chỉ còn một biến w, "
            "với hàm rút gọn g của w bằng một phần hai w bình cộng hai lần max của không và một trừ hai w. "
            "Khi w nhỏ hơn không phẩy năm, nhánh đỏ giảm rất mạnh với đạo hàm w trừ bốn luôn âm. "
            "Khi w lớn hơn hoặc bằng không phẩy năm, nhánh xanh tăng dần như parabol một phần hai w bình. "
            "Nghiệm toàn cục nằm ngay tại góc gãy w sao bằng không phẩy năm, g sao bằng không phẩy một hai năm.",
        ),
        (
            "s3_saddle_pitfall",
            85.5,
            123.3,
            "Nhưng hãy cực kỳ cẩn thận với một cái bẫy kinh điển: tính lồi riêng lẻ từng biến là chưa đủ! "
            "Xét mặt yên ngựa f của x và y bằng x nhân y. "
            "Nếu cố định y thì hàm là đường thẳng theo x nên lồi theo x; cố định x thì cũng tuyến tính nên lồi theo y. "
            "Thế nhưng khi đi dọc theo đường chéo màu đỏ y bằng trừ x, hàm lại thành trừ x bình, cong úp xuống rõ rệt là hàm lõm. "
            "Định lý chỉ bảo đảm hàm rút gọn giữ được tính lồi khi f lồi đồng thời theo cả cặp biến x và y.",
        ),
        (
            "s4_epigraph_proj",
            125.0,
            160.5,
            "Vì sao khi f lồi đồng thời và C là tập lồi, hàm rút gọn g luôn lồi? "
            "Câu trả lời hình học ba chiều rất đẹp: xét tập trên đồ thị epigraph của f trong không gian x, y, t, đây là một tập lồi. "
            "Khi lấy cực tiểu theo biến phụ y, tập trên đồ thị của hàm rút gọn g chính là hình chiếu vuông góc của epigraph f xuống mặt phẳng x, t. "
            "Vì phép chiếu tuyến tính luôn bảo toàn tính lồi, đường bao màu hồng ở mặt sau chắc chắn lồi.",
        ),
        (
            "s5_summary",
            162.5,
            184.5,
            "Tóm lại: nếu f lồi đồng thời theo x và y và tập C lồi, thì hàm rút gọn g thu được bằng cách cực tiểu theo y vẫn là hàm lồi; "
            "cơ chế chứng minh chính là chiếu tuyến tính tập epigraph. "
            "Trong SVM, loại bỏ các biến bù xi giúp giảm số biến và dẫn trực tiếp tới hàm mất mát bản lề quen thuộc, "
            "đổi lại hàm mới có góc gãy không trơn.",
        ),
    ],
    "opt-0405-transformations-change-vars.mp4": [
        (
            "s1_original_x",
            1.0,
            38.2,
            "Nhiều bài toán nhìn qua có vẻ không lồi nhưng thực chất chỉ đang ẩn mình dưới một hệ tọa độ chưa phù hợp. "
            "Xét ví dụ bài bốn chấm năm: cực tiểu một trên x một nhân x hai với x một, x hai dương, "
            "thỏa mãn ràng buộc x một cộng hai x hai nhỏ hơn hoặc bằng bốn. "
            "Trong không gian gốc, hàm mục tiêu không lồi và các đường đồng mức là những đường cong hypebol x một nhân x hai bằng hằng số. "
            "Khi giá trị c giảm dần, đường hypebol trượt lên góc phải và tiếp xúc biên tam giác tại x sao bằng hai một, với f sao bằng không phẩy năm.",
        ),
        (
            "s2_log_morph",
            40.2,
            82.8,
            "Bây giờ ta dùng hai phép biến đổi kinh điển: đặt biến mới y i bằng log x i, tức x i bằng e mũ y i, "
            "đồng thời lấy log hàm mục tiêu vì hàm log tăng ngặt. "
            "Hãy xem phép biến hình liên tục trên màn hình: các đường cong hypebol duỗi thẳng tắp thành những đường thẳng song song trừ y một trừ y hai bằng log c. "
            "Trong khi đó, cạnh thẳng x một cộng hai x hai bằng bốn uốn thành đường cong lồi log của e mũ y một cộng hai e mũ y hai bằng log bốn. "
            "Bài toán phi lồi ban đầu lập tức hiện nguyên hình là một bài toán lồi hoàn hảo.",
        ),
        (
            "s3_solve_y",
            84.5,
            121.3,
            "Trong không gian y mới, ta chỉ cần cực tiểu hàm tuyến tính trừ y một trừ y hai trên miền lồi log-sum-exp màu ngọc. "
            "Quét đường thẳng y một cộng y hai tăng dần, điểm tiếp xúc tối ưu đạt tại y một sao bằng log hai, xấp xỉ không phẩy sáu chín ba, và y hai sao bằng không, "
            "khớp với bất đẳng thức Cô-si khi hai số hạng e mũ y một và hai e mũ y hai bằng nhau và cùng bằng hai. "
            "Cuối cùng, khôi phục về biến gốc bằng hàm mũ, ta thu ngay x một sao bằng hai và x hai sao bằng một.",
        ),
        (
            "s4_3d_gp",
            123.3,
            158.7,
            "Đây chính là ý tưởng cốt lõi của quy hoạch hình học trong không gian ba chiều. "
            "Mọi đơn thức dương sau khi đổi biến log đều thành hàm mũ e mũ a chuyển vị y cộng b, luôn lồi theo y. "
            "Tổng các đơn thức sau khi lấy log biến thành hàm log-sum-exp, tạo nên mặt bát lồi mượt mà như trên hình với đường biên vàng ở mức không. "
            "Còn các ràng buộc đẳng thức đơn thức thì trở thành siêu phẳng affine chuẩn mực.",
        ),
        (
            "s5_summary",
            160.8,
            182.8,
            "Ghi nhớ hai công cụ biến đổi tương đương: "
            "định lý một cho phép tác động hàm tăng ngặt lên hàm mục tiêu mà không làm đổi tập nghiệm; "
            "định lý hai cho phép đổi biến qua ánh xạ song ánh để giải trên không gian thuận lợi hơn rồi khôi phục nghiệm. "
            "Với quy hoạch hình học, phép đổi biến log biến mọi đơn thức và đa thức dương về dạng lồi log-sum-exp chuẩn tắc.",
        ),
    ],
}
