"""Vietnamese narration scripts for Chapter 04 Part 2 (04-06 through 04-11) using VieNeu-TTS."""

# Each entry maps MP4 filename -> list of (segment_id, start_sec, max_end_sec, spoken_text).
# All math symbols and numbers are written as natural spoken Vietnamese.

VO_SCRIPTS = {
    "opt-0406-eliminating-equality.mp4": [
        (
            "s1_planes",
            0.8,
            40.5,
            "Chào bạn! Khi gặp bài toán tối ưu có ràng buộc đẳng thức tuyến tính A x bằng b, "
            "ta không nhất thiết phải giữ nguyên chúng. "
            "Hãy xem ví dụ trong không gian ba chiều: cực tiểu hóa f bằng x một bình cộng hai x hai bình cộng x ba bình, "
            "với hai mặt phẳng ràng buộc là x một cộng x hai cộng x ba bằng ba, và x một trừ x ba bằng một. "
            "Giao tuyến của hai mặt phẳng này là đường thẳng màu vàng. "
            "Chỉ cần tìm một nghiệm riêng x không bằng một, hai, không, "
            "cùng một cơ sở không gian hạt nhân F bằng một, âm hai, một sao cho A F bằng không, "
            "ta tham số hóa được toàn bộ đường thẳng thành x theo z bằng F z cộng x không.",
        ),
        (
            "s2_slide",
            42.2,
            82.5,
            "Bây giờ hãy kiểm chứng trực tiếp bằng cách trượt biến tự do z dọc theo đường thẳng màu xanh. "
            "Với x theo z bằng một cộng z, hai trừ hai z, và z, "
            "ta thấy tổng ba tọa độ luôn triệt tiêu z và bằng đúng ba, "
            "còn hiệu x một trừ x ba luôn bằng đúng một. "
            "Điều đó có nghĩa là mọi điểm trên đường thẳng đều tự động thỏa mãn cả hai ràng buộc đẳng thức với mọi z thuộc tập số thực. "
            "Nhờ vậy, bài toán ba chiều có hai ràng buộc nay rút gọn hoàn toàn thành bài toán một chiều chỉ còn đúng một biến tự do z.",
        ),
        (
            "s3_parabola",
            84.8,
            124.0,
            "Bước tiếp theo, ta thế thẳng x theo z vào hàm mục tiêu, không cần dùng nhân tử Lagrange. "
            "Khai triển bình phương, hàm mới f ngã theo z trở thành một parabol một biến cực kỳ đơn giản: "
            "mười z bình trừ mười bốn z cộng chín. "
            "Lấy đạo hàm theo z bằng hai mươi z trừ mười bốn rồi cho bằng không, "
            "ta giải ra ngay nghiệm tối ưu z sao bằng không phẩy bảy, ứng với giá trị cực tiểu f sao bằng bốn phẩy một. "
            "Cuối cùng, thay z sao vào công thức tham số hóa, ta khôi phục được nghiệm ba chiều x sao bằng một phẩy bảy, không phẩy sáu, không phẩy bảy.",
        ),
        (
            "s4_ellipsoid",
            126.5,
            159.5,
            "Về mặt hình học ba chiều, hàm mục tiêu f bằng bốn phẩy một tạo thành một mặt ellipsoid neon, "
            "và đường thẳng khả thi màu vàng tiếp xúc vừa khít với mặt ellipsoid này tại đúng điểm tối ưu x sao. "
            "Một ưu điểm lớn là phép hợp thành affine f của F z cộng x không luôn bảo toàn hoàn toàn tính lồi của bài toán gốc, "
            "đồng thời giảm số chiều từ n xuống còn n trừ hạng của ma trận A. "
            "Tuy nhiên hãy lưu ý trong thực tế quy mô lớn: dù ma trận A rất thưa, ma trận hạt nhân F thường dày đặc, nên cần cân nhắc đánh đổi bộ nhớ.",
        ),
        (
            "s5_summary",
            162.0,
            183.5,
            "Tóm lại cho bài học không bốn gạch không sáu: "
            "ràng buộc A x bằng b tương đương với tham số hóa x bằng F z cộng x không, trong đó A x không bằng b và A F bằng không. "
            "Bài toán mới theo biến z hoàn toàn giữ nguyên tính lồi và giảm số chiều. "
            "Với ví dụ vừa rồi, z sao bằng không phẩy bảy cho ta nghiệm x sao bằng một phẩy bảy, không phẩy sáu, không phẩy bảy, và f sao bằng bốn phẩy một.",
        ),
    ],
    "opt-0407-slack-variables.mp4": [
        (
            "s1_slack_live",
            0.8,
            41.5,
            "Chào bạn! Làm thế nào để biến các ràng buộc bất đẳng thức thành dạng đẳng thức chuẩn? "
            "Ta dùng biến phụ, hay slack variables, luôn không âm. "
            "Hãy xem ví dụ xưởng mộc với hai biến sản phẩm x một, x hai lớn hơn hoặc bằng không. "
            "Ta đưa vào ba biến phụ s một, s hai, s ba để đo phần tài nguyên còn dư: "
            "gỗ là x một cộng s một bằng bốn, nhân công là hai x hai cộng s hai bằng mười hai, và giờ máy là ba x một cộng hai x hai cộng s ba bằng mười tám. "
            "Khi điểm x di chuyển trong đa giác khả thi, nếu s i dương nghĩa là tài nguyên còn dư, còn khi chạm biên thì s i bằng không, tức là ràng buộc đã tích cực.",
        ),
        (
            "s2_profit_sweep",
            43.6,
            81.5,
            "Bây giờ ta đẩy đường đồng mức lợi nhuận ba x một cộng năm x hai lên cao nhất có thể. "
            "Đường màu vàng trượt dần ra ngoài và chạm đỉnh tối ưu cuối cùng tại x sao bằng hai, sáu, với lợi nhuận cực đại f sao bằng ba mươi sáu. "
            "Đọc ngay ba biến phụ tại đỉnh này: "
            "s một sao bằng bốn trừ hai bằng hai dương, chứng tỏ gỗ vẫn còn dư nên ràng buộc gỗ không tích cực. "
            "Ngược lại, s hai sao bằng không và s ba sao bằng không, nghĩa là nhân công và giờ máy đã dùng cạn kiệt, chính là hai nút thắt cổ chai của xưởng.",
        ),
        (
            "s3_nonlinear_trap",
            83.8,
            122.5,
            "Nhưng cẩn thận một cạm bẫy kinh điển: liệu ta có thể biến mọi bất đẳng thức lồi thành đẳng thức nhờ biến phụ không? "
            "Câu trả lời là không! Xét ràng buộc lồi x bình nhỏ hơn hoặc bằng bốn, viết lại thành x bình cộng s bằng bốn với s không âm. "
            "Hai điểm P một hai, không và P hai âm hai, không đều nằm trên đường cong này. "
            "Thế nhưng trung điểm M không, không của chúng lại cho không bình cộng không bằng không, khác bốn, nằm hẳn ra ngoài parabol! "
            "Vì vậy, chỉ được chuyển bất đẳng thức thành đẳng thức có biến phụ khi hàm ràng buộc là hàm affine tuyến tính.",
        ),
        (
            "s4_affine_3d",
            124.8,
            159.0,
            "Khi ràng buộc là hàm affine, chẳng hạn ba x một cộng hai x hai cộng s ba bằng mười tám, "
            "trong không gian ba chiều mở rộng gồm x một, x hai và s ba, phương trình này tạo thành một mặt phẳng phẳng lì. "
            "Giao của mặt phẳng này với miền không âm x một, x hai, s ba lớn hơn hoặc bằng không tạo nên một đa diện lồi chuẩn chỉnh. "
            "Tại điểm tối ưu x sao bằng hai, sáu, chiều cao biến phụ s ba rơi đúng về không, nằm sát ngay trên mặt sàn s ba bằng không.",
        ),
        (
            "s5_summary",
            161.6,
            183.2,
            "Ba nguyên tắc vàng cần nhớ ở bài không bốn gạch không bảy: "
            "một là chuyển g i nhỏ hơn hoặc bằng không thành g i cộng s i bằng không với s i không âm. "
            "Hai là s i sao bằng không ứng với ràng buộc tích cực, còn s i sao dương nghĩa là dư thừa và đối ngẫu bằng không. "
            "Ba là chỉ giữ được tính lồi khi g i là hàm affine, tạo nên xương sống cho thuật toán Simplex và điểm trong.",
        ),
    ],
    "opt-0408-relaxation.mp4": [
        (
            "s1_ip_lp",
            0.8,
            41.5,
            "Chào bạn! Khi một bài toán tối ưu quá khó vì biến rời rạc hay miền khả thi phi lồi, kỹ thuật mạnh mẽ nhất là nới lỏng nó thành một bài toán lồi dễ giải hơn. "
            "Xét ví dụ một: cực tiểu hóa âm năm x một trừ bốn x hai, với điều kiện hai x một cộng hai x hai nhỏ hơn hoặc bằng ba, và x một, x hai chỉ nhận giá trị không hoặc một. "
            "Ở bài toán nguyên gốc, chỉ có ba điểm hợp lệ và nghiệm tốt nhất là một, không cho f sao bằng âm năm. "
            "Khi ta nới lỏng sang đoạn liên tục từ không đến một, đường mục tiêu trượt sâu xuống đỉnh quy hoạch tuyến tính một, không phẩy năm, đạt cận dưới âm bảy. "
            "Khoảng cách giữa âm năm và âm bảy bằng hai chính là khoảng cách nguyên.",
        ),
        (
            "s2_exact_circle",
            43.8,
            84.5,
            "Đôi khi phép nới lỏng không chỉ cho cận dưới, mà còn tìm ra đúng nghiệm của bài toán gốc. Đó gọi là nới lỏng chặt! "
            "Xét ví dụ hai: cực tiểu hóa âm x một trừ x hai trên đường tròn rỗng x một bình cộng x hai bình bằng hai. "
            "Đây là ràng buộc đẳng thức phi lồi nên rất khó xử lý trực tiếp. "
            "Ta nới lỏng dấu bằng thành dấu nhỏ hơn hoặc bằng hai, biến đường tròn rỗng thành cả hình tròn đặc hoàn toàn lồi. "
            "Khi quét hàm mục tiêu âm x một trừ x hai, nó đẩy nghiệm trượt sát ra biên tại điểm một, một với giá trị âm hai. "
            "Vì một bình cộng một bình bằng đúng hai, nghiệm nới lỏng này thỏa mãn tập gốc, nên nó chính là nghiệm tối ưu tuyệt đối!",
        ),
        (
            "s3_monotonicity",
            86.8,
            123.5,
            "Một tính chất cơ bản nhưng cực kỳ quan trọng của nới lỏng là tính đơn điệu khi mở rộng tập khả thi. "
            "Nếu ta mở rộng tập khả thi gốc C thành tập C ngã lớn hơn, tức là C là tập con của C ngã, "
            "thì bài toán mới được tự do tìm kiếm trên một vùng rộng hơn. "
            "Do đó, giá trị cực tiểu của bài toán nới lỏng luôn nhỏ hơn hoặc bằng giá trị cực tiểu gốc. "
            "Nguyên lý đơn giản này đứng sau hàng loạt ứng dụng nổi tiếng trong khoa học dữ liệu như thay chuẩn đếm l không bằng l một trong hồi quy Lasso, hay thay hạng ma trận bằng chuẩn hạt nhân.",
        ),
        (
            "s4_3d_tilted",
            125.8,
            160.0,
            "Quan sát hình học ba chiều của ví dụ nới lỏng chặt vừa rồi: "
            "vành tròn màu đỏ ở đáy là đường tròn gốc x một bình cộng x hai bình bằng hai bị rỗng bên trong. "
            "Phía trên là mặt phẳng nghiêng z bằng âm x một trừ x hai trải đều trên toàn bộ chiếc đĩa lồi. "
            "Vì hàm mục tiêu là tuyến tính nên không có cực tiểu nằm lơ lửng bên trong đĩa; điểm thấp nhất bắt buộc phải trượt ra mép biên và rơi đúng vào điểm một, một, âm hai trên vành tròn gốc.",
        ),
        (
            "s5_summary",
            162.6,
            184.2,
            "Tóm tắt bài học không bốn gạch không tám về nới lỏng lồi: "
            "thay tập C bằng tập lồi C ngã chứa C luôn đảm bảo giá trị tối ưu nới lỏng là cận dưới của bài toán gốc. "
            "Nếu nghiệm tối ưu của bài toán nới lỏng rơi đúng vào tập C ban đầu, phép nới lỏng là chặt và ta đã giải xong bài toán gốc. "
            "Hãy nhớ các phép nới lỏng kinh điển: từ không một sang đoạn không một, từ l không sang l một, và từ hạng ma trận sang chuẩn hạt nhân.",
        ),
    ],
    "opt-0409-convex-opt-applications.mp4": [
        (
            "s1_diff_clip",
            0.8,
            42.2,
            "Chào bạn! Ngày nay tối ưu lồi không chỉ đứng riêng lẻ mà còn được nhúng thẳng như một lớp ẩn bên trong mạng nơ-ron sâu. "
            "Để huấn luyện mạng, ta cần tính đạo hàm xuyên qua toán tử argmin. "
            "Hãy xét ví dụ đơn giản: x sao theo theta bằng cực tiểu trên đoạn không một của một phần hai x trừ theta tất cả bình, chính là hàm cắt ngưỡng clip theta trong đoạn không một. "
            "Khi theta nằm bên trong khoảng không một, chẳng hạn không phẩy bốn, nghiệm x sao bằng chính theta nên đạo hàm d x sao chia d theta bằng một. "
            "Nhưng khi theta vượt qua biên, chẳng hạn một phẩy tám, nghiệm bị kẹp cứng tại một nên đạo hàm bằng không, hoạt động y hệt hàm kích hoạt ReLU cắt trên.",
        ),
        (
            "s2_implicit_kkt",
            44.6,
            81.2,
            "Vậy với một bài toán tối ưu lồi tổng quát có hàng trăm biến, làm sao mạng PyTorch hay JAX lan truyền ngược mà không bị tràn bộ nhớ GPU? "
            "Thay vì lưu lại cả trăm bước lặp của bộ giải, các thư viện như cvxpylayers và JAXopt dùng định lý hàm ẩn trên hệ điều kiện K K T. "
            "Ở lượt xuôi, bộ giải tìm nghiệm x sao thỏa mãn hệ phương trình dừng F của x sao và theta bằng không. "
            "Ở lượt ngược, ta chỉ cần giải đúng một hệ phương trình tuyến tính duy nhất bằng nghịch đảo ma trận Jacobian của F theo x nhân với đạo hàm theo theta, giữ chi phí bộ nhớ ở mức hằng số O một.",
        ),
        (
            "s3_spo_theseus",
            83.6,
            121.2,
            "Một ứng dụng hiện đại khác là mô hình dự đoán rồi tối ưu, hay Smart Predict-then-Optimize, viết tắt là S P O cộng. "
            "Trong vận hành thực tế, hàm mất mát quyết định thật theo sai số dự đoán thường có dạng bậc thang nhảy cóc màu đỏ, khiến đạo hàm bằng không hầu như khắp nơi và không thể học bằng gradient descent. "
            "S P O cộng dùng kỹ thuật đối ngẫu để xây dựng một hàm thay thế lồi khả vi mượt mà màu xanh làm chặn trên cho mất mát thật. "
            "Còn nếu bài toán bên trong là phi lồi như định vị robot hay SLAM, thư viện Theseus giúp giải bằng Gauss-Newton khả vi.",
        ),
        (
            "s4_amortized_3d",
            123.6,
            158.0,
            "Cuối cùng là tối ưu hóa khấu hao, hay Amortized Optimization. "
            "Thay vì phải chạy bộ giải lặp từ đầu cho hàng triệu tham số theta một, theta hai khác nhau trong thời gian thực, "
            "ta huấn luyện một mạng nơ-ron học trực tiếp bề mặt ánh xạ nghiệm x mũ theo theta sao cho xấp xỉ thật sát nghiệm tối ưu x sao theo theta. "
            "Điểm hay là ta luôn có thể kiểm chứng chất lượng dự đoán ngay lập tức bằng cách đo phần dư K K T của nghiệm x mũ, đảm bảo tốc độ mili giây mà vẫn giữ chuẩn xác toán học.",
        ),
        (
            "s5_summary",
            160.4,
            182.0,
            "Khép lại bài không bốn gạch không chín với khuôn mẫu ba bước cho tối ưu khả vi: "
            "một là định nghĩa lớp trong bằng bài toán argmin theo tham số theta; "
            "hai là viết hệ điều kiện dừng K K T bằng không; "
            "ba là lấy vi phân ẩn chỉ với một hệ tuyến tính, tiêu tốn bộ nhớ O một. "
            "Từ cvxpylayers, JAXopt, Theseus đến tối ưu khấu hao và S P O cộng, tối ưu lồi đang là trái tim của học máy hiện đại.",
        ),
    ],
    "opt-0410-convex-opt-quiz.mp4": [
        (
            "s1_boundary_test",
            0.8,
            42.2,
            "Chào bạn! Trong bài trắc nghiệm chẩn đoán Chương bốn, có bốn cạm bẫy kinh điển mà sinh viên rất dễ mất điểm. "
            "Hãy bắt đầu với bẫy số hai bằng câu mẫu: cực tiểu hóa f bằng x một bình cộng x hai trên miền C gồm x một, x hai không âm và x một cộng x hai lớn hơn hoặc bằng một. "
            "Tại điểm x sao bằng không phẩy năm, không phẩy năm, vector gradient là một, một, hoàn toàn khác không! "
            "Nhiều bạn vội loại điểm này, nhưng đừng quên kiểm tra điều kiện tối ưu trên biên: "
            "tích vô hướng giữa gradient và y trừ x sao bằng y một cộng y hai trừ một, luôn lớn hơn hoặc bằng không với mọi y thuộc C. "
            "Vậy x sao chính là cực tiểu toàn cục với f sao bằng không phẩy bảy năm.",
        ),
        (
            "s2_trap_equality",
            44.6,
            82.2,
            "Bẫy số một nằm ở dạng chuẩn của bài toán tối ưu lồi, thường gặp ngay câu đầu tiên. "
            "Cho hàm x một bình cộng x hai bình trừ một là hàm lồi, vậy ràng buộc đẳng thức x một bình cộng x hai bình bằng một có tạo thành bài toán lồi không? "
            "Câu trả lời là không! Hãy nhìn hình bên trái: nếu nối hai điểm bất kỳ trên đường tròn, đoạn thẳng màu vàng lập tức chui vào vùng rỗng bên trong, nơi x một bình cộng x hai bình nhỏ hơn một. "
            "Ngược lại ở bên phải, chỉ có ràng buộc đẳng thức affine a chuyển vị x bằng b mới là một đường thẳng phẳng, giữ trọn mọi đoạn thẳng nằm trên tập khả thi.",
        ),
        (
            "s3_solution_set",
            84.6,
            122.3,
            "Bẫy số ba liên quan đến số lượng nghiệm tối ưu. "
            "Vì tập nghiệm X opt của một bài toán lồi luôn là một tập lồi, nên nó chỉ có thể rỗng, có đúng một nghiệm duy nhất, hoặc có vô số nghiệm tạo thành một vùng phẳng lồi như đường cong màu xanh lam đang hiện. "
            "Khi hàm mục tiêu là lồi chặt với ma trận Hessian xác định dương như đường màu xanh lục, bài toán có nhiều nhất một nghiệm duy nhất. "
            "Do đó, nếu thấy một đồ thị có đúng hai hố cực tiểu tách rời nhau như hình màu đỏ, hàm đó chắc chắn là hàm phi lồi.",
        ),
        (
            "s4_3d_paraboloid",
            124.5,
            158.8,
            "Nhìn lại câu hỏi mẫu vừa rồi trong không gian ba chiều để thấy rõ bản chất hình học: "
            "mặt cong paraboloid màu xanh lam f bằng x một bình cộng x hai vẫn tiếp tục dốc xuống về phía vùng x một cộng x hai nhỏ hơn một. "
            "Tuy nhiên, bức tường biên màu đỏ x một cộng x hai bằng một đã chặn đứng đường đi và giữ viên bi dừng lại ở tọa độ không phẩy năm, không phẩy năm, không phẩy bảy năm. "
            "Tại điểm tựa trên bức tường này, độ dốc theo phương tự do vẫn khác không, nhưng mọi bước đi hợp lệ vào trong miền C đều chỉ làm hàm tăng lên.",
        ),
        (
            "s5_summary",
            161.3,
            182.8,
            "Ghi nhớ checklist bốn bước để chinh phục mọi câu trắc nghiệm Chương bốn trong ba mươi giây: "
            "một, kiểm tra lồi với đẳng thức bắt buộc phải affine; "
            "hai, trên biên phải kiểm tra tích vô hướng gradient lớn hơn hoặc bằng không chứ không chỉ nhìn gradient bằng không; "
            "ba, tập nghiệm lồi không bao giờ có đúng hai nghiệm rời rạc; "
            "bốn, phân biệt rạch ròi giữa biến phụ affine tương đương và nới lỏng tập khả thi cho cận dưới.",
        ),
    ],
    "opt-0411-convex-opt-exercises.mp4": [
        (
            "s1_epigraph",
            0.8,
            40.2,
            "Chào bạn! Ở bài thực hành cuối Chương bốn, ta kết hợp toàn bộ kỹ thuật vừa học để giải quyết một bài toán thực tế vừa không trơn, vừa có nhiễu bất định. "
            "Mục tiêu là cực tiểu hóa tổng trị tuyệt đối của x một trừ hai cộng hai lần trị tuyệt đối của x hai cộng một. "
            "Vì hàm trị tuyệt đối có góc nhọn không khả vi tại không, bước một ta đưa vào hai biến phụ epigraph t một và t hai. "
            "Mỗi bất đẳng thức trị tuyệt đối nhỏ hơn hoặc bằng t tách thành hai bất đẳng thức tuyến tính, biến mục tiêu thành hàm tuyến tính mượt t một cộng hai t hai, với các đường mức hình thoi co dần về tâm tối ưu hai, âm một.",
        ),
        (
            "s2_robust_cs",
            42.4,
            82.8,
            "Bước hai là xử lý ràng buộc bền vững chứa vô hạn ràng buộc: a không cộng u chuyển vị nhân x nhỏ hơn hoặc bằng ba với mọi nhiễu u có chuẩn l hai nhỏ hơn hoặc bằng không phẩy năm, biết a không bằng một, một. "
            "Áp dụng bất đẳng thức Cô-si Soác, trường hợp xấu nhất xảy ra khi u cùng hướng với x, biến vô hạn ràng buộc thành đúng một bất đẳng thức nón bậc hai: x một cộng x hai cộng không phẩy năm chuẩn x nhỏ hơn hoặc bằng ba. "
            "Trên hình, khi u xoay ba trăm sáu mươi độ, các nửa mặt phẳng màu đỏ cắt ra miền lồi cong mượt. "
            "Tại x sao hai, âm một, vế trái bằng một cộng không phẩy năm căn năm xấp xỉ hai phẩy một một tám, nhỏ hơn ba nên hoàn toàn khả thi.",
        ),
        (
            "s3_pareto_sensitivity",
            85.2,
            121.8,
            "Bước ba kết nối trực tiếp bài tập số ba về độ nhạy và bài tập số sáu về tối ưu đa mục tiêu. "
            "Khi vế phải b của ràng buộc thay đổi một lượng nhỏ, đạo hàm giá trị tối ưu theo b bằng đúng âm lamda sao, tức là giá bóng của tài nguyên tại điểm đó. "
            "Còn trong bài toán danh mục đầu tư Markowitz, ta cực tiểu hóa phương sai x chuyển vị Sigma x với điều kiện lợi suất kỳ vọng lớn hơn hoặc bằng r. "
            "Khi quét mức lợi suất mục tiêu r tăng dần, ta vẽ nên đường cong màu xanh gọi là biên hiệu quả Pareto, nơi không tồn tại danh mục nào tốt hơn đồng thời cả rủi ro lẫn lợi suất.",
        ),
        (
            "s4_socp_cone",
            124.2,
            158.6,
            "Quan sát hình học ba chiều của ràng buộc bền vững vừa tìm được: "
            "nón bậc hai chuẩn K gồm các cặp u và t sao cho chuẩn l hai của u nhỏ hơn hoặc bằng t tạo thành một chiếc phễu lồi tự đối ngẫu tuyệt đẹp trong không gian. "
            "Ràng buộc không phẩy năm chuẩn x nhỏ hơn hoặc bằng ba trừ x một trừ x hai thực chất chỉ là một lát cắt tuyến tính đi qua chiếc nón này. "
            "Điểm nghiệm tối ưu hai, âm một nằm gọn bên trong vùng an toàn của nón, và các bài toán nón bậc hai như thế này được giải cực nhanh bằng phương pháp điểm trong trong thời gian đa thức.",
        ),
        (
            "s5_summary",
            161.0,
            182.6,
            "Tổng kết quy trình bốn bước giải bài tập Chương bốn: "
            "một là chuẩn hóa các hàm cực đại, trị tuyệt đối bằng biến phụ epigraph; "
            "hai là kiểm định tính lồi và điều kiện K K T cùng tập ràng buộc tích cực; "
            "ba là đọc độ nhạy trừ lamda sao để định giá tài nguyên biên; "
            "và bốn là dùng bất đẳng thức Cô-si Soác để chuyển bất định cầu thành ràng buộc nón bậc hai S O C P.",
        ),
    ],
}
