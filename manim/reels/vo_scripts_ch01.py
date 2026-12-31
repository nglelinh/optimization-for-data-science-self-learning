"""Vietnamese narration scripts (VieNeu-TTS) for all 8 Chapter 01 Manim reels."""

# Each entry maps MP4 filename -> list of (sid, start_sec, max_end_sec, spoken_text).
# All math symbols are spelled out naturally in spoken Vietnamese.

VO_SCRIPTS = {
    "convex-vs-nonconvex_vi.mp4": [
        (
            "s1_convex_myth",
            0.5,
            12.4,
            "Quan niệm cũ cho rằng bài toán tuyến tính thì dễ còn phi tuyến thì khó. "
            "Thực tế, ranh giới thực sự nằm giữa lồi và không lồi: "
            "với bài toán lồi, mọi cực tiểu địa phương đều chính là cực tiểu toàn cục!",
        ),
        (
            "s2_convex_arch",
            13.3,
            27.8,
            "Một bài toán tối ưu lồi chuẩn gồm hàm mục tiêu f không lồi, "
            "các ràng buộc bất đẳng thức f i nhỏ hơn hoặc bằng không với f i lồi, "
            "và ràng buộc đẳng thức phải là hàm a-phin. "
            "Nhờ đó tập khả thi luôn lồi và giải cực nhanh chỉ trong vài chục bước điểm trong.",
        ),
    ],
    "opt-0100-intro-optimization.mp4": [
        (
            "s1_convex_bowl",
            1.2,
            36.8,
            "Chào mừng bạn đến với Chương một, bài mở đầu về tối ưu hóa lồi! "
            "Như nhà toán học Rockafellar từng khẳng định năm một nghìn chín trăm chín mươi ba, "
            "ranh giới thực sự giữa bài toán dễ và khó không phải tuyến tính hay phi tuyến, mà là lồi và không lồi. "
            "Hãy nhìn chiếc bát parabol f một x bằng x trừ hai tất cả bình phương. "
            "Đạo hàm bậc hai luôn bằng hai, dương ở mọi nơi. "
            "Dù thả bóng từ bên trái tại âm một hay bên phải tại dương năm, "
            "cả hai đều trượt thẳng về đúng một đáy toàn cục duy nhất là x sao bằng hai.",
        ),
        (
            "s2_nonconvex_trap",
            38.5,
            80.8,
            "Bây giờ hãy xem điều gì xảy ra với một hàm không lồi: "
            "f hai x bằng một phần tư x mũ bốn trừ một phần ba x mũ ba trừ x bình phương. "
            "Hàm này có ba điểm dừng tại âm một, không và hai. "
            "Nếu ta thả viên bi đỏ từ x không bằng âm hai, nó lăn xuống và mắc kẹt vĩnh viễn tại đáy nông âm một, "
            "với giá trị âm năm phần mười hai, tức khoảng âm không phẩy bốn hai. "
            "Trong khi đó, viên bi xanh xuất phát từ không phẩy bốn lăm lại vượt qua được sườn dốc, "
            "chạm tới đáy toàn cục thực sự tại x bằng hai, sâu âm tám phần ba, "
            "tức sâu gấp sáu phẩy bốn lần chiếc bẫy địa phương kia!",
        ),
        (
            "s3_erm",
            82.5,
            120.8,
            "Trong học máy, hầu hết bài toán huấn luyện đều quy về khuôn mẫu tối thiểu hóa rủi ro thực nghiệm có điều chuẩn: "
            "tìm w để tối thiểu hóa tổng mất mát dữ liệu L w cộng lambda nhân R w. "
            "Đường xanh dương là hàm mất mát L w có đáy tại hai phẩy bốn. "
            "Khi ta tăng hệ số phạt lambda của thành phần điều chuẩn màu tím, "
            "đường tổng màu vàng sẽ dịch chuyển điểm cực tiểu w sao theo công thức hai phẩy bốn chia cho một cộng lambda. "
            "Chính tính lồi giúp nghiệm thay đổi mượt mà và dự đoán được hoàn toàn.",
        ),
        (
            "s4_hierarchy",
            122.5,
            160.8,
            "Cuối cùng, hãy quan sát bản đồ phân cấp năm họ bài toán tối ưu lồi kinh điển, mở rộng dần từ trong ra ngoài. "
            "Ở lõi trong cùng là bình phương tối thiểu và quy hoạch tuyến tính, hai lớp nhanh và phổ biến nhất. "
            "Bao bọc bên ngoài là quy hoạch bậc hai, dùng cho danh mục Markowitz và máy vector hỗ trợ. "
            "Tiếp đến là quy hoạch nón bậc hai cho các bài toán bền vững, "
            "và lớp tổng quát nhất ở ngoài cùng là quy hoạch bán xác định trên nón ma trận. "
            "Tất cả đều giải được hiệu quả trong thời gian đa thức.",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Tóm lại năm ý cốt lõi của bài học mở đầu: "
            "mỗi bài toán gồm biến, mục tiêu và ràng buộc; "
            "hàm lồi đảm bảo mọi đáy địa phương là đáy toàn cục; "
            "hàm không lồi dễ sập bẫy nông; "
            "học máy là cân bằng giữa mất mát và điều chuẩn; "
            "và năm họ bài toán lồi xếp lồng nhau từ bình phương tối thiểu tới bán xác định.",
        ),
    ],
    "opt-0101-optimization-problems.mp4": [
        (
            "s1_standard_form",
            1.2,
            36.8,
            "Chào bạn, ở bài học không một gạch không một, ta sẽ giải phẫu dạng chuẩn của mọi bài toán tối ưu hóa. "
            "Khi dịch một câu chuyện thực tế sang toán học, ta luôn thu được ba mảnh ghép: "
            "vector biến quyết định x mà ta toàn quyền điều chỉnh, "
            "hàm mục tiêu f không x cần tối thiểu hóa, lưu ý nếu muốn cực đại hóa u thì chỉ cần tối thiểu hóa trừ u, "
            "và miền khả thi C gồm các điểm thỏa mãn mọi bất đẳng thức g i nhỏ hơn hoặc bằng không cùng các đẳng thức h j bằng không. "
            "Khi đường mức của f không thu hẹp dần và chạm miền C, điểm tiếp xúc chính là nghiệm tối ưu x sao.",
        ),
        (
            "s2_cost_example",
            38.5,
            82.8,
            "Hãy xét ví dụ phân bổ chi phí ngay trong bài học: "
            "tối thiểu hóa ba x một cộng hai x hai, với điều kiện tổng x một cộng x hai lớn hơn hoặc bằng năm, "
            "x một tối thiểu một tấn và x hai tối thiểu hai tấn. "
            "Khi đưa về dạng chuẩn nhỏ hơn hoặc bằng không, miền khả thi màu xanh ngọc là một đa giác mở lên trên với hai đỉnh đáy là A tọa độ một bốn và B tọa độ ba hai. "
            "Bây giờ hãy hạ dần đường chi phí màu vàng từ hai mươi xuống: "
            "tại mười ba đường đi qua đỉnh B, nhưng ta vẫn hạ tiếp được tới mười một ngay tại đỉnh A một bốn. "
            "Vậy nghiệm tối ưu duy nhất là x sao bằng một bốn, chi phí p sao bằng mười một triệu!",
        ),
        (
            "s3_implicit_dom",
            84.5,
            120.8,
            "Một chi tiết cực kỳ hay bị bỏ sót khi mô hình hóa là ràng buộc ngầm từ miền xác định chung D. "
            "Xét bài toán trông rất đơn giản: tối thiểu hóa lô-ga-rít tự nhiên của x, không hề viết kèm điều kiện nào. "
            "Tuy nhiên, vì hàm lô-ga-rít chỉ xác định với số dương, nên tồn tại sẵn một ràng buộc ngầm là x lớn hơn không, "
            "tạo thành bức tường cấm màu đỏ chặn toàn bộ nửa trái x nhỏ hơn hoặc bằng không. "
            "Và khi ta cho x tiến sát về không từ bên phải, giá trị hàm tụt sâu xuống âm vô cùng, tức bài toán không bị chặn dưới.",
        ),
        (
            "s4_outcomes",
            122.5,
            160.8,
            "Khi giải một bài toán tối ưu bất kỳ, luôn phân biệt rạch ròi giá trị tối ưu p sao và tập nghiệm tối ưu X opt. "
            "Có đúng bốn kịch bản có thể xảy ra: "
            "Thứ nhất, có nghiệm tối ưu duy nhất x sao như đáy parabol. "
            "Thứ hai, có vô số nghiệm cùng đạt một mức p sao, tạo thành cả một đoạn đáy phẳng. "
            "Thứ ba, các ràng buộc mâu thuẫn khiến miền khả thi rỗng, gọi là vô nghiệm, khi đó ta quy ước p sao bằng dương vô cùng. "
            "Và thứ tư, hàm giảm mãi không đáy, gọi là không bị chặn dưới, với p sao bằng âm vô cùng.",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Ghi nhớ năm điểm then chốt của bài không một gạch không một: "
            "luôn viết bài toán về dạng chuẩn tối thiểu hóa; "
            "cực đại hóa luôn đổi được bằng dấu trừ; "
            "kiểm tra kỹ miền xác định ngầm; "
            "tại nghiệm ví dụ một bốn có hai ràng buộc chặt và một ràng buộc lỏng; "
            "và phân biệt đủ bốn kịch bản nghiệm cùng giá trị p sao.",
        ),
    ],
    "opt-0103-goals-topics.mp4": [
        (
            "s1_tiers",
            1.2,
            36.8,
            "Khóa học này không dạy bạn bấm nút chạy một hộp đen thuật toán, "
            "mà rèn luyện tư duy nhìn xuyên cấu trúc toán học qua ba tầng năng lực từ Chương hai tới Chương hai mươi chín. "
            "Tầng một là nhận diện và mô hình hóa: chuyển các hàm như chuẩn lờ một hay tổng biến phân về dạng lồi chuẩn. "
            "Tầng hai là lý thuyết và đối ngẫu: nắm vững điều kiện K K T và hàm liên hợp để chứng minh nghiệm tối ưu. "
            "Và tầng ba là trọng tâm thuật toán: chọn đúng vũ khí như phương pháp điểm trong, gần kề hay A D M M cho từng bài toán.",
        ),
        (
            "s2_tv_1d",
            38.5,
            84.8,
            "Để thấy rõ sức mạnh của cấu trúc, hãy giải tay bài toán khử nhiễu tổng biến phân một chiều trên tín hiệu ba điểm y bằng không, ba, không. "
            "Hàm mục tiêu cân bằng giữa độ bám dữ liệu bình phương và tổng độ nhảy tuyệt đối giữa các điểm kề nhau nhân hệ số lambda. "
            "Nhờ tính đối xứng, hai đầu mút x một và x ba luôn bằng lambda, còn đỉnh giữa x hai bằng ba trừ hai lambda. "
            "Khi tăng lambda lên không phẩy năm, tín hiệu được làm mượt thành không phẩy năm, hai, không phẩy năm, đưa hàm mục tiêu giảm từ ba xuống còn hai phẩy hai lăm. "
            "Và khi lambda chạm một, cả ba điểm ép phẳng hoàn toàn về một, một, một!",
        ),
        (
            "s3_algo_race",
            86.5,
            126.8,
            "Bây giờ hãy nâng lên bài toán khử nhiễu ảnh hai chiều bằng Fused Lasso và xem cuộc đua giữa ba thuật toán trên cùng một hàm mục tiêu. "
            "Thuật toán A D M M chuyên biệt biết tách biến thông minh nên chỉ cần đúng hai mươi vòng lặp đã đạt ảnh sắc nét một trăm phần trăm! "
            "Trong khi đó, hạ dốc gần kề phải chạy tới một nghìn vòng lặp mà đường biên vẫn còn mờ nhiễu, "
            "còn hạ dốc theo tọa độ mất tới mười nghìn chu kỳ mới nhích gần tới nghiệm. "
            "Hiểu cấu trúc giúp ta nhanh hơn năm mươi đến năm trăm lần!",
        ),
        (
            "s4_choose_algo",
            128.5,
            160.8,
            "Từ cuộc đua đó ta rút ra quy tắc chọn vũ khí tối ưu: không có một thuật toán vạn năng cho mọi bài toán. "
            "Nếu hàm trơn, cỡ vừa và cần độ chính xác cực cao, hãy dùng phương pháp Newton hoặc điểm trong. "
            "Nếu có thành phần không trơn như Lasso lờ một, hãy dùng hạ dốc gần kề hoặc Fista. "
            "Nếu tách được cấu trúc khối như ảnh hai chiều, A D M M là nhà vô địch. "
            "Còn với mô hình trí tuệ nhân tạo tỷ tham số hiện nay, ta dùng S G D, Adam W và học liên kết FedAvg.",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Tổng kết bài không một gạch không ba: "
            "ba tầng năng lực đi từ nhận diện, đối ngẫu tới thuật toán; "
            "bài toán tổng biến phân một chiều cho thấy cơ chế làm phẳng từng mảnh khi tăng lambda; "
            "khử nhiễu ảnh hai chiều minh họa sức mạnh vượt trội của A D M M; "
            "và toàn khóa học sẽ nối liền lý thuyết cổ điển với các bộ tối ưu hiện đại năm hai nghìn không trăm hai mươi sáu.",
        ),
    ],
    "opt-0104-convex-history.mp4": [
        (
            "s1_waves",
            1.2,
            36.8,
            "Hành trình hơn một thế kỷ của tối ưu hóa lồi diễn ra qua ba làn sóng lớn. "
            "Từ đầu thế kỷ hai mươi đến năm một nghìn chín trăm bảy mươi, Minkowski, Kantorovich, von Neumann cùng Kuhn và Tucker đặt nền móng hình học lồi và điều kiện K K T. "
            "Làn sóng thứ hai bùng nổ từ cột mốc Simplex năm một nghìn chín trăm bốn bảy của Dantzig, "
            "tiếp nối bởi thuật toán Ellipsoid năm một nghìn chín trăm bảy chín, "
            "bước ngoặt điểm trong năm một nghìn chín trăm tám tư của Karmarkar, "
            "và lý thuyết hàm tự điều hòa của Nesterov và Nemirovski năm một nghìn chín trăm chín tư.",
        ),
        (
            "s2_simplex_ipm",
            38.5,
            78.8,
            "Hãy nhìn sự khác biệt triết lý giữa hai huyền thoại giải quy hoạch tuyến tính trên một đa diện. "
            "Thuật toán Simplex của Dantzig di chuyển dọc theo các cạnh biên, nhảy từ đỉnh này sang đỉnh khác. "
            "Trong thực tế nó rất nhanh, nhưng ở những đa diện ác ý nhất nó có thể phải đi qua số đỉnh tăng theo hàm mũ. "
            "Ngược lại, phương pháp điểm trong của Karmarkar khởi đầu từ sâu bên trong lòng đa diện, "
            "uốn mình mượt mà theo đường trung tâm để tiến thẳng về đỉnh tối ưu x sao, "
            "với bảo chứng độ phức tạp đa thức chặt chẽ.",
        ),
        (
            "s3_central_path",
            80.5,
            126.8,
            "Cơ chế kỳ diệu của đường trung tâm được minh họa rõ qua bài toán tối thiểu hóa x với x lớn hơn hoặc bằng không. "
            "Ta dựng một bức tường rào chắn lô-ga-rít: tối thiểu hóa t nhân x trừ lô-ga-rít tự nhiên của x. "
            "Bức tường này tăng vọt ra vô cùng khi x tiến sát về không, giữ nghiệm luôn an toàn ở miền dương. "
            "Lấy đạo hàm bằng không ta giải chính xác được x sao theo t luôn bằng một chia t. "
            "Khi tăng dần tham số t từ một lên mười rồi một nghìn, điểm tối ưu lướt mượt từ một xuống không phẩy một rồi không phẩy không không một, "
            "và sai số đối ngẫu luôn chính xác bằng một chia t!",
        ),
        (
            "s4_applications",
            128.5,
            160.8,
            "Từ thập niên một nghìn chín trăm chín mươi đến nay, khi lý thuyết tự điều hòa gặp sức mạnh phần cứng và phần mềm như C V X, tối ưu lồi bùng nổ khắp mọi ngành kỹ thuật. "
            "Trong điều khiển dự báo mô hình, nó tính quỹ đạo hạ cánh chính xác cho tên lửa tái sử dụng. "
            "Trong y tế, giải thuật lờ một rút ngắn thời gian chụp ảnh cộng hưởng từ M R I. "
            "Trong viễn thông năm G, quy hoạch nón bậc hai định dạng chùm sóng ăng-ten, "
            "và trong trí tuệ nhân tạo, nó là động cơ phía sau mọi mạng nơ-ron quy mô lớn.",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Tóm tắt bài lịch sử không một gạch không bốn: "
            "nền móng dựng từ nửa đầu thế kỷ hai mươi; "
            "Simplex năm một nghìn chín trăm bốn bảy đi dọc biên đa diện; "
            "Ellipsoid và điểm trong đưa bài toán lồi vào lớp đa thức; "
            "hàm rào chắn lô-ga-rít cho đường trung tâm có sai số một chia t; "
            "và ngày nay tối ưu lồi hiện diện từ tên lửa, ảnh y tế tới trí tuệ nhân tạo.",
        ),
    ],
    "opt-0105-applications-recent.mp4": [
        (
            "s1_chinchilla",
            1.2,
            44.8,
            "Bài học không một gạch không năm đưa ta đến ba mặt trận tối ưu hóa nóng bỏng nhất trong trí tuệ nhân tạo giai đoạn hai nghìn không trăm hai hai đến hai nghìn không trăm hai sáu. "
            "Mặt trận đầu tiên là định luật tỷ lệ Chinchilla của DeepMind. "
            "Với một ngân sách tính toán cố định sáu nhân N nhân D bằng C, làm sao chia cho số tham số N và số token dữ liệu D để mất mát thấp nhất? "
            "Với ngân sách sáu nhân mười mũ mười tám phép tính, tỷ lệ vàng D sao bằng hai mươi lần N sao cho nghiệm tối ưu khoảng hai trăm hai mươi bốn triệu tham số và bốn phẩy bốn bảy tỷ token. "
            "Trượt khỏi điểm này sang mô hình chín trăm triệu tham số nhưng thiếu dữ liệu sẽ làm hàm mất mát tăng vọt!",
        ),
        (
            "s2_spo_plus",
            46.5,
            88.8,
            "Mặt trận thứ hai là bài toán Dự báo rồi Tối ưu, với hàm thay thế lồi S P O cộng của Elmachtoub và Grigas. "
            "Thông thường, ta dự báo vector chi phí c mũ rồi đưa vào bài toán quy hoạch tuyến tính trên đa diện Z. "
            "Hãy nhìn mũi tên dự báo: dù sai số bình phương nhỏ, nếu hướng dự báo băng qua ranh giới nón tối ưu, nghiệm lập tức nhảy sang đỉnh sai màu đỏ! "
            "Ngược lại, một dự báo có sai số bình phương lớn hơn nhưng nằm đúng góc nón màu xanh lá lại cho quyết định tối ưu hoàn hảo. "
            "S P O cộng thay hàm mất mát quyết định rời rạc đó bằng một chặn trên lồi trơn để huấn luyện đầu cuối.",
        ),
        (
            "s3_fairness",
            90.5,
            130.8,
            "Mặt trận thứ ba là công bằng thuật toán theo khung Fairlearn. "
            "Thay vì sửa dữ liệu cảm tính, các nhà nghiên cứu biến sự công bằng thành một ràng buộc toán học chặt chẽ: "
            "tối thiểu hóa sai số phân loại sao cho chênh lệch tỷ lệ được chọn giữa hai nhóm nhân khẩu học không vượt quá ngưỡng epsilon. "
            "Khi ta siết dần ngưỡng epsilon từ không phẩy ba không xuống không phẩy không bốn, "
            "miền khả thi màu xanh thu hẹp lại, buộc bộ phân loại tối ưu phải trượt dọc theo đường biên Pareto, "
            "hiển thị rõ sự đánh đổi giữa độ công bằng và sai số.",
        ),
        (
            "s4_four_questions",
            132.5,
            160.8,
            "Dù bài báo trí tuệ nhân tạo mới có phức tạp đến đâu, bạn luôn có thể giải mã nó ngay bằng bốn câu hỏi vàng của Chương một: "
            "Một, biến quyết định thực sự là gì, như N và D hay trọng số mô hình? "
            "Hai, hàm mục tiêu gốc và hàm thay thế họ đang tối ưu là gì? "
            "Ba, tập khả thi C mang những ràng buộc tài nguyên hay công bằng nào? "
            "Và bốn, bài toán đó có lồi hay có thể quy về các bài toán con lồi hay không?",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Khép lại bài không một gạch không năm: "
            "Chinchilla tối ưu hóa phân bổ tham số và dữ liệu theo tỷ lệ vàng hai mươi lần; "
            "S P O cộng dùng hàm thay thế lồi để dự báo phục vụ đúng quyết định cuối cùng; "
            "Fairlearn mô hình hóa công bằng thành ràng buộc epsilon; "
            "và bốn câu hỏi Chương một chính là chìa khóa đọc hiểu mọi nghiên cứu hiện đại.",
        ),
    ],
    "opt-0106-quiz-review.mp4": [
        (
            "s1_three_gates",
            1.2,
            36.8,
            "Trước khi làm hai mươi lăm câu trắc nghiệm ở bài không một gạch không sáu, hãy nạp ngay phản xạ năm giây với ba chốt kiểm tra tính lồi. "
            "Chốt một: hàm mục tiêu phải là tối thiểu hóa hàm lồi, hoặc cực đại hóa hàm lõm. "
            "Chốt hai: mọi ràng buộc bất đẳng thức dạng g i x nhỏ hơn hoặc bằng không phải có g i là hàm lồi; nếu đề ghi lớn hơn hoặc bằng không thì vế trái phải là hàm lõm. "
            "Và chốt ba cực kỳ hay gài bẫy: mọi ràng buộc đẳng thức h j x bằng không bắt buộc phải là hàm a-phin, tức bậc nhất!",
        ),
        (
            "s2_traps_abc",
            38.5,
            84.8,
            "Hãy kiểm chứng ngay ba bài toán bẫy A, B, C kinh điển trong đề trắc nghiệm. "
            "Bài toán A chỉ có các biểu thức bậc nhất nên là quy hoạch tuyến tính, chắc chắn lồi. "
            "Nhưng hãy nhìn cặp B và C: chỉ khác đúng một dấu đảo chiều mà kết quả trái ngược hoàn toàn! "
            "Ở bài B, x một bình cộng x hai bình lớn hơn hoặc bằng một là vùng bên ngoài một lỗ tròn rỗng ở tâm. "
            "Lấy hai điểm một không và âm một không đều nằm trong tập, nhưng trung điểm không không lại rơi lọt vào lỗ rỗng, nên B không lồi! "
            "Ngược lại, bài C nhỏ hơn hoặc bằng một là chiếc đĩa tròn đặc ruột, mọi đoạn thẳng nối hai điểm đều nằm gọn bên trong nên hoàn toàn lồi.",
        ),
        (
            "s3_epigraph_abs",
            86.5,
            124.8,
            "Một bẫy lý thuyết kinh điển nữa ở câu sáu, câu bảy và câu hai mươi hai: hàm giá trị tuyệt đối của x có góc nhọn tại không, không khả vi, vậy có lồi không? "
            "Câu trả lời là có! Tính khả vi không phải điều kiện bắt buộc để hàm lồi. "
            "Nhìn hình học, bất kỳ dây cung nào nối hai điểm trên đồ thị chữ V đều nằm phía trên hoặc trùng với đồ thị. "
            "Hơn nữa, biểu đồ trên tức tập các điểm t lớn hơn hoặc bằng trị tuyệt đối x tạo thành một chiếc nón chữ V đặc ruột, là tập lồi. "
            "Quy tắc vàng: một hàm lồi khi và chỉ khi biểu đồ trên của nó là tập lồi.",
        ),
        (
            "s4_quiz_calc",
            126.5,
            160.8,
            "Cuối cùng là mẹo giải nhanh các câu tính toán cuối bộ trắc nghiệm. "
            "Ở câu hai mươi mốt, tối thiểu hóa x bình cộng bốn x cộng ba, chỉ cần lấy đạo hàm hai x cộng bốn bằng không là ra ngay x sao bằng âm hai và giá trị âm một. "
            "Còn ở câu hai mươi bốn và hai mươi lăm: tối thiểu hóa x bình cộng y bình trên đoạn thẳng x cộng y bằng một ở góc phần tư thứ nhất. "
            "Hãy tưởng tượng đường tròn tâm gốc tọa độ nở bán kính dần ra: nó chạm tiếp tuyến đoạn thẳng đúng tại trung điểm không phẩy năm, không phẩy năm, cho giá trị tối ưu p sao bằng không phẩy năm!",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Ôn lại năm bí kíp trắc nghiệm Chương một: "
            "thuộc lòng ba chốt mục tiêu, bất đẳng thức và đẳng thức a-phin; "
            "cảnh giác bẫy đảo dấu tạo lỗ rỗng không lồi; "
            "nhớ rằng hàm trị tuyệt đối vẫn lồi dù có góc nhọn nhờ biểu đồ trên lồi; "
            "nắm chắc cách tính nhanh câu hai mươi mốt và hai mươi lăm; "
            "và chúc bạn chinh phục trọn vẹn bộ đề bên dưới!",
        ),
    ],
    "opt-0107-practical-exercises.mp4": [
        (
            "s1_gp_log",
            1.2,
            46.8,
            "Khép lại Chương một với bài tập thực hành không một gạch không bảy, chúng ta cùng khám phá phép phù phép đổi biến trong quy hoạch hình học. "
            "Xét bài toán gốc không lồi chuẩn: tối thiểu hóa một chia cho tích x y với ràng buộc x cộng hai y nhỏ hơn hoặc bằng bốn, và x, y dương. "
            "Phép màu bắt đầu khi ta đặt u bằng lô-ga-rít tự nhiên của x và v bằng lô-ga-rít tự nhiên của y. "
            "Khi đó mục tiêu biến thành tối thiểu hóa trừ u trừ v, hoàn toàn tuyến tính! "
            "Còn ràng buộc biến thành hàm log sum exp, một hàm lồi chuẩn xác! "
            "Trên cả hai không gian song hành, điểm chạy đều hội tụ về x sao bằng hai, y sao bằng một, tức p sao bằng không phẩy năm.",
        ),
        (
            "s2_huber_ols",
            48.5,
            88.8,
            "Sang bài tập hai, ta đối đầu với bài toán hồi quy khi dữ liệu bị nhiễm điểm ngoại lai nặng. "
            "Hãy nhìn bốn điểm trắng thẳng hàng đi lên đều đặn, nhưng điểm thứ năm tại x bằng năm lại rơi tụt xuống y bằng không phẩy bốn. "
            "Phương pháp bình phương tối thiểu thông thường phạt bình phương sai số nên bị điểm ngoại lai kéo gục đường hồi quy màu đỏ xuống thấp. "
            "Ngược lại, hàm mất mát Huber vẫn phạt bậc hai quanh tâm nhưng chuyển sang phạt tuyến tính khi sai số vượt ngưỡng M. "
            "Nhờ vậy bài toán vẫn lồi hoàn toàn mà đường hồi quy xanh ngọc vẫn bám sát xu hướng thật một cách bền vững!",
        ),
        (
            "s3_markowitz",
            90.5,
            126.8,
            "Bài tập bốn đưa ta vào bài toán quản lý danh mục đầu tư kinh điển của Markowitz. "
            "Ta cần tối thiểu hóa phương sai danh mục dạng bậc hai x chuyển vị nhân ma trận hiệp phương sai Sigma nhân x, "
            "với ràng buộc lợi suất kỳ vọng đạt ít nhất r, tổng tỷ trọng bằng một và không bán khống. "
            "Vì ma trận hiệp phương sai xác định dương nên đây là bài toán quy hoạch bậc hai lồi. "
            "Khi tăng dần mức lợi suất mục tiêu r, điểm tối ưu màu vàng trượt dọc lên nhánh trên hình hyperbol gọi là đường biên hiệu quả, "
            "phản ánh sự đánh đổi tất yếu giữa lợi suất và rủi ro.",
        ),
        (
            "s4_robust_duality",
            128.5,
            160.8,
            "Cuối cùng là hai công cụ nâng cao ở bài tập bảy và mười: tối ưu hóa bền vững và lý thuyết đối ngẫu. "
            "Khi dữ liệu có sai số bất định, tập bất định hình hộp dẫn về quy hoạch tuyến tính nhưng khá bảo thủ, "
            "còn tập Ellipsoid dẫn về quy hoạch nón bậc hai cho phương án cân bằng hơn. "
            "Với cặp bài toán quy hoạch tuyến tính gốc p sao và đối ngẫu d sao, "
            "đối ngẫu yếu d sao nhỏ hơn hoặc bằng p sao luôn đúng, và khi khả thi chúng khép khoảng cách về đối ngẫu mạnh d sao bằng p sao!",
        ),
        (
            "s5_summary",
            162.5,
            185.0,
            "Vậy là bạn đã hoàn tất trọn vẹn tám bài của Chương một! "
            "Từ phép đổi biến logarit cho quy hoạch hình học, "
            "hồi quy Huber bền vững trước ngoại lai, "
            "đường biên hiệu quả Markowitz, "
            "tới tối ưu bền vững và đối ngẫu mạnh d sao bằng p sao. "
            "Hãy bắt tay vào code bài thực hành và sẵn sàng bước sang Chương hai về Tập Lồi!",
        ),
    ],
}
