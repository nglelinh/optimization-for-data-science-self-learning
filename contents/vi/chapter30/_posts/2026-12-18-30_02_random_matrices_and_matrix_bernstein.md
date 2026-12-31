---
layout: post
title: "30-02 Ma trận ngẫu nhiên, Matrix Bernstein và Ước lượng hiệp phương sai"
chapter: '30'
order: 2
categories:
- chapter30
lang: vi
lesson_type: optional
---

> **Tài liệu tham khảo miễn phí:** Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science* (2nd ed., Cambridge University Press, 2026) — bản PDF miễn phí cho mục đích tự học cá nhân: [HDP-2.pdf (UC Irvine)](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf) · trang sách: [HDP-book.html](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập**

Sau bài học này, người học có thể:
1. Hiểu vai trò của chuẩn phổ (operator norm) $$\lVert A \rVert$$ và lập luận $$\varepsilon$$-net trong việc đánh giá độ lệch ma trận ngẫu nhiên.
2. Phát biểu và áp dụng bất đẳng thức **Matrix Bernstein** cho tổng các ma trận đối xứng độc lập.
3. Đánh giá số mẫu $$N$$ cần thiết để ma trận hiệp phương sai mẫu $$\Sigma_N$$ xấp xỉ tốt ma trận hiệp phương sai thật $$\Sigma$$ theo chuẩn phổ.
4. Liên hệ kết quả tập trung ma trận với điều kiện hóa (conditioning) của bài toán tối ưu bậc hai, PCA, hồi quy Ridge và nới lỏng SDP.

</div>

## 1. Bài toán mở đầu

Trong tối ưu hóa cho học máy (PCA, hồi quy Ridge, tối ưu Newton/tựa-Newton), ta thường làm việc với ma trận hiệp phương sai thật $$\Sigma = \mathbb{E}[XX^\top] \in \mathbb{R}^{d \times d}$$ nhưng chỉ quan sát được $$N$$ mẫu độc lập cùng phân phối $$X_1, \dots, X_N \in \mathbb{R}^d$$ (kỳ vọng bằng $$0$$). Ta xấp xỉ $$\Sigma$$ bằng **ma trận hiệp phương sai mẫu**:

$$\Sigma_N = \frac{1}{N} \sum_{i=1}^{N} X_i X_i^\top.$$

Nếu chỉ dùng bất đẳng thức Hoeffding cho **từng phần tử** $$(\Sigma_N)_{jk}$$, ta có thể kiểm soát sai số phần tử $$\max_{j,k} \lvert (\Sigma_N - \Sigma)_{jk} \rvert$$. Tuy nhiên, tốc độ hội tụ của thuật toán tối ưu (như số điều kiện $$\kappa = \lambda_{\max}/\lambda_{\min}$$) lại phụ thuộc vào **chuẩn phổ** $$\lVert \Sigma_N - \Sigma \rVert$$.

**Câu hỏi:** Ta cần bao nhiêu mẫu $$N$$ (theo số chiều $$d$$) để sai số chuẩn phổ $$\lVert \Sigma_N - \Sigma \rVert$$ nhỏ hơn $$\varepsilon \lVert \Sigma \rVert$$ với xác suất cao?

## 2. Trực giác và Khám phá

Với một vector $$x$$ cố định trên mặt cầu đơn vị $$\mathbb{S}^{d-1}$$, dạng toàn phương $$x^\top (\Sigma_N - \Sigma) x = \frac{1}{N}\sum_{i=1}^N \bigl(\langle X_i, x \rangle^2 - \mathbb{E}\langle X_i, x \rangle^2\bigr)$$ là trung bình của $$N$$ biến ngẫu nhiên thực độc lập, nên tập trung cực chặt quanh $$0$$ với xác suất lỗi $$e^{-c N \varepsilon^2}$$.

Thách thức nằm ở chỗ chuẩn phổ là giá trị **lớn nhất trên vô hạn hướng** $$x \in \mathbb{S}^{d-1}$$:

$$\lVert \Sigma_N - \Sigma \rVert = \sup_{x \in \mathbb{S}^{d-1}} \lvert x^\top (\Sigma_N - \Sigma) x \rvert.$$

Hai công cụ nền tảng trong Chương 4 của Vershynin giải quyết bài toán này:

- **Lập luận $$\varepsilon$$-net (Covering Argument):** Thay toàn bộ mặt cầu $$\mathbb{S}^{d-1}$$ bằng một tập hữu hạn $$\mathcal{N}$$ (lưới $$\frac{1}{4}$$-net) có kích thước $$\lvert \mathcal{N} \rvert \le 9^d$$. Chuẩn phổ trên cả mặt cầu bị khống chế bởi $$2 \max_{x \in \mathcal{N}} \lvert x^\top (\Sigma_N - \Sigma) x \rvert$$. Áp dụng union bound chỉ tốn thêm một hệ số $$\ln(9^d) = d \ln 9$$, dẫn tới yêu cầu $$N = \Omega(d / \varepsilon^2)$$!
- **Matrix Bernstein (hàm ma trận):** Thay vì dùng $$\varepsilon$$-net phụ thuộc vào $$d$$, Matrix Bernstein dùng vết của hàm mũ ma trận $$\operatorname{tr}\exp(\lambda \sum_i S_i)$$. Khi các ma trận $$S_i$$ có **hạng thấp hoặc bị chặn chặt**, kích thước mẫu chỉ phụ thuộc vào **hạng hiệu dụng (effective rank)** và $$\ln d$$ thay vì $$d$$.

## 3. Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Chuẩn phổ và $$\varepsilon$$-net).**
- **Chuẩn phổ** (operator norm) của ma trận $$A \in \mathbb{R}^{m \times d}$$ là
  $$\lVert A \rVert = \sup_{x \in \mathbb{S}^{d-1}} \lVert Ax \rVert_2 = s_{\max}(A).$$
  Nếu $$A$$ đối xứng thực, $$\lVert A \rVert = \sup_{x \in \mathbb{S}^{d-1}} \lvert x^\top A x \rvert = \max_i \lvert \lambda_i(A) \rvert$$.
- Tập con hữu hạn $$\mathcal{N} \subset K$$ được gọi là một **$$\varepsilon$$-net** của tập compact $$K \subset \mathbb{R}^d$$ nếu mọi điểm $$x \in K$$ đều tồn tại $$x_0 \in \mathcal{N}$$ sao cho $$\lVert x - x_0 \rVert_2 \le \varepsilon$$. Với mặt cầu đơn vị $$\mathbb{S}^{d-1}$$, luôn tồn tại $$\varepsilon$$-net có số phần tử
  $$\lvert \mathcal{N} \rvert \le \left(1 + \frac{2}{\varepsilon}\right)^d.$$

</div>

<div class="textbook-lemma" markdown="1">

**Bổ đề 1 (Đánh giá chuẩn phổ trên $$\varepsilon$$-net).**
Với mọi ma trận đối xứng $$A \in \mathbb{R}^{d \times d}$$ và mọi $$\varepsilon$$-net $$\mathcal{N}$$ của $$\mathbb{S}^{d-1}$$ ($$\varepsilon \in (0, 1/2)$$), ta có

$$\lVert A \rVert \le \frac{1}{1 - 2\varepsilon} \max_{x \in \mathcal{N}} \lvert x^\top A x \rvert.$$

Đặc biệt, khi chọn $$\varepsilon = \frac{1}{4}$$ ($$\lvert \mathcal{N} \rvert \le 9^d$$), ta có $$\lVert A \rVert \le 2 \max_{x \in \mathcal{N}} \lvert x^\top A x \rvert$$.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Bất đẳng thức Matrix Bernstein).**
Cho $$S_1, \dots, S_N \in \mathbb{R}^{d \times d}$$ là các ma trận đối xứng ngẫu nhiên độc lập, có kỳ vọng $$\mathbb{E}[S_i] = 0$$ và bị chặn $$\lVert S_i \rVert \le K$$ hầu chắc chắn với mọi $$i$$. Đặt thông số phương sai ma trận:

$$\sigma^2 = \left\lVert \sum_{i=1}^{N} \mathbb{E}[S_i^2] \right\rVert.$$

Khi đó với mọi $$t \ge 0$$,

$$\mathbb{P}\left\{ \left\lVert \sum_{i=1}^{N} S_i \right\rVert \ge t \right\} \le 2d \exp\left( -\frac{t^2 / 2}{\sigma^2 + K t / 3} \right).$$

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 2 (Ước lượng hiệp phương sai mẫu bằng Matrix Bernstein).**
Cho $$X_1, \dots, X_N \in \mathbb{R}^d$$ độc lập cùng phân phối với $$\mathbb{E}[X_i] = 0$$, $$\mathbb{E}[X_i X_i^\top] = \Sigma$$, và giả sử $$\lVert X_i \rVert_2 \le \sqrt{M}$$ hầu chắc chắn. Đặt $$\Sigma_N = \frac{1}{N}\sum_{i=1}^N X_i X_i^\top$$. Khi đó tồn tại hằng số $$C > 0$$ sao cho với xác suất ít nhất $$1 - \delta$$,

$$\lVert \Sigma_N - \Sigma \rVert \le C \left( \sqrt{\frac{M \lVert \Sigma \rVert \ln(2d/\delta)}{N}} + \frac{M \ln(2d/\delta)}{N} \right).$$

*Hệ quả:* Với **hạng hiệu dụng** $$r(\Sigma) = \dfrac{\operatorname{tr}(\Sigma)}{\lVert \Sigma \rVert} \le d$$, nếu $$\lVert X_i \rVert_2^2 \approx \operatorname{tr}(\Sigma)$$ thì chỉ cần $$N = \Omega\bigl(\varepsilon^{-2} r(\Sigma) \ln(2d/\delta)\bigr)$$ mẫu để đạt $$\lVert \Sigma_N - \Sigma \rVert \le \varepsilon \lVert \Sigma \rVert$$.

</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Kích thước mẫu cho PCA / hiệp phương sai có cấu trúc hạng thấp).**
Giả sử $$d = 1000$$, ma trận hiệp phương sai thật $$\Sigma$$ có $$\lVert \Sigma \rVert = 1$$ và các giá trị riêng giảm nhanh sao cho $$\operatorname{tr}(\Sigma) = 20$$ (tức hạng hiệu dụng $$r(\Sigma) = 20 \ll 1000$$), đồng thời $$\lVert X_i \rVert_2^2 \le M = 25$$. Áp dụng Matrix Bernstein với $$S_i = \frac{1}{N}(X_i X_i^\top - \Sigma)$$:
- $$\lVert S_i \rVert \le \dfrac{M + \lVert \Sigma \rVert}{N} = \dfrac{26}{N}$$.
- $$\mathbb{E}[S_i^2] \preceq \dfrac{1}{N^2}\mathbb{E}\bigl[\lVert X_i \rVert_2^2 X_i X_i^\top\bigr] \preceq \dfrac{M}{N^2}\Sigma$$, suy ra $$\sigma^2 \le \dfrac{M \lVert \Sigma \rVert}{N} = \dfrac{25}{N}$$.

Muốn $$\mathbb{P}\{\lVert \Sigma_N - \Sigma \rVert \ge 0{,}2\} \le 0{,}01$$ ($$2d = 2000$$):

$$2000 \exp\left( -\frac{0{,}02\, N}{25 + 26 \cdot 0{,}2 / 3} \right) \le 0{,}01 \iff \frac{0{,}02\, N}{26{,}733} \ge \ln(200000) \approx 12{,}206.$$

Giải ra $$N \ge 16\,316$$. Nếu dữ liệu chỉ có $$M = 25$$ (hạng hiệu dụng $$20$$) thay vì $$M = 1000$$, số mẫu cần thiết **giảm gần 40 lần** so với trường hợp đẳng hướng $$\Sigma = I_d$$!

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (So sánh $$\varepsilon$$-net và Matrix Bernstein).**
Khi $$X_i \sim \mathcal{N}(0, I_d)$$ (đẳng hướng, $$r(\Sigma) = d$$, mọi hướng có phương sai bằng nhau), lập luận $$\varepsilon$$-net cho cỡ mẫu tối ưu $$N = O(d/\varepsilon^2)$$ (không dính thừa số $$\ln d$$). Ngược lại, khi dữ liệu gần nằm trong không gian con chiều thấp ($$r(\Sigma) \ll d$$), Matrix Bernstein vượt trội hoàn toàn nhờ thay $$d$$ bằng $$r(\Sigma) \ln d$$.

</div>

## 5. Ứng dụng

1. **Hồi quy Ridge và tối ưu bậc hai (Subsampled Newton):** Khi ước lượng Hessian $$\hat{H}_N = \frac{1}{N}\sum_{i=1}^N \nabla^2 \ell(w; z_i)$$ bằng một tập con $$N$$ mẫu, Matrix Bernstein bảo đảm $$(1-\varepsilon) H \preceq \hat{H}_N \preceq (1+\varepsilon) H$$, giúp bước Newton ngẫu nhiên giữ được tốc độ hội tụ nhanh.
2. **Phân tích thành phần chính (PCA) & Định lý Davis–Kahan:** Khoảng cách góc giữa không gian con riêng ước lượng $$\hat{U}_k$$ và không gian con riêng thật $$U_k$$ bị khống chế bởi $$\frac{\lVert \Sigma_N - \Sigma \rVert}{\lambda_k - \lambda_{k+1}}$$, nối trực tiếp từ Matrix Bernstein.
3. **Nới lỏng SDP & Community Detection (SBM):** Matrix Bernstein chứng minh ma trận kề ngẫu nhiên $$A$$ tập trung quanh kỳ vọng $$\mathbb{E}[A]$$ theo chuẩn phổ, là chìa khóa chứng minh tính chính xác của thuật toán phân cụm phổ (spectral clustering).

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Với $$d = 200$$, $$S_i$$ đối xứng độc lập kỳ vọng $$0$$, $$\lVert S_i \rVert \le 1$$, và $$\sigma^2 = 16$$, hãy dùng Matrix Bernstein tính cận trên xác suất $$\mathbb{P}\bigl\{\lVert \sum_i S_i \rVert \ge 10\bigr\}$$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $$d = 200, K = 1, \sigma^2 = 16, t = 10$$ vào Matrix Bernstein:

$$2d \exp\left(-\frac{t^2/2}{\sigma^2 + Kt/3}\right) = 400 \exp\left(-\frac{50}{16 + 10/3}\right) = 400 \exp\left(-\frac{150}{58}\right) \approx 400 \cdot 0{,}0753 \approx 30{,}1.$$

(Cận $$> 1$$ cho thấy $$t = 10$$ chưa đủ lớn so với $$\sqrt{\sigma^2 \ln(2d)} \approx \sqrt{16 \cdot 6} \approx 9{,}8$$; với $$t = 20$$ thì $$400 e^{-200/22.67} \approx 0{,}059$$.)

</details>

### Bậc 2: Hiểu khái niệm

2. Vì sao trong Matrix Bernstein xuất hiện thừa số $$2d$$ thay vì $$2$$ như trong bất đẳng thức Bernstein vô hướng?

<details markdown="1">
<summary>Đáp án</summary>

Phép chứng minh dùng $$\operatorname{tr}\exp(\lambda \sum_i S_i) = \sum_{j=1}^d \exp(\lambda \lambda_j)$$, tổng của $$d$$ giá trị riêng. Vì chỉ có $$\lambda_{\max} \le \ln \operatorname{tr}\exp(\cdot)$$, thừa số $$d$$ xuất hiện khi áp dụng bất đẳng thức Markov (cùng hệ số $$2$$ để kiểm soát cả hai đuôi $$+\lambda_{\max}$$ và $$-\lambda_{\min}$$).

</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng nếu $$A \in \mathbb{R}^{d \times d}$$ là ma trận đối xứng và $$\mathcal{N}$$ là một $$\varepsilon$$-net của $$\mathbb{S}^{d-1}$$ với $$\varepsilon < 1/2$$, thì $$\lVert A \rVert \le \frac{1}{1 - 2\varepsilon} \max_{x \in \mathcal{N}} \lvert x^\top A x \rvert$$.

<details markdown="1">
<summary>Đáp án</summary>

Chọn $$x \in \mathbb{S}^{d-1}$$ đạt $$\lvert x^\top A x \rvert = \lVert A \rVert$$, và $$x_0 \in \mathcal{N}$$ sao cho $$\lVert x - x_0 \rVert_2 \le \varepsilon$$. Dùng hằng đẳng thức $$x^\top A x - x_0^\top A x_0 = (x - x_0)^\top A x + x_0^\top A (x - x_0)$$ và bất đẳng thức tam giác:

$$\lVert A \rVert \le \lvert x_0^\top A x_0 \rvert + 2\lVert x - x_0 \rVert_2 \lVert A \rVert \le \max_{y \in \mathcal{N}} \lvert y^\top A y \rvert + 2\varepsilon \lVert A \rVert.$$

Chuyển $$2\varepsilon \lVert A \rVert$$ sang vế trái và chia cho $$1 - 2\varepsilon > 0$$ ta được điều phải chứng minh.

</details>

### Bậc 4: So sánh và Tư duy phản biện

4. Khi ước lượng $$\Sigma$$ từ mẫu trong bài toán tối ưu bậc hai có chiều $$d$$ rất lớn ($$d = 10^5$$) nhưng dữ liệu thưa hoặc phổ giảm nhanh, nên ưu tiên lập luận $$\varepsilon$$-net hay Matrix Bernstein? Nếu $$\Sigma = I_d$$ thì sao?

<details markdown="1">
<summary>Đáp án</summary>

Khi phổ giảm nhanh ($$r(\Sigma) \ll d$$), Matrix Bernstein tốt hơn hẳn vì số mẫu chỉ cỡ $$r(\Sigma) \ln d$$ thay vì $$d$$. Khi $$\Sigma = I_d$$ (mọi giá trị riêng bằng nhau, $$r(\Sigma) = d$$), lập luận $$\varepsilon$$-net (đối với vector sub-Gaussian) cho kết quả sắc nét hơn vì loại được thừa số $$\ln d$$.

</details>

### Bậc 5: Khám phá mở rộng

5. Mô phỏng trong Python ma trận hiệp phương sai mẫu $$\Sigma_N$$ từ $$N \in \{50, 200, 1000, 5000\}$$ mẫu Gaussian $$d = 100$$ với hai trường hợp: (a) $$\Sigma = I_{100}$$, (b) $$\Sigma = \operatorname{diag}(1, 1/2, 1/3, \dots, 1/100)$$. Vẽ đồ thị $$\lVert \Sigma_N - \Sigma \rVert$$ theo $$N$$ và đối chiếu với $$r(\Sigma)$$.

**Luyện tập thêm.**
Xem thêm các bài tập về định lý Davis–Kahan, phân cụm phổ và ước lượng ma trận hiệp phương sai trong *High-Dimensional Probability* (2nd ed., 2026), Chương 4.

<div class="content-box summary-box textbook-block" markdown="1">

## Tóm tắt

- **$$\varepsilon$$-net** biến bài toán chuẩn phổ trên $$\mathbb{S}^{d-1}$$ thành cực đại trên tập hữu hạn $$O((1 + 2/\varepsilon)^d)$$ điểm, cho cỡ mẫu tối ưu $$O(d/\varepsilon^2)$$ trong trường hợp đẳng hướng.
- **Matrix Bernstein** khống chế chuẩn phổ tổng ma trận đối xứng độc lập qua phương sai ma trận $$\sigma^2$$ và biên phổ $$K$$, chỉ trả giá $$\ln(2d)$$ thay vì $$d$$.
- **Hạng hiệu dụng $$r(\Sigma) = \operatorname{tr}(\Sigma)/\lVert \Sigma \rVert$$** quyết định cỡ mẫu ước lượng hiệp phương sai — rất hữu ích cho PCA, Subsampled Newton và SDP.

</div>
