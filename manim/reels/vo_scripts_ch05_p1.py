"""Vietnamese narration scripts for 8 Chapter 05 Part 1 reels (VieNeu-TTS)."""

# Mapping: MP4 filename -> list of (sid, start_sec, max_end_sec, spoken_text)
# All math symbols are spelled out as natural spoken Vietnamese.

VO_SCRIPTS = {
    "simplex-pivots_vi.mp4": [
        (
            "s1_geometry",
            0.8,
            30.2,
            "Chào bạn! Xét ví dụ bài năm chấm một: tối đa hóa ba x một cộng hai x hai, "
            "với ràng buộc x một cộng x hai nhỏ hơn hoặc bằng bốn, hai x một cộng x hai nhỏ hơn hoặc bằng sáu, và hai biến không âm. "
            "Miền khả thi là đa giác xanh có bốn đỉnh, với giá trị mục tiêu lần lượt là không, chín, mười và tám. "
            "Khi trượt các đường mức song song ba, sáu, chín, mười, đường cuối cùng còn chạm đa giác là tại đỉnh hai hai, giá trị mười. "
            "Đây là sự thật hình học cốt lõi: nếu quy hoạch tuyến tính có nghiệm hữu hạn, luôn có một nghiệm tại đỉnh.",
        ),
        (
            "s2_slacks_basis",
            31.5,
            61.8,
            "Để đại số hóa, ta thêm hai biến bù s một, s hai không âm nhằm biến bất đẳng thức thành đẳng thức. "
            "Mỗi đỉnh tương ứng với đúng hai trong bốn biến bằng không, gọi là biến ngoài cơ sở; "
            "hai biến còn lại là biến cơ sở, giải ra từ hai phương trình. "
            "Di chuyển sang đỉnh kề nghĩa là hoán đổi một biến: một biến ngoài cơ sở tăng lên làm biến vào, "
            "và một biến cơ sở giảm về không làm biến ra. Đó gọi là một bước xoay, hay pivot. "
            "Ta chọn biến vào nhờ chi phí rút gọn c ngang âm nhất.",
        ),
        (
            "s3_pivots_dual",
            63.2,
            121.5,
            "Bắt đầu bảng simplex tại gốc tọa độ không không, cơ sở là s một, s hai, hàng c ngang là âm ba, âm hai, không, không. "
            "Bước xoay một: c ngang âm nhất là âm ba ở cột x một, nên x một vào cơ sở. "
            "Kiểm định tỉ số: bốn chia một bằng bốn, sáu chia hai bằng ba. "
            "Chọn tỉ số nhỏ nhất là ba ở hàng s hai để tránh vi phạm ràng buộc, vậy s hai rời cơ sở. "
            "Xoay quanh phần tử hai, ta tới đỉnh ba không với giá trị chín. "
            "Bước xoay hai: hàng c ngang còn âm không phẩy năm ở cột x hai, nên x hai vào. "
            "Tỉ số một chia không phẩy năm bằng hai và ba chia không phẩy năm bằng sáu; nhỏ nhất là hai ở hàng s một, nên s một ra. "
            "Ta đạt đỉnh hai hai, giá trị mười. Hàng c ngang không còn số âm nên đã tối ưu. "
            "Điểm thưởng: c ngang của hai biến bù là y bằng một một, chính là nghiệm đối ngẫu, với b chuyển vị y bằng mười, làm chứng chỉ tối ưu.",
        ),
        (
            "s4_alt_unbounded",
            123.2,
            161.5,
            "Nếu cho x hai vào trước, simplex đi theo lộ trình hồng: không không, qua không bốn, rồi tới hai hai. "
            "Vẫn đúng hai bước xoay và cùng một đích, vì quy tắc chọn biến vào chỉ đổi đường đi. "
            "Xét thêm trường hợp không bị chặn: tối đa hóa x một cộng x hai với x một trừ x hai nhỏ hơn hoặc bằng ba. "
            "Bước một, x một vào đưa ta tới ba không. "
            "Bước hai, c ngang của x hai là âm hai nên x hai vào, nhưng cột x hai chỉ có hệ số âm một, không có số dương nào. "
            "Kiểm định tỉ số cho vô cùng: tăng x hai bao nhiêu cũng hợp lệ dọc theo tia ba cộng t, t, nên bài toán không bị chặn.",
        ),
        (
            "s5_takeaway",
            163.5,
            184.0,
            "Tóm lại bốn ý chính: quy hoạch tuyến tính có nghiệm hữu hạn thì luôn đạt tại đỉnh; "
            "mỗi bước xoay đổi một biến vào, một biến ra để sang đỉnh kề; "
            "chọn biến vào có c ngang âm, biến ra theo tỉ số nhỏ nhất và dừng khi c ngang không âm; "
            "nếu không có tỉ số dương nào thì bài toán không bị chặn.",
        ),
    ],
    "opt-0500-canonical-problems.mp4": [
        (
            "s1_lp",
            1.0,
            39.5,
            "Chào bạn! Bước vào chương năm, ta khám phá hệ phân cấp các bài toán tối ưu chuẩn: "
            "L P nằm trong Q P, Q C Q P, S O C P, S D P và C P. "
            "Trên cùng tam giác ngân sách x một cộng x hai nhỏ hơn hoặc bằng bốn, với hai biến không âm, "
            "hãy xét tầng đầu tiên là quy hoạch tuyến tính L P: cực tiểu hóa âm hai x một trừ ba x hai. "
            "Các đường đồng mức song song trượt dần theo hướng hai ba tới biên đa giác, "
            "và điểm chạm cuối cùng luôn là đỉnh không bốn, với giá trị tối ưu f sao bằng âm mười hai.",
        ),
        (
            "s2_qp",
            41.0,
            80.8,
            "Sang tầng hai là quy hoạch bậc hai Q P: ta thêm số hạng phạt rủi ro một nửa x một bình cộng x hai bình. "
            "Lúc này đường đồng mức uốn cong thành các vòng tròn đồng tâm quanh nghiệm tự do hai ba. "
            "Vì hai cộng ba bằng năm, vượt quá biên bốn, nghiệm tối ưu bị kéo từ đỉnh về chạm tiếp tuyến trên cạnh x một cộng x hai bằng bốn. "
            "Thay thế biến ta thu được hàm một biến phi bằng x một bình trừ ba x một trừ bốn, "
            "đạt cực tiểu ngay giữa cạnh tại điểm một phẩy năm, hai phẩy năm, với giá trị f sao bằng âm sáu phẩy hai lăm.",
        ),
        (
            "s3_socp",
            82.5,
            124.8,
            "Lên tầng ba là quy hoạch nón bậc hai S O C P: ta thêm ràng buộc năng lượng chuẩn L hai của x nhỏ hơn hoặc bằng hai, "
            "tức là giao tam giác ban đầu với hình tròn bán kính hai. "
            "Đường đồng mức tuyến tính âm hai x một trừ ba x hai quét dọc theo cung tròn màu ngọc. "
            "Theo bất đẳng thức Cauchy Schwarz, hàm mục tiêu bị chặn dưới bởi âm hai căn mười ba, xấp xỉ âm bảy phẩy hai một một. "
            "Điểm tối ưu đạt ngay trên biên cong tại tọa độ xấp xỉ một phẩy một một và một phẩy sáu sáu.",
        ),
        (
            "s4_cone_3d",
            126.5,
            161.8,
            "Trên không gian ba chiều, ràng buộc chuẩn bậc hai chính là nón Lorentz lấp lánh này. "
            "Một nguyên tắc vàng khi mô hình hóa: hãy luôn chọn tầng thấp nhất có thể trong hệ phân cấp. "
            "Dù sức biểu diễn tăng dần từ L P lên S D P, chi phí tính toán cũng tăng vọt: "
            "L P giải được hàng triệu biến chỉ trong vài giây, trong khi S D P tốn bộ nhớ bậc cao. "
            "Các bộ giải nón hiện đại như Clarabel, O S Q P hay C V X P Y sẽ tự động nhận diện cấu trúc nón giúp bạn.",
        ),
        (
            "s5_summary",
            163.5,
            186.0,
            "Tóm tắt cốt lõi bài không năm không không: chuỗi bao hàm đi từ L P, Q P, Q C Q P, S O C P đến S D P và C P. "
            "Trên cùng tam giác khả thi, tầng L P cho f sao bằng âm mười hai tại đỉnh không bốn; "
            "tầng Q P cho âm sáu phẩy hai lăm giữa cạnh một phẩy năm, hai phẩy năm; "
            "còn tầng S O C P cho âm hai căn mười ba trên cung tròn.",
        ),
    ],
    "opt-0501-linear-programming.mp4": [
        (
            "s1_polytope",
            1.0,
            39.5,
            "Chào bạn! Bài năm chấm một đi sâu vào Quy hoạch Tuyến tính L P với ví dụ chuẩn: "
            "cực tiểu hóa âm ba x một trừ hai x hai trên hai ràng buộc x một cộng x hai nhỏ hơn hoặc bằng bốn, "
            "và hai x một cộng x hai nhỏ hơn hoặc bằng sáu, với hai biến không âm. "
            "Miền khả thi là đa giác bốn đỉnh có giá trị mục tiêu tại không không là không, không bốn là âm tám, ba không là âm chín, và hai hai là âm mười. "
            "Khi trượt đường đồng mức ba x một cộng hai x hai bằng z ra xa, điểm chạm cuối cùng luôn là đỉnh hai hai, với f sao bằng âm mười.",
        ),
        (
            "s2_simplex",
            41.0,
            82.3,
            "Thuật toán Simplex tìm nghiệm bằng cách xoay dọc các cạnh đa diện thay vì đi vào phần trong. "
            "Thêm biến phụ s một, s hai, ta bắt đầu ở bước không tại gốc không không với f bằng không, s một bằng bốn, s hai bằng sáu. "
            "Bước một: đưa x một vào cơ sở và cho s hai ra, ta trượt dọc trục ngang tới đỉnh B ba không, f giảm xuống âm chín, s một còn một. "
            "Bước hai: đưa x hai vào và cho s một ra, điểm chạy dọc cạnh nghiêng lên đỉnh D hai hai, đạt f sao bằng âm mười, cả hai biến phụ bằng không.",
        ),
        (
            "s3_farmer",
            84.0,
            122.4,
            "Xét ngay bài toán Nông dân thực tế: tối đa hóa lợi nhuận ba trăm nhân ngô cộng hai trăm nhân lúa mì, "
            "dưới giới hạn một trăm mẫu đất và một trăm năm mươi giờ lao động, biết ngô cần hai giờ mỗi mẫu còn lúa cần một giờ. "
            "Khi điểm chạy quét dọc biên trên từ không một trăm qua năm mươi năm mươi tới bảy mươi lăm không, "
            "lợi nhuận tăng dần rồi chạm đỉnh đúng tại năm mươi mẫu ngô và năm mươi mẫu lúa mì, mang về hai mươi lăm nghìn đô la.",
        ),
        (
            "s4_3d_states",
            124.0,
            159.4,
            "Trong không gian nhiều chiều, miền khả thi là một đa diện lồi tạo bởi giao các nửa không gian, "
            "còn mặt phẳng mục tiêu màu vàng trượt đến khi chạm đỉnh cao nhất. "
            "Mọi bài toán quy hoạch tuyến tính chỉ có đúng ba trạng thái khả dĩ: "
            "một là vô nghiệm khi các ràng buộc giao nhau rỗng; "
            "hai là không bị chặn khi f sao tiến ra âm vô cùng dọc một tia vô hạn; "
            "và ba là có nghiệm hữu hạn, luôn đạt tại ít nhất một đỉnh.",
        ),
        (
            "s5_summary",
            161.0,
            183.6,
            "Ghi nhớ năm điểm cốt lõi của L P: dạng chuẩn cực tiểu c chuyển vị x ngã với A ngã x ngã bằng b ngã và x ngã không âm; "
            "nếu có nghiệm hữu hạn thì luôn có nghiệm tại đỉnh; "
            "Simplex xoay qua các đỉnh kề còn phương pháp điểm trong đi xuyên phần giữa; "
            "và ứng dụng trải rộng từ bài toán khẩu phần, vận tải, luồng cực đại đến hồi quy chuẩn L một và Chebyshev.",
        ),
    ],
    "opt-0502-quadratic-programming.mp4": [
        (
            "s1_markowitz",
            1.0,
            39.0,
            "Chào bạn! Bài năm chấm hai giới thiệu Quy hoạch Bậc hai Q P qua mô hình danh mục đầu tư Markowitz kinh điển: "
            "cực tiểu hóa gam-ma nhân x một bình cộng hai x hai bình, trừ đi tổng x một cộng hai x hai, với ngân sách x một cộng x hai bằng một. "
            "Khi hệ số ngại rủi ro gam-ma bằng không, bài toán thành L P, bỏ qua rủi ro và dồn hết một trăm phần trăm vốn vào tài sản hai tại đỉnh không một. "
            "Khi tăng dần gam-ma lên một, đường đồng mức cong lại thành ellipse và kéo nghiệm vào giữa đoạn tại không phẩy năm, không phẩy năm: đó chính là đa dạng hóa.",
        ),
        (
            "s2_segment",
            40.5,
            81.8,
            "Hãy kiểm chứng bằng đại số trên đoạn thẳng ngân sách x một cộng x hai bằng một. "
            "Thế x hai bằng một trừ x một vào hàm mục tiêu, ta rút gọn thành hàm parabol một biến phi của x một bằng ba x một bình trừ ba x một. "
            "Quan sát điểm sáng trượt dọc đoạn khả thi và đồ thị parabol nhỏ phía trên: "
            "đạo hàm sáu x một trừ ba bằng không cho nghiệm x một sao bằng không phẩy năm, x hai sao bằng không phẩy năm, "
            "và giá trị tối ưu f sao bằng âm không phẩy bảy lăm, nằm hoàn toàn ở giữa đoạn chứ không phải ở đỉnh.",
        ),
        (
            "s3_psd",
            83.5,
            123.2,
            "Điều kiện sống còn để hàm bậc hai một nửa x chuyển vị P x cộng q chuyển vị x lồi là ma trận P phải nửa xác định dương, tức mọi trị riêng không âm. "
            "Khi quét trị riêng lam-đa hai: nếu lam-đa hai dương, đường đồng mức là các ellipse khép kín, hàm lồi chặt và có cực tiểu duy nhất. "
            "Khi lam-đa hai chạm không, mặt cong suy biến thành parabol trụ; còn nếu P bằng không ta quay về L P. "
            "Khi lam-đa hai âm, đường đồng mức rẽ thành hyperbol hình yên ngựa: bài toán thành phi lồi và xuất hiện cực tiểu địa phương giả.",
        ),
        (
            "s4_3d_apps",
            124.8,
            160.2,
            "Nhìn trong không gian ba chiều, hàm mục tiêu lồi tạo thành một chiếc chén paraboloid trơn, bị cắt bởi lát cắt vàng x một cộng x hai bằng một. "
            "Quy hoạch bậc hai là xương sống của nhiều ứng dụng thực tiễn: "
            "trong tài chính, Markowitz cân bằng giữa lợi suất kỳ vọng và phương sai rủi ro; "
            "trong học máy, máy vector hỗ trợ S V M cực tiểu hóa nửa bình phương chuẩn bê-ta cộng chi phí vi phạm lề; "
            "và trong kỹ thuật, điều khiển dự báo mô hình M P C cùng bình phương tối thiểu đều giải bằng Q P.",
        ),
        (
            "s5_summary",
            161.8,
            184.4,
            "Tóm tắt bài năm chấm hai: dạng chuẩn Q P cực tiểu hóa một nửa x chuyển vị P x cộng q chuyển vị x cộng r dưới các ràng buộc tuyến tính. "
            "Bài toán lồi khi P nửa xác định dương, và suy biến thành L P khi P bằng không. "
            "Ví dụ Markowitz đạt x sao bằng không phẩy năm, không phẩy năm với f sao bằng âm không phẩy bảy lăm nhờ đa dạng hóa danh mục.",
        ),
    ],
    "opt-0521-least-squares.mp4": [
        (
            "s1_squares",
            1.0,
            42.4,
            "Chào bạn! Năm một tám không một, Gauss phát minh Bình phương Tối thiểu để tìm lại tiểu hành tinh Ceres. "
            "Xét ví dụ bài năm chấm hai chấm một với ba điểm dữ liệu: không một, một hai và hai bốn. "
            "Ta cần khớp đường thẳng y bằng bê-ta không cộng bê-ta một t sao cho tổng diện tích các hình vuông sai số màu đỏ là nhỏ nhất. "
            "Khi quét hệ số góc bê-ta một, kích thước các hình vuông co giãn liên tục, "
            "và tổng diện tích đạt đáy đúng tại bê-ta không sao bằng năm phần sáu, bê-ta một sao bằng một phẩy năm, với tổng sai số S sao bằng một phần sáu.",
        ),
        (
            "s2_normal_eq",
            44.0,
            83.0,
            "Chuyển sang không gian tham số bê-ta không, bê-ta một, các đường đồng mức của hàm sai số S là những ellipse đồng tâm. "
            "Vì đây là bài Q P không ràng buộc lồi chặt, ta chỉ cần cho gradient hai A chuyển vị nhân A x trừ b bằng không, "
            "thu được hệ Phương trình Chuẩn: A chuyển vị A x bằng A chuyển vị b. "
            "Với dữ liệu này, A chuyển vị A là ma trận hai nhân hai gồm ba, ba và ba, năm, khả nghịch, cho nghiệm đóng năm phần sáu và ba phần hai. "
            "Lưu ý thực hành số: hãy dùng phân rã Q R hoặc S V D thay vì nhân trực tiếp để tránh bình phương hệ số điều kiện của A.",
        ),
        (
            "s3_proj_3d",
            84.6,
            124.0,
            "Góc nhìn hình học trong không gian mẫu R ba giải thích mọi thứ thật đẹp: "
            "mặt phẳng màu ngọc là không gian cột của A, chứa mọi dự đoán A x có thể tạo ra. "
            "Vector quan sát b bằng một, hai, bốn nằm nhô ra ngoài mặt phẳng này. "
            "Điểm gần b nhất chính là phép chiếu trực giao b mũ bằng A x sao, có tọa độ năm phần sáu, mười bốn phần sáu, hai mươi ba phần sáu. "
            "Và vector phần dư r bằng b trừ b mũ là một phần sáu, âm hai phần sáu, một phần sáu, vuông góc hoàn toàn với mặt phẳng cột của A.",
        ),
        (
            "s4_bowl_3d",
            125.6,
            161.0,
            "Trên đồ thị ba chiều, hàm mục tiêu chuẩn bình phương của A x trừ b là một chiếc chén paraboloid trơn và lồi toàn cục. "
            "Nhờ không có bất kỳ cực tiểu địa phương giả nào, ta chỉ cần giải một lần duy nhất là chạm ngay đáy toàn cục. "
            "Độ phức tạp tính toán cỡ p lập phương cộng n p bình phương, và việc dùng Q R hay S V D đảm bảo độ ổn định số ngay cả khi các đặc trưng gần phụ thuộc tuyến tính.",
        ),
        (
            "s5_summary",
            162.6,
            185.2,
            "Tóm tắt cốt lõi bài năm chấm hai chấm một: bình phương tối thiểu cực tiểu hóa bình phương chuẩn hai của A x trừ b. "
            "Phương trình chuẩn A chuyển vị A x bằng A chuyển vị b cho nghiệm đóng, "
            "tương ứng phép chiếu trực giao b mũ với phần dư r vuông góc không gian cột. "
            "Ví dụ mẫu cho bê-ta không bằng năm phần sáu, bê-ta một bằng ba phần hai, và tổng bình phương phần dư bằng một phần sáu.",
        ),
    ],
    "opt-0522-geometric-programming.mp4": [
        (
            "s1_box_3d",
            1.0,
            41.4,
            "Chào bạn! Bài năm chấm hai chấm hai giới thiệu Quy hoạch Hình học G P qua bài toán thiết kế chiếc hộp không nắp: "
            "tối đa hóa thể tích w nhân h nhân d, sao cho tổng diện tích mặt đáy và bốn mặt bên w d cộng hai w h cộng hai h d không vượt quá mười hai. "
            "Quan sát chiếc hộp biến hình trong không gian ba chiều với diện tích luôn giữ ở mười hai: "
            "nếu hộp quá dẹt hoặc quá cao, thể tích đều sụt giảm mạnh. "
            "Sự cân bằng hoàn hảo đạt tại w sao bằng hai, d sao bằng hai, và chiều cao h sao bằng một, cho thể tích cực đại bằng bốn.",
        ),
        (
            "s2_log_morph",
            43.0,
            84.3,
            "Trên biến gốc dương, các biểu thức tích và phân thức làm bài toán trở nên phi lồi. "
            "Phép màu của G P là phép đổi biến logarit: đặt w bằng e mũ y một, h bằng e mũ y hai, d bằng e mũ y ba. "
            "Khi đó, mọi đơn thức dương biến thành hàm mũ lồi, còn ràng buộc đa thức dương nhỏ hơn hoặc bằng một "
            "biến thành bất đẳng thức Log Sum Exp lồi một trăm phần trăm. "
            "Lưu ý rằng ràng buộc đẳng thức buộc phải là đơn thức để sau khi lấy log ta thu được phương trình tuyến tính. "
            "Hãy xem đường biên cong phi lồi biến hình mượt mà thành miền lồi trong không gian log.",
        ),
        (
            "s3_amgm",
            86.0,
            127.2,
            "Ta có thể kiểm chứng nhanh nghiệm tối ưu của chiếc hộp bằng bất đẳng thức A M G M cho ba số hạng diện tích dương: w d, hai w h và hai h d. "
            "Tổng ba số hạng này nhỏ hơn hoặc bằng mười hai, và theo A M G M luôn lớn hơn hoặc bằng ba lần căn bậc ba của bốn nhân thể tích bình phương, "
            "suy ra thể tích V luôn nhỏ hơn hoặc bằng bốn. "
            "Dấu bằng xảy ra đúng khi ba cột màu trên màn hình cân bằng nhau tuyệt đối, cùng bằng bốn: tức w d bằng hai w h bằng hai h d bằng bốn, khôi phục ra w bằng hai, d bằng hai, h bằng một.",
        ),
        (
            "s4_lse_3d",
            128.8,
            164.2,
            "Trong không gian logarit ba chiều, hàm Log Sum Exp là một mặt cong trơn, lồi trên toàn không gian R n, đóng vai trò trái tim của quy hoạch hình học. "
            "Nhờ biến đổi tương đương này, G P được ứng dụng mạnh mẽ trong thiết kế mạch tích hợp V L S I, định cỡ hệ thống đường ống, "
            "và điều khiển công suất mạng vô tuyến R F. "
            "Khi lập trình với C V X P Y, bạn chỉ cần truyền tham số g p bằng True để bộ giải tự động chuyển đổi sang dạng lồi.",
        ),
        (
            "s5_summary",
            165.8,
            188.4,
            "Ghi nhớ cốt lõi bài năm chấm hai chấm hai: đơn thức dương là tích hệ số dương và các biến lũy thừa bất kỳ; đa thức dương là tổng các đơn thức dương. "
            "Dạng chuẩn G P gồm mục tiêu và ràng buộc bất đẳng thức đa thức dương, cùng đẳng thức đơn thức dương. "
            "Đổi biến y bằng log x biến đổi tương đương về bài toán lồi, và chiếc hộp chuẩn đạt thể tích tối đa bằng bốn.",
        ),
    ],
    "opt-0523-linear-regression-stat.mp4": [
        (
            "s1_mle",
            1.0,
            43.4,
            "Chào bạn! Bài năm chấm hai chấm ba nhìn lại Hồi quy Tuyến tính từ lăng kính Thống kê. "
            "Giả sử mô hình y bằng bê-ta x cộng nhiễu ép-xi-lon phân phối chuẩn trung bình không, phương sai xích-ma bình bằng bốn, "
            "với hai quan sát một hai và hai năm. "
            "Tối đa hóa hàm hợp lý tương đương cực tiểu hóa hàm log hợp lý âm bằng log của tám pi cộng S của bê-ta chia tám. "
            "Khi đường thẳng xoay cùng các chuông phân phối Gaussian màu tím tại mỗi điểm, hợp lý đạt đỉnh tại bê-ta mũ M L E bằng hai mươi bốn phần mười, tức hai phẩy bốn.",
        ),
        (
            "s2_gauss_markov",
            45.0,
            83.6,
            "Xét đường cong log hợp lý âm theo bê-ta: hàm S bằng năm bê-ta bình trừ hai mươi bốn bê-ta cộng hai mươi chín là parabol lồi chặt. "
            "Vì X chuyển vị X bằng một bình cộng hai bình bằng năm, phương sai của ước lượng bê-ta mũ bằng xích-ma bình chia năm, tức không phẩy tám, "
            "ứng với độ lệch chuẩn khoảng không phẩy tám chín bốn và khoảng một xích-ma từ một phẩy năm một đến ba phẩy hai chín. "
            "Theo định lý Gauss Markov, trong mọi ước lượng tuyến tính không chệch, bình phương tối thiểu thường O L S có phương sai nhỏ nhất, gọi là B L U E.",
        ),
        (
            "s3_l1_l2",
            85.2,
            124.3,
            "Điều gì xảy ra nếu dữ liệu có điểm ngoại lai? Hãy so sánh hai giả định nhiễu khi điểm thứ ba màu hồng bật cao dần lên mười. "
            "Nhiễu Gaussian dẫn tới mất mát L hai: vì bình phương sai số, đường màu đỏ bị kéo lệch rất mạnh về phía ngoại lai. "
            "Ngược lại, giả định nhiễu Laplace cho mất mát L một là tổng trị tuyệt đối sai số: mức phạt tuyến tính giúp đường màu xanh giữ vững xu hướng gần hai phẩy năm, "
            "gần như miễn nhiễm trước điểm ngoại lai.",
        ),
        (
            "s4_map_3d",
            125.9,
            163.7,
            "Mở rộng sang ước lượng hậu nghiệm cực đại M A P trong không gian ba chiều: M A P chính là hợp lý cộng thêm phân phối tiên nghiệm. "
            "Nếu chọn tiên nghiệm Gaussian, ta thu được hồi quy Ridge với ràng buộc hình cầu L hai trơn, co đều mọi hệ số về gần không. "
            "Nếu chọn tiên nghiệm Laplace, vùng ràng buộc là hình thoi L một nhọn đầu: "
            "các đường đồng mức ellipse dễ chạm đúng vào đỉnh nhọn trên trục, ép bê-ta hai bằng không và tự động chọn đặc trưng thưa.",
        ),
        (
            "s5_summary",
            165.2,
            184.5,
            "Tóm tắt bài năm chấm hai chấm ba: nhiễu chuẩn cho M L E trùng với bình phương tối thiểu, "
            "ví dụ mẫu đạt bê-ta mũ hai phẩy bốn và phương sai không phẩy tám. "
            "Định lý Gauss Markov khẳng định O L S là B L U E. "
            "Nhiễu Laplace cho hồi quy L một kháng ngoại lai, còn M A P với tiên nghiệm chuẩn và Laplace lần lượt sinh ra Ridge và Lasso.",
        ),
    ],
    "opt-0524-logistic-regression.mp4": [
        (
            "s1_sigmoid",
            1.0,
            40.9,
            "Chào bạn! Bài năm chấm hai chấm bốn chuyển sang phân loại nhị phân với Hồi quy Logistic, nơi nhãn y chỉ nhận không hoặc một. "
            "Nếu dùng hồi quy tuyến tính màu đỏ, đường thẳng sẽ vượt khỏi đoạn không một và dễ bị các điểm nằm xa làm lệch hẳn ngưỡng phân loại. "
            "Thay vào đó, hàm Sigmoid xích-ma của z bằng một chia một cộng e mũ trừ z luôn nằm gọn trong khoảng mở không một, biểu diễn xác suất hợp lệ. "
            "Khi tăng độ dốc w, đường cong chữ S chuyển pha ngày càng sắc nét tại ngưỡng xác suất không phẩy năm.",
        ),
        (
            "s2_newton_ex",
            42.5,
            83.3,
            "Cùng giải tay ví dụ trong bài với hai điểm: một một thuộc lớp dương và âm một không thuộc lớp âm. "
            "Khởi tạo tại w không bằng không, hai xác suất dự đoán đều là không phẩy năm, và mất mát L tại không bằng log hai, xấp xỉ không phẩy sáu chín ba. "
            "Tại đây, gradient là âm không phẩy năm còn đạo hàm bậc hai Hessian là không phẩy hai lăm dương. "
            "Thực hiện đúng một bước Newton: w một bằng không trừ âm không phẩy năm chia không phẩy hai lăm, ra ngay hai phẩy không, "
            "kéo xác suất p một lên không phẩy tám tám một và giảm mất mát xuống còn không phẩy một hai bảy.",
        ),
        (
            "s3_ce_vs_mse",
            84.9,
            124.8,
            "Tại sao không dùng sai số bình phương trung bình M S E trên đầu ra Sigmoid mà phải dùng Cross Entropy? "
            "Quan sát hai đường cong mất mát: đường màu đỏ của M S E có các vùng phẳng bão hòa và điểm uốn khiến hàm bị phi lồi, dễ làm thuật toán kẹt lại. "
            "Trong khi đó, đường màu xanh của Cross Entropy âm log hợp lý có ma trận Hessian là X chuyển vị D X luôn nửa xác định dương, "
            "nên lồi chặt với gradient sắc nét giúp Newton và Gradient Descent hội tụ toàn cục.",
        ),
        (
            "s4_reg_3d",
            126.4,
            165.7,
            "Xét trường hợp đặc biệt trên bản đồ ba chiều khi hai lớp dữ liệu phân tách tuyến tính hoàn hảo. "
            "Nếu không có chính quy hóa, tức lam-đa bằng không, mặt mất mát tạo thành một thung lũng mở dốc mãi ra vô cùng: "
            "chuẩn của w tiến tới vô cực và bài toán không có nghiệm hữu hạn. "
            "Chỉ cần cộng thêm số hạng phạt L hai bằng lam-đa chia hai nhân bình phương chuẩn w, mặt cong lập tức uốn thành chiếc chén lồi chặt, "
            "cho nghiệm w sao hữu hạn, duy nhất và tổng quát hóa tốt hơn.",
        ),
        (
            "s5_summary",
            167.2,
            185.8,
            "Tóm tắt bài năm chấm hai chấm bốn: mô hình dự đoán xác suất bằng hàm Sigmoid của w chuyển vị x cộng b, "
            "tối thiểu hóa Cross Entropy có Hessian X chuyển vị D X nửa xác định dương nên luôn lồi. "
            "Ví dụ mẫu từ w bằng không sau một bước Newton lên w bằng hai đã giảm mạnh mất mát; "
            "và phạt L hai giúp ngăn trọng số phân kỳ khi dữ liệu phân tách hoàn hảo.",
        ),
    ],
}
