---
layout: post
title: "30-01 Xác suất chiều cao và Bất đẳng thức tập trung trong Tối ưu hóa"
chapter: '30'
order: 1
categories:
- chapter30
lang: vi
lesson_type: optional
---

> **Tài liệu tham khảo miễn phí:** Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science* (2nd ed., Cambridge University Press, 2026) — bản PDF miễn phí cho mục đích tự học cá nhân: [HDP-2.pdf (UC Irvine)](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf) · trang sách: [HDP-book.html](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập**

Sau bài học này, người học có thể:
1. Giải thích vì sao trung bình của nhiều biến ngẫu nhiên độc lập tập trung quanh kỳ vọng với xác suất tiệm cận $$1$$ theo quy mô mũ (bất đẳng thức Hoeffding, Bernstein).
2. Phân biệt chuẩn sub-Gaussian ($$\|\cdot\|_{\psi_2}$$) và chuẩn sub-exponential ($$\|\cdot\|_{\psi_1}$$) và áp dụng chúng để đánh giá sai số của SGD mini-batch và phép ước lượng gradient.
3. Phát biểu và áp dụng bổ đề Johnson–Lindenstrauss (JL) cùng phương pháp kinh nghiệm Maurey trong giảm chiều, xấp xỉ bao lồi và phác thảo (sketching) bài toán tối ưu.
4. Vận dụng các giới hạn chuẩn ma trận ngẫu nhiên cơ bản (tách phổ, ước lượng hiệp phương sai mẫu) để phân tích độ ổn định và điều kiện của bài toán tối ưu lồi chiều cao.

</div>

## 1. Bài toán mở đầu

Giả sử ta cần cực tiểu hóa hàm rủi ro thực nghiệm (Empirical Risk Minimization) trên $$N$$ mẫu dữ liệu độc lập:

$$\min_{w \in \mathcal{W} \subset \mathbb{R}^d} \; \hat{L}(w) = \frac{1}{N} \sum_{i=1}^{N} \ell(w; z_i), \qquad \text{để xấp xỉ} \qquad L(w) = \mathbb{E}_{z \sim \mathcal{D}}[\ell(w; z)].$$

Trong khoa học dữ liệu hiện đại, số chiều $$d$$ có thể lên tới hàng nghìn hoặc hàng triệu. Khi ta chạy SGD với mini-batch kích thước $$B$$, mỗi bước chỉ dùng gradient ngẫu nhiên $$\hat{g}_t = \frac{1}{B}\sum_{j \in \mathcal{B}_t} \nabla \ell(w_t; z_j)$$ thay cho gradient thật $$g_t = \nabla L(w_t)$$. Đồng thời, với bài toán tối ưu trên bao lồi $$\operatorname{conv}(T) \subset \mathbb{R}^d$$, định lý Carathéodory đòi hỏi tới $$d + 1$$ đỉnh để biểu diễn chính xác một điểm — quá đắt khi $$d$$ lớn.

**Câu hỏi:** Ta cần bao nhiêu mẫu $$B$$ (hoặc bao nhiêu đỉnh $$k$$, hoặc số chiều chiếu $$m$$) để sai số xấp xỉ nhỏ hơn $$\varepsilon > 0$$ với xác suất ít nhất $$1 - \delta$$, sao cho **không phụ thuộc nặng vào số chiều $$d$$**?

## 2. Trực giác và Khám phá

Trong không gian $$\mathbb{R}^d$$ với $$d$$ lớn, xác suất hành xử rất khác trực giác 2D/3D:

- **Hiện tượng tập trung độ đo (Concentration of Measure):** Dù từng mẫu $$X_i$$ biến động ngẫu nhiên trong $$[a_i, b_i]$$, các sai lệch dương và âm tự triệt tiêu khi cộng lại. Do đó xác suất để $$\left\lvert \frac{1}{N}\sum_{i=1}^N (X_i - \mathbb{E}[X_i]) \right\rvert \ge t$$ giảm theo **hàm mũ** $$e^{-c N t^2}$$, mạnh hơn rất nhiều so với $$O(1/(Nt^2))$$ từ bất đẳng thức Chebyshev.
- **Thể tích và hình cầu chiều cao:** Một vector Gaussian chuẩn $$g \sim \mathcal{N}(0, I_d)$$ hầu như **không** nằm gần gốc tọa độ $$0$$; thay vào đó, chuẩn $$\lVert g \rVert_2$$ tập trung cực chặt quanh một lớp vỏ mỏng gần bán kính $$\sqrt{d}$$ với độ dày $$O(1)$$.
- **Sức mạnh của xấp xỉ ngẫu nhiên:** Nếu ta chấp nhận sai số $$\varepsilon$$ thay vì biểu diễn chính xác, định lý Maurey (ứng dụng trực tiếp cho Frank–Wolfe) cho phép xấp xỉ điểm trong bao lồi chỉ bằng $$k = O(1/\varepsilon^2)$$ đỉnh — **hoàn toàn độc lập với $$d$$**. Tương tự, bổ đề Johnson–Lindenstrauss cho phép chiếu $$n$$ điểm từ $$\mathbb{R}^d$$ xuống $$\mathbb{R}^m$$ với $$m = O(\varepsilon^{-2} \ln n)$$ mà vẫn bảo toàn gần đúng mọi khoảng cách cặp.


<div class="reel-video" style="text-align:center;margin:1.5rem 0;"><video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{ site.baseurl }/public/videos/reels/opt-3001-high-dim-concentration.mp4"></video></div>

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Phương pháp kinh nghiệm Maurey — xấp xỉ bao lồi).**
Cho tập $$T \subset \mathbb{R}^d$$ có đường kính $$\operatorname{diam}(T) \le 1$$ và $$x \in \operatorname{conv}(T)$$. Với mọi số nguyên dương $$k$$, tồn tại $$k$$ điểm $$x_1, \dots, x_k \in T$$ (có thể lặp lại) sao cho

$$\left\lVert x - \frac{1}{k}\sum_{j=1}^{k} x_j \right\rVert_2 \le \frac{1}{\sqrt{k}}.$$

</div>

<div class="textbook-proof" markdown="1">

*Chứng minh.* Vì $$x \in \operatorname{conv}(T)$$, tồn tại $$z_1, \dots, z_m \in T$$ và trọng số $$\lambda_i \ge 0$$, $$\sum_{i=1}^m \lambda_i = 1$$ sao cho $$x = \sum_{i=1}^m \lambda_i z_i$$. Ta tịnh tiến để $$\lVert z_i \rVert_2 \le 1$$ (hoặc dùng $$\operatorname{diam}(T) \le 1$$). Định nghĩa vector ngẫu nhiên $$Z$$ nhận giá trị $$z_i$$ với xác suất $$\lambda_i$$; khi đó $$\mathbb{E}[Z] = x$$. Lấy $$Z_1, \dots, Z_k$$ là $$k$$ bản sao độc lập cùng phân phối với $$Z$$, đặt $$\bar{Z} = \frac{1}{k}\sum_{j=1}^k Z_j$$. Khi đó:

$$\mathbb{E}\left\lVert \bar{Z} - x \right\rVert_2^2 = \frac{1}{k^2} \sum_{j=1}^{k} \mathbb{E}\left\lVert Z_j - x \right\rVert_2^2 = \frac{1}{k}\bigl(\mathbb{E}\lVert Z \rVert_2^2 - \lVert x \rVert_2^2\bigr) \le \frac{1}{k}\mathbb{E}\lVert Z \rVert_2^2 \le \frac{1}{k}.$$

Vì kỳ vọng không vượt quá $$1/k$$, tồn tại ít nhất một hiện thực $$(x_1, \dots, x_k)$$ sao cho $$\left\lVert \frac{1}{k}\sum_{j=1}^k x_j - x \right\rVert_2 \le \frac{1}{\sqrt{k}}$$. $$\square$$

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Chuẩn sub-Gaussian và sub-exponential).**
Cho biến ngẫu nhiên thực $$X$$:
- Chuẩn **sub-Gaussian** của $$X$$ được định nghĩa là

$$\lVert X \rVert_{\psi_2} = \inf\left\{ t > 0 : \mathbb{E}\left[\exp\left(\frac{X^2}{t^2}\right)\right] \le 2 \right\}.$$

- Chuẩn **sub-exponential** của $$X$$ được định nghĩa là

$$\lVert X \rVert_{\psi_1} = \inf\left\{ t > 0 : \mathbb{E}\left[\exp\left(\frac{\lvert X \rvert}{t}\right)\right] \le 2 \right\}.$$

Mối liên hệ nền tảng: $$X$$ là sub-Gaussian khi và chỉ khi $$X^2$$ là sub-exponential, hơn nữa $$\lVert X^2 \rVert_{\psi_1} = \lVert X \rVert_{\psi_2}^2$$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 2 (Bất đẳng thức Hoeffding tổng quát).**
Cho $$X_1, \dots, X_N$$ là các biến ngẫu nhiên độc lập, kỳ vọng bằng $$0$$ và sub-Gaussian. Khi đó tồn tại hằng số tuyệt đối $$c > 0$$ sao cho với mọi $$t \ge 0$$,

$$\mathbb{P}\left\{ \left\lvert \sum_{i=1}^{N} X_i \right\rvert \ge t \right\} \le 2\exp\left( -\frac{c\, t^2}{\sum_{i=1}^{N} \lVert X_i \rVert_{\psi_2}^2} \right).$$

*Trường hợp bị chặn:* Nếu $$X_i \in [a_i, b_i]$$ độc lập và $$\mathbb{E}[X_i] = 0$$, ta có dạng hằng số tường minh

$$\mathbb{P}\left\{ \left\lvert \sum_{i=1}^{N} X_i \right\rvert \ge t \right\} \le 2\exp\left( -\frac{2t^2}{\sum_{i=1}^{N} (b_i - a_i)^2} \right).$$

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 3 (Bất đẳng thức Bernstein).**
Cho $$X_1, \dots, X_N$$ là các biến ngẫu nhiên độc lập, kỳ vọng bằng $$0$$ và sub-exponential. Đặt $$K = \max_i \lVert X_i \rVert_{\psi_1}$$. Khi đó tồn tại hằng số tuyệt đối $$c > 0$$ sao cho với mọi $$t \ge 0$$,

$$\mathbb{P}\left\{ \left\lvert \sum_{i=1}^{N} X_i \right\rvert \ge t \right\} \le 2\exp\left( -c \min\left( \frac{t^2}{K^2 N}, \; \frac{t}{K} \right) \right).$$

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 4 (Bổ đề Johnson–Lindenstrauss — giảm chiều bảo toàn khoảng cách).**
Cho $$\mathcal{X} \subset \mathbb{R}^d$$ gồm $$N$$ điểm và $$\varepsilon \in (0, 1)$$. Với $$m \ge C \varepsilon^{-2} \ln N$$ (trong đó $$C > 0$$ là hằng số tuyệt đối), tồn tại ánh xạ tuyến tính (chẳng hạn chiếu ngẫu nhiên Gaussian chuẩn hóa $$Q = \frac{1}{\sqrt{m}} G$$) sao cho với mọi $$x, y \in \mathcal{X}$$,

$$(1 - \varepsilon)\lVert x - y \rVert_2 \le \lVert Qx - Qy \rVert_2 \le (1 + \varepsilon)\lVert x - y \rVert_2.$$

</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Chọn kích thước mini-batch bằng bất đẳng thức Hoeffding).**
Giả sử từng thành phần tổn thất $$\ell(w; z_i)$$ bị chặn trong đoạn $$[0, 1]$$. Ta muốn sai số giữa tổn thất thực nghiệm $$\hat{L}(w)$$ và tổn thất kỳ vọng $$L(w)$$ thỏa $$\lvert \hat{L}(w) - L(w) \rvert < \varepsilon = 0{,}05$$ với xác suất ít nhất $$1 - \delta = 0{,}99$$ ($$\delta = 0{,}01$$). Cần tối thiểu bao nhiêu mẫu $$N$$?

*Lời giải.* Đặt $$X_i = \ell(w; z_i) - \mathbb{E}[\ell(w; z_i)] \in [-1, 1]$$ với $$b_i - a_i = 1$$. Áp dụng Hoeffding với $$t = N\varepsilon$$:

$$\mathbb{P}\bigl\{ \lvert \hat{L}(w) - L(w) \rvert \ge \varepsilon \bigr\} \le 2\exp(-2N\varepsilon^2) \le \delta.$$

Giải tìm $$N$$:

$$N \ge \frac{1}{2\varepsilon^2} \ln\left(\frac{2}{\delta}\right) = \frac{1}{2 \cdot (0{,}05)^2} \ln(200) = 200 \cdot \ln(200) \approx 200 \cdot 5{,}2983 \approx 1060.$$

Chỉ cần $$N = 1060$$ mẫu, **hoàn toàn không phụ thuộc vào số chiều $$d$$** của $$w$$!

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Kiểm chứng kích thước bao phủ của Maurey).**
Với tập $$T \subset \mathbb{R}^{10000}$$ có đường kính $$1$$, ta muốn xấp xỉ $$x \in \operatorname{conv}(T)$$ với sai số Euclid $$\le 0{,}1$$. Theo định lý Carathéodory cần tới $$10001$$ đỉnh để biểu diễn chính xác. Theo định lý Maurey, chỉ cần chọn

$$\frac{1}{\sqrt{k}} \le 0{,}1 \iff k \ge 100$$

đỉnh từ $$T$$ với trọng số đều $$1/100$$. Số đỉnh giảm hơn $$100$$ lần và không đổi ngay cả khi $$d = 10^9$$.

</div>

## 5. Ứng dụng

1. **SGD mini-batch và ước lượng gradient:** Hoeffding và Bernstein định lượng chính xác độ tin cậy (high-probability bounds) của sai số gradient ngẫu nhiên khi hàm mất mát có đuôi sub-Gaussian hoặc bị chặn.
2. **Thuật toán Frank–Wolfe (Conditional Gradient):** Định lý Maurey giải thích trực tiếp tốc độ hội tụ $$O(1/k)$$ của biến thể Frank–Wolfe và tính thưa (sparsity) của nghiệm sau $$k$$ vòng lặp.
3. **Sketching và giảm chiều bài toán tối ưu bậc hai / hồi quy bình phương tối thiểu:** Bổ đề Johnson–Lindenstrauss cho phép nén ma trận dữ liệu $$A \in \mathbb{R}^{N \times d}$$ ($$N \gg d$$) về $$QA \in \mathbb{R}^{m \times d}$$ trước khi giải $$\min_x \lVert Ax - b \rVert_2^2$$.
4. **Học thống kê và ước lượng ma trận hiệp phương sai:** Bất đẳng thức Bernstein ma trận (Chương 4 của Vershynin) và độ phức tạp Rademacher (Chương 6, 8) kiểm soát sai số tổng quát hóa đồng đều trên cả lớp hàm $$\mathcal{W}$$.
5. **Compressed Sensing, Lasso và SDP:** Chương 9 (Matrices Deviations trên tập lồi/nón) chứng minh điều kiện khôi phục thưa khi số đo $$m$$ chỉ cỡ $$O(s \ln(d/s))$$.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Với $$X_i \in [-2, 2]$$ độc lập và $$\mathbb{E}[X_i] = 0$$, tìm số mẫu $$N$$ nhỏ nhất theo bất đẳng thức Hoeffding để $$\mathbb{P}\bigl\{\lvert \bar{X}_N \rvert \ge 0{,}1\bigr\} \le 0{,}05$$.

<details markdown="1">
<summary>Đáp án</summary>

Ở đây $$b_i - a_i = 4$$, nên $$\sum_{i=1}^N (b_i - a_i)^2 = 16N$$. Áp dụng Hoeffding:

$$2\exp\left(-\frac{2(N \cdot 0{,}1)^2}{16N}\right) = 2\exp\left(-\frac{N}{800}\right) \le 0{,}05 \implies N \ge 800\ln(40) \approx 2952.$$

</details>

### Bậc 2: Hiểu khái niệm

2. Giải thích vì sao nếu $$g \sim \mathcal{N}(0, I_d)$$ thì $$\lVert g \rVert_2^2$$ là biến ngẫu nhiên sub-exponential mà không phải sub-Gaussian.

<details markdown="1">
<summary>Đáp án</summary>

Mỗi thành phần $$g_i \sim \mathcal{N}(0, 1)$$ là sub-Gaussian, do đó bình phương $$g_i^2$$ là sub-exponential (phân phối $$\chi_1^2$$ có đuôi giảm cỡ $$e^{-ct}$$ chứ không phải $$e^{-ct^2}$$). Tổng $$d$$ biến độc lập $$g_1^2 + \dots + g_d^2$$ vì vậy là sub-exponential.

</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng nếu $$X_1, \dots, X_N$$ độc lập, bị chặn trong $$[0, 1]$$, thì với mọi $$\varepsilon > 0$$:

$$\mathbb{P}\bigl\{ \bar{X}_N - \mathbb{E}[\bar{X}_N] \ge \varepsilon \bigr\} \le \exp(-2N\varepsilon^2).$$

<details markdown="1">
<summary>Đáp án</summary>

Dùng bất đẳng thức Markov cho $$\exp(\lambda \sum_{i=1}^N (X_i - \mathbb{E}[X_i]))$$ với $$\lambda > 0$$, kết hợp bổ đề Hoeffding $$\mathbb{E}[e^{\lambda(X_i - \mathbb{E}[X_i])}] \le e^{\lambda^2/8}$$ cho biến ngẫu nhiên thuộc $$[0, 1]$$. Thu được $$\exp\bigl(-\lambda N \varepsilon + \frac{N\lambda^2}{8}\bigr)$$. Tối ưu theo $$\lambda = 4\varepsilon$$ cho cận $$\exp(-2N\varepsilon^2)$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

4. So sánh bất đẳng thức Markov/Chebyshev với bất đẳng thức Hoeffding và Bernstein khi áp dụng cho việc chọn kích thước mini-batch trong SGD: khi nào Bernstein chặt hơn Hoeffding rõ rệt?

<details markdown="1">
<summary>Đáp án</summary>

Chebyshev chỉ cho tốc độ $$O(1/(N\varepsilon^2))$$, cần cỡ mẫu tỷ lệ với $$1/\delta$$ khi muốn xác suất tin cậy cao $$1 - \delta$$. Hoeffding và Bernstein cải thiện phụ thuộc $$\delta$$ thành $$O(\ln(1/\delta))$$. Trong trường hợp phương sai từng mẫu $$\sigma^2$$ rất nhỏ so với cận biên $$M$$ (ví dụ dữ liệu thưa), dạng phương sai của Bernstein cho cận chặt hơn hẳn Hoeffding vì dùng $$\sigma^2$$ thay vì $$M^2$$ ở hạng tử Gaussian.

</details>

### Bậc 5: Khám phá mở rộng

5. Hãy thiết kế một thí nghiệm nhỏ bằng Python (chọn $$d = 500$$, $$N = 100$$ điểm trên mặt cầu đơn vị) để kiểm chứng thực nghiệm bổ đề Johnson–Lindenstrauss với phép chiếu Gaussian $$Q = \frac{1}{\sqrt{m}} G$$ khi thay đổi $$m \in \{20, 50, 100, 200\}$$, và so sánh với cận lý thuyết $$m \approx \varepsilon^{-2} \ln N$$.

**Luyện tập thêm.**
Đọc thêm các bài tập chọn lọc (đặc biệt về chuẩn $$\psi_2$$, $$\psi_1$$, định lý tập trung của hàm Lipschitz và Matrix Bernstein) trong *High-Dimensional Probability* (2nd ed., 2026) — Chương 2, 3, 4 và 5.

<div class="content-box summary-box textbook-block" markdown="1">

## Tóm tắt

- **Xấp xỉ không phụ thuộc số chiều:** Phương pháp kinh nghiệm Maurey cho phép xấp xỉ điểm trong bao lồi bằng $$k$$ đỉnh với sai số $$O(1/\sqrt{k})$$.
- **Tập trung tổng độc lập:** Hoeffding xử lý biến sub-Gaussian (hoặc bị chặn), Bernstein xử lý biến sub-exponential (như bình phương chuẩn vector Gaussian) với hai chế độ đuôi Gaussian và đuôi mũ.
- **Giảm chiều:** Bổ đề Johnson–Lindenstrauss bảo toàn khoảng cách cặp cho $$N$$ điểm với $$m = O(\varepsilon^{-2} \ln N)$$ chiều.
- **Lộ trình đọc tiếp trong Vershynin (2026):** Chương 2 (Hoeffding/Bernstein) $$\to$$ Chương 3 (Vector ngẫu nhiên & JL) $$\to$$ Chương 4 (Ma trận ngẫu nhiên & ước lượng hiệp phương sai) $$\to$$ Chương 5–6 (Hàm Lipschitz, Hanson–Wright, Symmetrization) $$\to$$ Chương 8–9 (Chaining, Rademacher, Compressed Sensing & Lasso).

</div>
