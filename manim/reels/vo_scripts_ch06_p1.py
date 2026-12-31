"""Vietnamese narration scripts for Chapter 06 Part 1 (10 videos) using VieNeu-TTS."""

# Each key maps an MP4 filename to a list of (sid, start_sec, max_end_sec, spoken_text).
# All math symbols, numbers, and acronyms are written naturally in spoken Vietnamese.

VO_SCRIPTS = {
    "gd-step-sizes_vi.mp4": [
        (
            "s1_setup",
            1.2,
            17.5,
            "Chào bạn! Xét ví dụ f x y bằng một nửa của mười x bình cộng y bình. "
            "Hàm dốc theo x và thoải theo y, đạt cực tiểu tại gốc tọa độ. "
            "Độ cong lớn nhất Lờ bằng mười, nhỏ nhất mờ bằng một, nên số điều kiện káp-pa bằng Lờ chia mờ bằng mười."
        ),
        (
            "s2_theory",
            18.6,
            66.5,
            "Mỗi bước hạ gradient đi ngược hướng gradient một đoạn t, nên ở hàm này mỗi tọa độ chỉ nhân với một hệ số cố định: x nhân một trừ mười t, y nhân một trừ t. "
            "Muốn ổn định thì trị tuyệt đối của một trừ mười t phải nhỏ hơn một, tức là t nhỏ hơn hai chia Lờ bằng không phẩy hai. "
            "Tổng quát hơn, hàm f là Lờ trơn nếu gradient không đổi nhanh hơn Lờ lần khoảng cách. "
            "Hệ quả là bổ đề giảm: f luôn nằm dưới một parabol. Khi chọn t bằng một chia Lờ, mỗi bước bảo đảm f giảm ít nhất bình phương chuẩn gradient chia hai Lờ. "
            "Nếu f còn lồi, cộng dồn các bước giảm sẽ cho cận sai số giảm ít nhất như một trên k."
        ),
        (
            "s3_safe",
            68.0,
            115.8,
            "Bây giờ chạy thử với t bằng không phẩy một tám. "
            "Tọa độ x đổi dấu mỗi bước với hệ số âm không phẩy tám, còn y co lại không phẩy tám hai lần, nên quỹ đạo đi dích-dắc nhưng vẫn hội tụ. "
            "Chỉ sau ba mươi lăm bước, giá trị f đã nhỏ hơn một phần triệu giá trị ban đầu. "
            "Kiểm tra bổ đề giảm với t bằng một chia Lờ bằng không phẩy một: ngay bước đầu f giảm một phẩy ba không năm, lớn hơn mức bảo đảm không phẩy chín, và các bước sau đều như vậy. "
            "Với t bằng không phẩy một cần sáu mươi sáu bước. Cận một trên k khá dè dặt, vì hàm này còn lồi mạnh nên thực tế hội tụ nhanh hơn nhiều."
        ),
        (
            "s4_contrast",
            117.2,
            175.5,
            "Nếu chọn bước quá lớn, t bằng không phẩy hai một, x bị nhân âm một phẩy một mỗi bước, rời khỏi khung sau mười lăm bước và đến bước sáu mươi mốt thì f gấp mười nghìn lần ban đầu: phân kỳ hoàn toàn. "
            "Ngược lại, bước quá nhỏ không phẩy không hai thì an toàn nhưng y chỉ co không phẩy chín tám lần mỗi bước, mất tới ba trăm bốn mươi bước. "
            "Bước cố định tốt nhất là hai chia Lờ cộng mờ, tức khoảng không phẩy một tám hai, chỉ cần ba mươi lăm bước. "
            "Thử làm thung lũng hẹp hơn bằng cách đổi mười x bình thành một trăm x bình, káp-pa bằng một trăm: ngay cả bước tốt nhất cũng chỉ co không phẩy chín tám lần mỗi bước và cần ba trăm bốn mươi sáu bước. "
            "Bước t bị khóa bởi hướng dốc nhất nên hướng thoải đi rất chậm. Đó là lý do các chương sau cần tiền điều kiện, momentum hay Newton."
        ),
        (
            "s5_summary",
            176.8,
            194.8,
            "Ghi nhớ bốn ý chính: "
            "t lớn hơn hai chia Lờ thì phân kỳ; "
            "với hàm Lờ trơn và t bằng một chia Lờ, mỗi bước f giảm ít nhất bình phương chuẩn gradient chia hai Lờ; "
            "t quá nhỏ thì an toàn nhưng chậm; "
            "và tốc độ hội tụ do số điều kiện káp-pa quyết định."
        ),
    ],

    "opt-0600-gradient-descent-overview.mp4": [
        (
            "s1_1d_conv",
            1.2,
            42.0,
            "Chào bạn! Chào mừng đến với chương sáu về các thuật toán bậc nhất, mở đầu bằng phương pháp hạ gradient. "
            "Xét hàm một chiều f x bằng một nửa của x trừ bốn tất cả bình, có đạo hàm x trừ bốn và đáy tại x sao bằng bốn. "
            "Xuất phát từ x không bằng không với bước nhảy t bằng không phẩy năm: "
            "bước một ta nhảy tới hai, f giảm từ tám xuống còn hai; "
            "bước hai tới ba, f còn không phẩy năm; "
            "bước ba tới ba phẩy năm, f chỉ còn không phẩy một hai lăm, tiến rất êm về đáy."
        ),
        (
            "s2_diverge",
            43.8,
            84.0,
            "Nhưng điều gì xảy ra nếu ta chọn bước nhảy quá tham lam? "
            "Với hàm này, ngưỡng ổn định là t nhỏ hơn hai. Khi ta quét t vượt qua hai lên tới hai phẩy năm, thuật toán lập tức vọt qua đáy và phát nổ. "
            "Từ x không bằng không, bước một nhảy tuốt sang mười với f bằng mười tám; "
            "bước hai bật ngược về âm năm với f bằng bốn mươi phẩy năm; "
            "bước ba văng ra mười bảy phẩy năm và tiến thẳng ra vô cực."
        ),
        (
            "s3_2d_valley",
            85.8,
            126.0,
            "Chuyển sang không gian hai chiều với hàm thung lũng elip f x một x hai bằng một nửa của x một bình cộng sáu x hai bình, xuất phát từ ba phẩy hai, một phẩy tám. "
            "Vì độ cong theo hai trục chênh nhau sáu lần, với bước cố định t bằng không phẩy hai tám, quỹ đạo bị dội qua lại dích-dắc rất mạnh theo trục dốc x hai trong khi nhích từng chút dọc thung lũng x một. "
            "Bước tối ưu hai chia Lờ cộng mờ bằng hai phần bảy, hoặc dùng backtracking, giúp ổn định hơn nhiều."
        ),
        (
            "s4_3d_pillars",
            127.8,
            162.0,
            "Nhìn trong không gian ba chiều, hạ gradient giống như thả một viên bi lăn theo hướng âm gradient xuống đáy bát lồi. "
            "Toàn bộ chương sáu xoay quanh bốn trụ cột: "
            "một là bản chất xấp xỉ độ cong bằng một phần t nhân ma trận đơn vị; "
            "hai là ba cách chọn bước cố định, backtracking Armijo và exact line search; "
            "ba là tốc độ hội tụ ô lớn một trên k cho hàm Lờ trơn và ô lớn c mũ k cho hàm lồi mạnh."
        ),
        (
            "s5_summary",
            163.8,
            184.2,
            "Tóm lại cho bài mở đầu không sáu gạch không không: "
            "quy tắc cập nhật là x mới bằng x cũ trừ t nhân gradient của f; "
            "chọn t đúng thì hội tụ mượt mà, chọn t quá lớn thì dao động phân kỳ; "
            "tốc độ đạt ô lớn một trên k khi Lờ trơn và tăng vọt lên cấp số nhân ô lớn c mũ k khi có thêm lồi mạnh."
        ),
    ],

    "opt-0615-hessian-approximation.mp4": [
        (
            "s1_quadratic_model",
            1.2,
            41.0,
            "Chào bạn! Tại sao kích thước bước t trong hạ gradient lại quan trọng đến vậy? "
            "Câu trả lời nằm ở mô hình bậc hai: thực chất mỗi bước hạ gradient đang cực tiểu hóa một parabol xấp xỉ q t của y, trong đó ma trận Hessian thật bị thay bằng một phần t nhân ma trận đơn vị. "
            "Xét f y bằng hai y bình có đạo hàm bậc hai bằng bốn, đứng tại x bằng một. "
            "Khi t bằng không phẩy một, một phần t bằng mười lớn hơn bốn, parabol nằm trên f nên nhảy tới không phẩy sáu rất an toàn. "
            "Và khi t đúng bằng không phẩy hai lăm, một phần t bằng đúng bốn, parabol khớp khít một trăm phần trăm và rơi trúng đáy không chỉ sau một bước."
        ),
        (
            "s2_underestimate",
            42.8,
            83.0,
            "Ngược lại, hãy xem chuyện gì xảy ra khi t quá lớn, chẳng hạn t bằng không phẩy sáu. "
            "Lúc này độ cong giả định một phần t chỉ còn một phẩy sáu bảy, nhỏ hơn độ cong thật bằng bốn của hàm số. "
            "Parabol xấp xỉ bị tụt xuống nằm dưới đường cong f y, đánh lừa thuật toán rằng thung lũng rất phẳng để nhảy thật xa. "
            "Kết quả là x mới văng sang âm một phẩy bốn, làm giá trị hàm tăng vọt từ hai lên ba phẩy chín hai. "
            "Quy tắc vàng là cần một phần t lớn hơn hoặc bằng trị riêng lớn nhất của Hessian."
        ),
        (
            "s3_anisotropic",
            84.8,
            125.0,
            "Bây giờ sang hai chiều để thấy điểm yếu của việc dùng một con số t chung cho mọi hướng. "
            "Nếu mặt cong đẳng hướng như f một bằng một nửa x một bình cộng x hai bình, chọn t bằng một là chạm đáy ngay. "
            "Nhưng với thung lũng dị hướng hẹp như f hai bằng một nửa của một trăm x một bình cộng x hai bình, "
            "hình tròn độ cong một phần t phải thu nhỏ lại để vừa khít hướng dốc x một, ép t nhỏ hơn hoặc bằng không phẩy không một. "
            "Hệ quả là dọc theo hướng phẳng x hai, thuật toán phải bò từng bước tí hon."
        ),
        (
            "s4_3d_bowl",
            126.8,
            161.0,
            "Trên hình học ba chiều, ta thấy rõ mặt bát cầu đẳng hướng màu vàng có độ cong một phần t phải úp trọn phía trên mặt thung lũng màu lam theo mọi phương. "
            "Trong thực tế, khi chưa biết độ cong, ta thường thử t bằng không phẩy một; nếu thấy dao động thì giảm t, còn thấy đi quá chậm thì tăng t. "
            "Khi biết khoảng độ cong từ mờ đến Lờ, bước cố định tốt nhất là hai chia Lờ cộng mờ."
        ),
        (
            "s5_summary",
            162.8,
            183.2,
            "Tóm lại cho bài không sáu gạch không một gạch không năm: "
            "nghịch đảo một phần t chính là độ cong giả định của mô hình bậc hai tại điểm hiện tại. "
            "Cần giữ t nhỏ hơn hoặc bằng một chia lam-đa mắc để parabol chặn trên f và tránh phân kỳ. "
            "Và trong thung lũng hẹp, bước t bị khống chế bởi hướng dốc nhất nên hướng phẳng đi rất chậm."
        ),
    ],

    "opt-0616-hessian-exercises.mp4": [
        (
            "s1_kappa9",
            1.2,
            42.2,
            "Chào bạn! Trong bài tập này ta phân tích tác động của số điều kiện káp-pa lên tốc độ hội tụ. "
            "Xét hàm f x một x hai bằng một nửa của x một bình cộng chín x hai bình. "
            "Độ cong nhỏ nhất mờ bằng một, lớn nhất Lờ bằng chín, nên số điều kiện káp-pa bằng chín. "
            "Bước cố định tối ưu là t sao bằng hai chia Lờ cộng mờ bằng không phẩy hai, cho hệ số co tối ưu rô sao bằng káp-pa trừ một chia káp-pa cộng một bằng không phẩy tám. "
            "Mỗi bước x một co dương không phẩy tám còn x hai đổi dấu nhân âm không phẩy tám, tạo quỹ đạo dích-dắc và cần khoảng ba mươi mốt bước để sai số xuống dưới một phần nghìn."
        ),
        (
            "s2_precond",
            44.0,
            84.2,
            "Làm sao biến ba mươi mốt bước dích-dắc xuống còn đúng một bước? "
            "Câu trả lời là tiền điều kiện đường chéo, hay đổi tỷ lệ đặc trưng. "
            "Thay vì dùng chung một bước t, ta dùng bước riêng theo nghịch đảo đường chéo Hessian: t một bằng một và t hai bằng một phần chín. "
            "Khi đó các đường đồng mức elip dẹt được kéo tròn lại với tỷ lệ trục một một, káp-pa hiệu dụng giảm từ chín về một. "
            "Từ bất kỳ điểm nào, chỉ cần đúng một bước duy nhất là rơi thẳng vào tâm không không. Đây chính là ý tưởng nền tảng của AdaGrad và Adam."
        ),
        (
            "s3_ex6",
            86.0,
            126.2,
            "Tiếp theo là bài tập sáu với ma trận đối xứng A không chéo: hàng một là mười, hai; hàng hai là hai, một, xuất phát từ năm, năm. "
            "Hai trị riêng của A là lam-đa mắc xấp xỉ mười phẩy bốn hai và lam-đa min xấp xỉ không phẩy năm tám. "
            "Nếu chọn t bằng không phẩy một thì an toàn nhưng chậm theo phương phẳng. "
            "Bước cố định nhanh nhất là t sao bằng hai chia tổng hai trị riêng, đúng bằng hai phần mười một xấp xỉ không phẩy một tám hai. "
            "Còn nếu chọn t bằng không phẩy năm, lớn hơn ngưỡng hai chia lam-đa mắc, thuật toán phân kỳ ngay lập tức."
        ),
        (
            "s4_3d_ml",
            127.8,
            160.2,
            "Nhìn trong không gian ba chiều, khi káp-pa tăng lên, mặt bát tròn đều bị bóp dẹt thành một hẻm núi hẹp và sâu. "
            "Khi káp-pa bằng một, hệ số co bằng không và chỉ cần một bước; nhưng khi káp-pa bằng một trăm, rô sao vọt lên chín mươi chín phần một trăm lẻ một xấp xỉ không phẩy chín tám. "
            "Trong học máy, chuẩn hóa đặc trưng feature scaling giúp kéo káp-pa của ma trận X chuyển vị X từ hàng triệu về gần một, tăng tốc hạ gradient gấp nhiều lần."
        ),
        (
            "s5_summary",
            161.8,
            182.4,
            "Tóm lại cho bài tập không sáu gạch không một gạch không sáu: "
            "bước cố định tối ưu là hai chia Lờ cộng mờ với hệ số co káp-pa trừ một chia káp-pa cộng một; "
            "tiền điều kiện đường chéo cân bằng lại độ cong các trục để hội tụ cực nhanh; "
            "và chuẩn hóa dữ liệu là chìa khóa giảm số điều kiện káp-pa trong thực chiến."
        ),
    ],

    "opt-0620-choose-step-sizes.mp4": [
        (
            "s1_fixed",
            1.2,
            41.0,
            "Chào bạn! Làm thế nào để chọn kích thước bước t cho hạ gradient? Bài học không sáu gạch không hai trình bày ba chiến lược chính. "
            "Trước hết là bước cố định trên ví dụ f x bằng một nửa x bình tại điểm đầu x không bằng bốn, có f bằng tám và đạo hàm bằng bốn. "
            "Với bước cố định t bằng không phẩy hai lăm, ta đi từ bốn về ba, giảm f xuống bốn phẩy năm. "
            "Nếu chọn t bằng một phần Lờ bằng một thì rơi trúng đáy không ngay lập tức, nhưng nếu đoán sai t lớn hơn hai thì thuật toán vọt qua đáy và phân kỳ."
        ),
        (
            "s2_backtracking",
            42.8,
            86.0,
            "Trong thực tế ta thường không biết trước hằng số Lờ, nên chiến lược thứ hai là backtracking line search theo điều kiện Armijo. "
            "Ta bắt đầu từ một bước thử lớn t không bằng hai, với tham số an-pha và bê-ta đều bằng không phẩy năm. "
            "Tại t bằng hai, điểm thử rơi sang âm bốn có f bằng tám, lớn hơn ngưỡng Armijo là âm tám nên bị loại ngay. "
            "Thuật toán tự động nhân bê-ta để co t từ hai xuống còn một: lúc này điểm thử rơi đúng vào không, f bằng không thỏa ngưỡng Armijo và được chấp nhận. "
            "Chỉ sau một lần co bước, backtracking đã tự cứu mình khỏi phân kỳ."
        ),
        (
            "s3_exact",
            87.8,
            128.0,
            "Chiến lược thứ ba là tìm kiếm đường chính xác exact line search: trên tia đi theo hướng âm gradient, ta giải bài toán một chiều để tìm bước s sao làm hàm giảm nhiều nhất. "
            "Xét hàm elip f x một x hai bằng một nửa x một bình cộng ba x hai bình tại điểm hai phẩy tám, một phẩy bốn. "
            "Khi trượt dọc theo tia tìm kiếm, đúng tại vị trí s sao xấp xỉ không phẩy bốn hai, tia tìm kiếm chạm tiếp xúc với một đường đồng mức. "
            "Điều kiện hình học cực đẹp ở đây là gradient tại điểm mới vuông góc hoàn toàn với hướng bước đi vừa rồi."
        ),
        (
            "s4_3d_slice",
            129.8,
            162.0,
            "Nhìn trong không gian ba chiều, exact line search thực chất là cắt mặt paraboloid bằng một mặt phẳng thẳng đứng dọc theo tia âm gradient, tạo ra lát cắt cong một chiều màu vàng rồi chọn đúng đáy của lát cắt đó. "
            "So sánh thực chiến: bước cố định có chi phí ô lớn một nhưng dễ nổ nếu đoán sai Lờ; "
            "exact line search tối ưu từng bước nhưng tốn kém cho hàm phi tuyến phức tạp; "
            "còn backtracking Armijo là lựa chọn mặc định tốt nhất vì vừa an toàn vừa không cần biết Lờ."
        ),
        (
            "s5_summary",
            163.8,
            184.2,
            "Tóm lại ba chiến lược chọn bước của bài không sáu gạch không hai: "
            "bước cố định t nhỏ hơn hoặc bằng một chia Lờ khi biết rõ Lờ; "
            "backtracking thu nhỏ t bằng bê-ta t cho tới khi thỏa bất đẳng thức Armijo; "
            "và exact line search chọn đáy dọc tia tìm kiếm với tính chất hai bước liên tiếp vuông góc nhau."
        ),
    ],

    "opt-0630-convergence-analysis.mp4": [
        (
            "s1_race",
            1.2,
            41.0,
            "Chào bạn! Hạ gradient cần bao nhiêu vòng lặp để hội tụ? Bài tổng quan không sáu gạch không ba cho thấy sự khác biệt một trời một vực giữa hai tốc độ. "
            "Xét bài toán có Lờ bằng mười, khoảng cách đầu bằng một và sai số hàm ban đầu f x không trừ f sao bằng năm. "
            "Nếu hàm chỉ lồi và Lờ trơn, sai số giảm chậm theo cấp số điều hòa ô lớn một trên k, tức khoảng năm chia k, để lại một cái đuôi dài lê thê. "
            "Nhưng nếu hàm có thêm tính lồi mạnh với mờ bằng một, káp-pa bằng mười, sai số co theo cấp số nhân năm nhân không phẩy chín mũ k, tụt sát về không chỉ sau vài chục bước."
        ),
        (
            "s2_eps_bars",
            42.8,
            83.0,
            "Hãy xem sự chênh lệch khổng lồ khi ta siết dần độ chính xác ép-xi-lon từ mười mũ trừ hai xuống mười mũ trừ bốn rồi mười mũ trừ sáu. "
            "Với tốc độ ô lớn một trên ép-xi-lon của hàm lồi Lờ trơn, số bước nhảy từ năm trăm lên năm mươi nghìn, và chạm mốc năm triệu bước để đạt sai số một phần triệu. "
            "Trong khi đó, hàm lồi mạnh chỉ cần sáu mươi hai bước, tăng lên một trăm lẻ tám bước, và chỉ đúng một trăm năm mươi bốn bước cho sai số mười mũ trừ sáu. "
            "Mỗi khi cần thêm hai chữ số chính xác, lồi trơn tốn gấp một trăm lần, còn lồi mạnh chỉ cộng thêm bốn mươi sáu bước."
        ),
        (
            "s3_nesterov",
            84.8,
            124.5,
            "Mục không sáu gạch không ba được xây dựng theo chuỗi suy luận bốn tầng: "
            "từ cận trên bậc hai Lờ trơn suy ra bổ đề giảm; "
            "dùng tổng lồng nhau Lyapunov chứng minh tốc độ ô lớn một trên k; "
            "dùng bất đẳng thức Polyak-Lojasiewicz nâng lên ô lớn c mũ k cho lồi mạnh; "
            "và tầng bốn là giới hạn lý thuyết ô-mê-ga lớn một trên k bình của Nesterov cho mọi phương pháp bậc nhất trên lớp hàm lồi trơn."
        ),
        (
            "s4_3d_ridge",
            126.2,
            160.2,
            "Trên mô hình ba chiều, hãy xem phép màu của điều chuẩn Ridge trong học máy. "
            "Một hàm mất mát có đáy phẳng bẹt ban đầu chỉ đạt tốc độ năm triệu bước. "
            "Nhưng ngay khi cộng thêm số hạng lam-đa chia hai nhân chuẩn x bình phương, đáy hàm được uốn cong lên với độ cong tối thiểu mờ lớn hơn hoặc bằng lam-đa dương. "
            "Bài toán lập tức trở thành lồi mạnh và rút từ năm triệu bước xuống còn một trăm năm mươi bốn bước."
        ),
        (
            "s5_summary",
            162.0,
            182.6,
            "Tóm lại bốn ý cốt lõi của phân tích hội tụ không sáu gạch không ba: "
            "hàm lồi và Lờ trơn đạt tốc độ ô lớn một trên k; "
            "hàm lồi mạnh đạt tốc độ tuyến tính theo cấp số nhân ô lớn c mũ k với c bằng một trừ mờ chia Lờ; "
            "sự khác biệt ở sai số một phần triệu là năm triệu bước so với một trăm năm mươi bốn bước; "
            "và điều chuẩn Ridge chính là cầu nối biến bài toán chậm thành siêu nhanh."
        ),
    ],

    "opt-0631-quadratic-upper-bound.mp4": [
        (
            "s1_sandwich",
            1.2,
            44.0,
            "Chào bạn! Làm sao ta biết chắc hạ gradient luôn làm giảm giá trị hàm mà không cần biết toàn bộ đồ thị? "
            "Bí mật nằm ở cận trên bậc hai của hàm Lờ trơn: mọi hàm Lờ trơn đều bị kẹp chặt giữa tiếp tuyến nằm dưới và một chiếc trần parabol úp phía trên. "
            "Hãy kiểm chứng trên hàm mất mát logistic f x bằng lốc của một cộng e mũ x, có hằng số Lờ bằng không phẩy hai lăm. "
            "Tại điểm tựa x bằng không và điểm đánh giá y bằng hai: "
            "cận dưới tiếp tuyến cho một phẩy sáu chín ba một; "
            "giá trị thật f hai bằng hai phẩy một hai sáu chín; "
            "còn chiếc trần parabol với Lờ bằng không phẩy hai lăm cho hai phẩy một chín ba một, kẹp rất chặt ở cả hai phía."
        ),
        (
            "s2_find_L",
            45.8,
            83.0,
            "Tại sao hàm logistic lại có đúng hằng số Lờ bằng không phẩy hai lăm? "
            "Đạo hàm bậc nhất là hàm xích-ma của x, nên đạo hàm bậc hai là xích-ma nhân một trừ xích-ma. "
            "Vì xích-ma nằm giữa không và một, tích này đạt đỉnh tối đa là một phần tư tức không phẩy hai lăm ngay tại x bằng không, và nhỏ hơn không phẩy hai lăm tại mọi điểm khác. "
            "Do đó ta chọn được bước an toàn t bằng một chia Lờ bằng bốn. "
            "Tổng quát cho hồi quy logistic nhiều chiều với véc-tơ đặc trưng a, trị riêng lớn nhất bị chặn bởi chuẩn a bình phương chia bốn."
        ),
        (
            "s3_equiv",
            84.8,
            123.0,
            "Ngoài bất đẳng thức chặn trên, tính Lờ trơn còn có một góc nhìn tương đương rất đẹp: "
            "hàm g x bằng Lờ chia hai nhân x bình trừ đi f x phải là một hàm lồi, vì đạo hàm bậc hai của g bằng Lờ trừ đạo hàm bậc hai của f. "
            "Trên đồ thị, khi ta thử Lờ nhỏ hơn không phẩy hai lăm, đường cong g x vẫn bị lõm ở giữa nên chưa lồi. "
            "Ngay khi Lờ tăng chạm ngưỡng không phẩy hai lăm trở lên, phần lõm biến mất và g x trở thành hàm lồi hoàn toàn."
        ),
        (
            "s4_3d_ceil",
            124.8,
            157.0,
            "Trong không gian ba chiều, mặt parabol trần màu vàng luôn nằm phía trên mặt cong thật màu lam và chạm tiếp xúc tại điểm hiện tại. "
            "Khi ta đi tới điểm cực tiểu của chiếc trần màu vàng với bước t bằng một chia Lờ, giá trị hàm thật buộc phải giảm ít nhất một chia hai Lờ nhân bình phương chuẩn gradient. "
            "Đây chính là bổ đề giảm, nền móng cho hạ gradient, proximal gradient và thuật toán FISTA."
        ),
        (
            "s5_summary",
            158.8,
            179.2,
            "Tóm lại cho bài không sáu gạch không ba gạch không một: "
            "hàm Lờ trơn luôn nằm dưới parabol cộng thêm Lờ chia hai nhân bình phương khoảng cách; "
            "điều này tương đương với ma trận Hessian nhỏ hơn hoặc bằng Lờ lần ma trận đơn vị; "
            "và từ đó ta thu được bổ đề giảm bảo đảm hàm giảm đều qua từng bước với t nhỏ hơn hoặc bằng một chia Lờ."
        ),
    ],

    "opt-0632-convergence-proof.mp4": [
        (
            "s1_link1",
            1.2,
            41.5,
            "Chào bạn! Hôm nay ta mổ xẻ chứng minh kinh điển cho tốc độ hội tụ ô lớn một trên k của hạ gradient qua ba mắt xích chặt chẽ. "
            "Ta kiểm chứng trực tiếp từng con số trên hàm f x bằng một nửa x bình có Lờ bằng một, bước t bằng không phẩy năm và điểm đầu x không bằng hai. "
            "Mắt xích một là bổ đề giảm: qua từng bước, x giảm một nửa từ hai xuống một, xuống không phẩy năm rồi không phẩy hai lăm; "
            "giá trị f giảm tương ứng từ hai xuống không phẩy năm, không phẩy một hai lăm và không phẩy không ba một hai lăm, còn bình phương khoảng cách đến đích giảm từ bốn xuống một."
        ),
        (
            "s2_link2",
            43.0,
            83.8,
            "Mắt xích hai là bước sáng tạo nhất của chứng minh: dùng bình phương khoảng cách đến nghiệm tối ưu làm hàm thế năng Lyapunov. "
            "Kết hợp cận dưới của hàm lồi với bổ đề giảm và hoàn thành bình phương, ta rút ra bất đẳng thức kỳ diệu: "
            "sai số hàm f tại x mới trừ f sao luôn nhỏ hơn hoặc bằng một chia hai t nhân hiệu thế năng trước và sau bước đi. "
            "Kiểm tra ngay tại bước đầu từ i bằng không sang một: sai số hàm là không phẩy năm, nhỏ hơn rõ rệt so với mức giảm thế năng nhân một chia hai t là ba phẩy không."
        ),
        (
            "s3_link3",
            85.2,
            124.2,
            "Mắt xích ba là cộng dồn bất đẳng thức trên qua k bước để tạo tổng lồng nhau telescoping sum. "
            "Toàn bộ các số hạng khoảng cách ở giữa tự triệt tiêu sạch sẽ, chỉ còn lại bình phương khoảng cách ban đầu trừ đi bình phương khoảng cách cuối cùng. "
            "Với k bằng ba, tổng ba sai số hàm là không phẩy sáu năm sáu hai năm, nhỏ hơn tổng lồng nhau ba phẩy chín ba bảy lăm và nhỏ hơn ngân sách ban đầu bằng bốn. "
            "Vì f giảm đơn điệu nên sai số tại bước cuối chắc chắn nhỏ hơn trung bình cộng, cho cận một phẩy ba ba ba ba và suy ra ngay tốc độ ô lớn một trên k."
        ),
        (
            "s4_3d_lyap",
            125.6,
            158.2,
            "Nhìn trong không gian ba chiều, các vòng tròn thế năng Lyapunov co dần bán kính từ hai xuống một, xuống không phẩy năm rồi không phẩy hai lăm quanh nghiệm tối ưu x sao. "
            "Chỉ cần giả thiết rất nhẹ là hàm lồi và Lờ trơn, bước cố định t nhỏ hơn hoặc bằng một chia Lờ luôn bảo đảm quỹ đạo không bao giờ đi xa hơn và hội tụ ở mức ô lớn một trên k. "
            "Nếu có thêm tính lồi mạnh, tốc độ sẽ nhảy vọt lên hàm mũ ở bài không sáu gạch không ba gạch không bốn."
        ),
        (
            "s5_summary",
            159.6,
            180.5,
            "Tóm lại định lý hội tụ ô lớn một trên k của bài không sáu gạch không ba gạch không hai gồm ba mắt xích: "
            "một là bổ đề giảm từ tính Lờ trơn; "
            "hai là bất đẳng thức thế năng Lyapunov đổi khoảng cách lấy độ giảm hàm; "
            "và ba là tổng lồng nhau kết hợp tính đơn điệu giảm để suy ra cận sai số tỷ lệ nghịch với k."
        ),
    ],

    "opt-0633-backtracking-convergence.mp4": [
        (
            "s1_halving",
            1.2,
            41.8,
            "Chào bạn! Ở bài trước ta cần biết hằng số Lờ để đặt bước t nhỏ hơn hoặc bằng một chia Lờ. Vậy khi không biết trước Lờ, thuật toán backtracking có còn giữ được tốc độ ô lớn một trên k không? "
            "Câu trả lời là có! Xét một bài toán có hằng số Lờ ẩn bằng hai mươi, tức ngưỡng an toàn một chia Lờ bằng không phẩy không năm. "
            "Ta chạy backtracking với t không bằng một, an-pha bằng không phẩy năm và bê-ta bằng không phẩy năm. "
            "Bước thử bị chia đôi liên tiếp qua không phẩy năm, không phẩy hai lăm, không phẩy một hai lăm, không phẩy không sáu hai lăm, và dừng ngay tại không phẩy không ba một hai lăm vì đã nhỏ hơn hoặc bằng một chia Lờ. "
            "Tổng quát, bước chấp nhận luôn bị chặn dưới bởi t min bằng min của t không và bê-ta chia Lờ, ở đây bằng không phẩy không hai lăm dương."
        ),
        (
            "s2_armijo_lemma",
            43.4,
            83.8,
            "Tại sao điều kiện dừng Armijo vẫn bảo đảm được bổ đề giảm? "
            "Ta kiểm chứng trên parabol f x bằng mười x bình có Lờ bằng hai mươi, xuất phát tại x bằng một. "
            "Mỗi khi một bước t được chấp nhận, giá trị hàm mới luôn nằm dưới đường thẳng ngưỡng Armijo f x trừ an-pha t nhân bình phương chuẩn gradient. "
            "Vì t được chọn không bao giờ nhỏ hơn t min bằng không phẩy không hai lăm, mỗi vòng lặp của backtracking luôn bảo đảm hàm giảm ít nhất an-pha nhân t min nhân bình phương chuẩn gradient."
        ),
        (
            "s3_k100",
            85.2,
            124.8,
            "Thay cận giảm đó vào đúng kỹ thuật tổng lồng nhau Lyapunov ở bài trước, ta thu được tốc độ ô lớn một trên k với t được thay bằng t min. "
            "So sánh tại bước k bằng một trăm với khoảng cách đầu bằng hai và Lờ bằng hai mươi: "
            "bước cố định lý tưởng một chia Lờ cho cận sai số bằng không phẩy bốn; "
            "còn backtracking trong trường hợp xấu nhất cho cận không phẩy tám, chỉ đúng gấp hai lần mà không cần biết Lờ. "
            "Đặc biệt, ở những vùng phẳng có độ cong cục bộ chỉ bằng hai, backtracking mạnh dạn lấy bước t bằng không phẩy năm, lớn gấp mười lần bước cố định."
        ),
        (
            "s4_3d_valley",
            126.2,
            158.8,
            "Trên địa hình ba chiều có độ cong biến thiên từ sườn dốc sang thung lũng phẳng, sự thích ứng này tỏa sáng rực rỡ. "
            "Ở vùng dốc đứng có Lờ cao, backtracking tự động co bước nhỏ lại để giữ ổn định; "
            "còn khi tiến vào lòng thung lũng thoải, nó sải bước rất dài để về đích nhanh gấp nhiều lần lý thuyết. "
            "Đó là lý do backtracking luôn là lựa chọn mặc định số một trong thực tế."
        ),
        (
            "s5_summary",
            160.2,
            181.0,
            "Tóm lại cho bài không sáu gạch không ba gạch không ba: "
            "backtracking luôn dừng với bước t lớn hơn hoặc bằng t min bằng min của t không và bê-ta chia Lờ; "
            "nhờ vậy vẫn giữ nguyên tốc độ hội tụ ô lớn một trên k chỉ thua cận lý thuyết tối đa hai lần ở trường hợp xấu nhất; "
            "và trong thực tế thường chạy nhanh hơn hẳn nhờ biết tận dụng các vùng phẳng."
        ),
    ],

    "opt-0634-strong-convexity-conv.mp4": [
        (
            "s1_pl_ineq",
            1.2,
            41.6,
            "Chào bạn! Điều gì giúp hạ gradient tăng tốc bùng nổ từ tốc độ đa thức ô lớn một trên k lên cấp số nhân ô lớn c mũ k? "
            "Chìa khóa nằm ở giả thiết mờ lồi mạnh kết hợp với Lờ trơn. "
            "Khi đó đồ thị hàm f luôn bị kẹp chặt giữa hai parabol đồng tâm: parabol dưới có độ cong mờ và parabol trên có độ cong Lờ. "
            "Từ parabol dưới, ta suy ra bất đẳng thức Polyak-Lojasiewicz: bình phương chuẩn gradient luôn lớn hơn hoặc bằng hai mờ nhân sai số hàm f trừ f sao. "
            "Điều này bảo đảm gradient không bao giờ quá bé khi ta còn ở xa đáy, tạo lực kéo mạnh về nghiệm."
        ),
        (
            "s2_ridge_2d",
            43.2,
            84.5,
            "Kiểm chứng ngay trên ví dụ Ridge hai chiều: f x một x hai bằng x một bình cộng ba x hai bình. "
            "Ma trận Hessian là đường chéo hai, sáu nên có mờ bằng hai, Lờ bằng sáu và số điều kiện káp-pa bằng ba. "
            "Với bước chuẩn t bằng một chia Lờ bằng một phần sáu, hệ số co mỗi bước là c bằng một trừ mờ chia Lờ bằng hai phần ba. "
            "Xuất phát từ ba, một có f bằng mười hai; ngay bước một ta nhảy về hai, không với f bằng bốn, nhỏ hơn hẳn hai phần ba của mười hai là tám. "
            "Nếu dùng bước tối ưu hai chia Lờ cộng mờ bằng không phẩy hai lăm, hệ số co còn tụt xuống chỉ còn không phẩy năm."
        ),
        (
            "s3_semilog",
            86.0,
            125.5,
            "Đưa lên đồ thị bán logarit để thấy sức mạnh của hội tụ tuyến tính. "
            "Đường cam của hàm lồi thường ô lớn một trên k cong lơ lửng phía trên, đòi hỏi hàng triệu bước mới chạm nổi ngưỡng sai số mười mũ trừ sáu. "
            "Trong khi đó, đường lam của hàm lồi mạnh với hệ số co hai phần ba tạo thành một đường thẳng dốc đứng đi xuống, "
            "và giải bất đẳng thức mười hai nhân hai phần ba mũ k nhỏ hơn hoặc bằng mười mũ trừ sáu cho đúng bốn mươi mốt bước về đích."
        ),
        (
            "s4_3d_sc",
            127.0,
            159.5,
            "Trên hình học ba chiều, hàm lồi mạnh tạo thành một chiếc bát uốn cong dứt khoát theo mọi hướng, kéo quỹ đạo trượt thẳng về đáy theo cấp số nhân. "
            "Trong học máy, chỉ cần cộng thêm điều chuẩn lờ hai Ridge bằng lam-đa chia hai nhân chuẩn x bình phương, ta lập tức biến một bài toán phẳng lỳ thành lam-đa lồi mạnh. "
            "Khi số điều kiện káp-pa càng gần một, tốc độ hội tụ càng thần tốc."
        ),
        (
            "s5_summary",
            161.0,
            181.8,
            "Tóm lại định lý hội tụ lồi mạnh của bài không sáu gạch không ba gạch không bốn: "
            "với t bằng một chia Lờ, sai số giảm theo lũy thừa một trừ mờ chia Lờ mũ k; "
            "với bước tối ưu hai chia Lờ cộng mờ, khoảng cách đến nghiệm co theo káp-pa trừ một chia káp-pa cộng một mũ k; "
            "ví dụ Ridge hai chiều chỉ cần bốn mươi mốt bước đạt sai số một phần triệu, chứng minh sức mạnh của điều chuẩn lờ hai."
        ),
    ],
}
