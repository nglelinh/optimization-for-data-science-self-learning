---
layout: post
title: introduction
order: 1
chapter: home
---

# Tối ưu Lồi và Tối ưu Hiện đại: Nghệ thuật Tìm Quyết định Tốt nhất từ Đối ngẫu Lagrange đến Học Sâu

Hầu hết mọi quyết định định lượng trong khoa học, kỹ thuật, kinh tế và trí tuệ nhân tạo suy cho cùng đều mang cùng một hình hài toán học: **cực tiểu hóa một hàm chi phí (hoặc hàm mất mát) $$f_0(x)$$ khi biến quyết định $$x \in \mathbb{R}^n$$ phải thỏa mãn một hệ ràng buộc vật lý, ngân sách hay thông tin**. Đó là bài toán điều phối công suất tối ưu trên lưới điện quốc gia, phân bổ danh mục đầu tư Markowitz, tái tạo ảnh chụp cộng hưởng từ (MRI) sắc nét từ ít phép đo bằng nén cảm nhận, và cũng chính là bài toán huấn luyện mạng nơ-ron hàng trăm tỷ tham số.

Suốt nhiều thập kỷ, người ta từng nghĩ ranh giới chia cắt bài toán tối ưu "dễ" và "khó" nằm ở *tuyến tính* so với *phi tuyến*. Nhưng như R. Tyrrell Rockafellar đã chỉ ra trong nhận định kinh điển của giải tích hiện đại: **ranh giới thực sự không phải là tuyến tính hay phi tuyến, mà là lồi hay không lồi**. Trong thế giới của **Tối ưu lồi (Convex Optimization)**, hình học ưu ái chúng ta một đặc quyền vô giá: *mọi điểm cực tiểu địa phương đều chắc chắn là cực tiểu toàn cục*, và luôn tồn tại một chứng chỉ toán học sắc bén khẳng định nghiệm tìm được không thể cải thiện thêm nữa. Từ nền móng vững chắc ấy, khóa học mở rộng sang **Phong cảnh phi lồi của Học sâu (Modern Track)** để lý giải vì sao các thuật toán ngẫu nhiên hiện đại vẫn vượt qua điểm yên ngựa trên không gian triệu chiều.

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt 30 chương.** Trái tim lý thuyết và thuật toán của toàn bộ môn học nằm ở **Đối ngẫu Lagrange (Lagrangian Duality)** và hệ **điều kiện tối ưu KKT**:

$$p^* = \inf_{x \in \mathcal{D}} f_0(x) \;\ge\; \sup_{\lambda \succeq 0,\,\nu} g(\lambda, \nu) = d^* \quad \xrightarrow{\text{điều kiện chuẩn hóa Slater}} \quad p^* = d^*$$

*Hiểu trực quan:* Mỗi bài toán tối ưu gốc (*primal*) với giá trị tốt nhất $$p^*$$ đều soi chiếu sang một "bóng gương" là bài toán đối ngẫu (*dual*) — vốn **luôn luôn là bài toán tối ưu lồi** bất kể bài toán gốc có lồi hay không — cung cấp một sàn cận dưới chắc chắn $$d^* \le p^*$$. Khi đối ngẫu mạnh xảy ra ($$p^* = d^*$$), mặt cong chi phí gốc chạm khít vào đỉnh vòm đối ngẫu với khoảng hở bằng $0$: khoảnh khắc đó trao cho ta chứng chỉ dừng tuyệt đối của các thuật toán điểm trong (*Interior-Point*) và ý nghĩa "giá bóng" kinh tế của các nhân tử Lagrange.

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_concept.svg" alt="Đối ngẫu mạnh KKT trong tối ưu lồi và quỹ đạo thoát điểm yên ngựa của Momentum/Adam trong học sâu phi lồi" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Hai thế giới bổ trợ nhau của Tối ưu hóa: (Trái) Trong tối ưu lồi, cực tiểu bài toán gốc $f_0(x)$ và cực đại hàm đối ngẫu $g(\lambda)$ gặp nhau khít tại điểm yên ngựa KKT ($p^* = d^*$); (Phải) Trên mặt mất mát phi lồi của học sâu, Gradient Descent thuần túy bị chững lại gần điểm yên ngựa, trong khi quán tính Momentum và bước thích nghi Adam lướt qua yên ngựa để hội tụ về vùng đáy phẳng.
  </figcaption>
</figure>

## Năm giai đoạn nhận thức xuyên suốt 30 chương

Đây là một trong những kho học liệu toàn diện nhất của hệ thống với **30 chương (370 bài giảng tiếng Việt và 370 bài giảng tiếng Anh)** cùng **181 video ngắn Manim**, nối liền giáo trình kinh điển của *Boyd & Vandenberghe* và *Yurii Nesterov* với tối ưu hóa học sâu đương đại:

1. **Giai đoạn I · Chương 00–05 — Giải tích Lồi và Hệ Phân cấp Bài toán Chuẩn (102 bài):** Nền tảng giải tích – đại số tuyến tính, hình học của **tập lồi** (nón, siêu phẳng tách, bao lồi), **hàm lồi** (epigraph, bất đẳng thức Jensen, liên hợp Fenchel) và phả hệ bốn lớp bài toán chuẩn: Quy hoạch tuyến tính (LP) $$\subset$$ Quy hoạch bậc hai (QP) $$\subset$$ Quy hoạch nón bậc hai (SOCP) $$\subset$$ Quy hoạch bán xác định dương (SDP) kèm thực hành mô hình hóa DCP/CVXPY.
2. **Giai đoạn II · Chương 06–09 — Thuật toán Bậc nhất, Không trơn và Tăng tốc (71 bài):** Phân tích tốc độ hội tụ của Gradient Descent trên hàm trơn/$$L$$-Lipschitz và lồi mạnh, giải tích không trơn qua **dưới vi phân (Subgradient)**, toán tử cận kề (**Proximal Gradient / ISTA**) cho bài toán thưa $$\ell_1$$, và bước nhảy vọt đạt ngưỡng tối ưu $$\mathcal{O}(1/k^2)$$ của **Tăng tốc Nesterov (FISTA)**.
3. **Giai đoạn III · Chương 10–19 — Lý thuyết Đối ngẫu, KKT và Thuật toán Bậc hai / Điểm trong (134 bài):** Đối ngẫu LP và chương trình tổng quát, điều kiện Karush–Kuhn–Tucker (KKT), ứng dụng đối ngẫu trong SVM và thống kê; phương pháp Newton, Quasi-Newton (BFGS/L-BFGS), Proximal Newton, hàm rào cản logarit và **phương pháp điểm trong nguyên thủy – đối ngẫu**.
4. **Giai đoạn IV · Chương 20–25 — Tối ưu Quy mô lớn và Tối ưu Rời rạc Hỗn hợp (56 bài):** Phân rã đối ngẫu, **Phương pháp hướng xen kẽ của nhân tử Lagrange (ADMM)**, Frank–Wolfe (Conditional Gradient không cần phép chiếu), Coordinate Descent và hai chương chuyên sâu về **Quy hoạch số nguyên hỗn hợp (MIP)** (cắt mặt phẳng Gomory, nhánh – cận).
5. **Giai đoạn V · Chương 26–29 — Modern Track: Tối ưu hóa cho Học sâu (24 bài):** Hạ gradient ngẫu nhiên (SGD, giảm phương sai), các bộ tối ưu thích nghi (**Momentum, RMSProp, Adam/AdamW**), cơ chế **Vi phân tự động (AutoDiff)** xuôi – ngược, hình học điểm yên ngựa trên mặt mất mát phi lồi và **Tối ưu phân tán / Học liên kết (Federated Optimization)**.

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần biết trước:** Đại số tuyến tính (không gian vector, trị riêng, SVD, dạng toàn phương xác định dương) và Giải tích nhiều biến (gradient, ma trận Jacobi, Hessian, chuỗi Taylor). [Chương 00]({{ site.baseurl }}/contents/vi/chapter00/) (19 bài) đã trang bị sẵn phần ôn tập có hệ thống từ giải tích thực đến đại số ma trận để bạn tra cứu ngay khi cần.

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm cốt lõi cần nắm vững |
|---|---|---|
| **Người làm Khoa học Dữ liệu & Học máy** | Chương 01–06 $$\rightarrow$$ Chương 07, 09 $$\rightarrow$$ Chương 11–13 $$\rightarrow$$ Chương 21, 23 $$\rightarrow$$ Chương 26–28 | Mô hình hóa lồi, GD, Proximal/FISTA cho LASSO, đối ngẫu SVM, ADMM và bộ tối ưu SGD/Adam + AutoDiff |
| **Sinh viên Toán ứng dụng & Vận trù học** | Học tuần tự **Chương 00–20**, tiếp nối **Chương 24–25** (Quy hoạch nguyên MIP) | Hình học tập/hàm lồi, phân cấp LP–QP–SOCP–SDP, đối ngẫu mạnh Slater, KKT, Newton, điểm trong và nhánh – cận |
| **Kỹ sư Học sâu (Deep Learning) & Hệ phân tán** | Chương 03–04, 06, 09 $$\rightarrow$$ Chương 14, 18 $$\rightarrow$$ **Chương 26–29** | Điều kiện trơn/lồi mạnh, động lượng Nesterov, L-BFGS, [SGD & thích nghi]({{ site.baseurl }}/contents/vi/chapter26/), [Vi phân tự động]({{ site.baseurl }}/contents/vi/chapter27/), [Thoát điểm yên ngựa]({{ site.baseurl }}/contents/vi/chapter28/) và tối ưu phân tán |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_math_map.svg" alt="Bản đồ nhận thức Tối ưu lồi và giao lộ sang Giải tích hàm, Hệ động lực, Lý thuyết trò chơi và Vận chuyển tối ưu" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Tối ưu hóa đứng ở điểm giao thoa giữa Đại số tuyến tính số, Giải tích biến phân, Hệ động lực vi phân, Lý thuyết trò chơi và Học máy quy mô lớn.
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Giải tích hàm và Giải tích biến phân không trơn (*Functional & Variational Analysis*):** Định lý tách siêu phẳng cho hai tập lồi rời nhau ở Chương 02 chính là phiên bản hữu hạn chiều của **Định lý Hahn–Banach**; trong khi phép biến đổi liên hợp Fenchel $$f^*$$, nón pháp tuyến và toán tử đơn điệu cực đại mở rộng vi tích phân cổ điển sang các hàm có điểm gãy không khả vi.
- **Lý thuyết trò chơi và Kinh tế học toán (*Game Theory & Mathematical Economics*):** Đối ngẫu mạnh Lagrange tương đương sâu sắc với **Định lý điểm yên ngựa Minimax của von Neumann** trong trò chơi hai người tổng bằng không; các nhân tử tối ưu KKT $$\lambda^*$$ mang ý nghĩa chính xác là *giá bóng* (*shadow prices*) đo giá trị biên của nguồn lực khan hiếm.
- **Hình học đại số thực và Tối ưu đa thức (*Real Algebraic Geometry & Sum-of-Squares*):** Quy hoạch bán xác định dương (SDP) trên nón ma trận dương $$\mathbb{S}_+^n$$ cho phép kiểm tra tính không âm của đa thức nhiều biến qua phân tích tổng bình phương (SOS) và tạo ra các xấp xỉ sắc bén nhất cho những bài toán tổ hợp $$\mathrm{NP}$$-khó (như thuật toán cắt cực đại Goemans–Williamson).
- **Hệ động lực liên tục và Phương trình vi phân ngẫu nhiên (*ODEs & Langevin Dynamics*):** Khi cho bước nhảy $$\eta \to 0$$, các thuật toán tối ưu rời rạc biến thành hệ động lực liên tục: Gradient Descent trở thành dòng gradient $$\dot{x} = -\nabla f(x)$$, tăng tốc Nesterov ứng với phương trình dao động tắt dần $$\ddot{x} + \frac{3}{t}\dot{x} + \nabla f(x) = 0$$, còn SGD mô phỏng phương trình vi phân ngẫu nhiên Langevin.
- **Vận chuyển tối ưu (*Optimal Transport*):** Bài toán di chuyển khối lượng phân phối xác suất với chi phí nhỏ nhất của Monge–Kantorovich chính là một bài toán quy hoạch tuyến tính vô hạn chiều, nơi đối ngẫu Kantorovich khai sinh ra khoảng cách hình học Wasserstein trong AI sinh dữ liệu.

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Đại số tuyến tính](https://nglelinh.github.io/linear-algebra-self-learning/) & [Giải tích 1 và 2](https://nglelinh.github.io/calculus-self-learning/):** Hai nền tảng trực tiếp cung cấp phép chiếu trực giao, SVD, ma trận đối xứng xác định dương, xấp xỉ Taylor bậc hai và điều kiện nhân tử Lagrange.
- **[Toán rời rạc cho Khoa học Máy tính](https://nglelinh.github.io/discrete-mathematics-self-learning/):** Kết nối chặt chẽ tại Chương 10 (quy hoạch tuyến tính cho bài toán luồng mạng/ghép cặp đồ thị) và Chương 24–25 (quy hoạch số nguyên hỗn hợp MIP cho tối ưu tổ hợp).
- **[Xác suất & Thống kê](https://nglelinh.github.io/probability-and-statistics-self-learning/) & [Thống kê Bayes](https://nglelinh.github.io/bayesian-statistics-self-learning/):** Ước lượng hợp lý cực đại (MLE), hồi quy phạt LASSO/Ridge, ước lượng hậu nghiệm cực đại (MAP) và suy luận biến phân đều là các bài toán tối ưu hóa trực tiếp từ khóa học này.
- **[Hình học vi phân](https://nglelinh.github.io/differential-geometry-self-learning/) & [Học sâu](https://nglelinh.github.io/deep-learning-self-learning/):** Mở rộng tối ưu trên không gian phẳng $$\mathbb{R}^n$$ sang tối ưu trắc địa trên đa tạp Riemann (nhóm quay $$SO(n)$$, đa tạp Stiefel) và huấn luyện các kiến trúc Transformer hiện đại.

---

*English Overview: **Optimization in Data Science (Convex & Modern Optimization)** is a comprehensive bilingual curriculum of **30 chapters (370 Vietnamese and 370 English lessons)** accompanied by **181 short Manim animations**. Chapters 00–25 cover classical convex analysis, canonical LP/QP/SOCP/SDP formulations, first-order and proximal/accelerated methods, Lagrangian duality, KKT conditions, interior-point algorithms, ADMM, and mixed-integer programming (following Boyd & Vandenberghe and Nesterov). Chapters 26–29 form the **Modern Deep Learning Track** on SGD/Adam, automatic differentiation, nonconvex saddle-point landscapes, and distributed/federated optimization. Switch languages on any lesson or start at [Chapter 01 (EN)]({{ site.baseurl }}/contents/en/chapter01/).*
