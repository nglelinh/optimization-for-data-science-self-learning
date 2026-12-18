---
layout: post
title: "30-03 Hanson–Wright, Độ phức tạp Rademacher và Khôi phục thưa (Lasso)"
chapter: '30'
order: 3
categories:
- chapter30
lang: vi
lesson_type: optional
---

> **Tài liệu tham khảo miễn phí:** Roman Vershynin, *High-Dimensional Probability: An Introduction with Applications in Data Science* (2nd ed., Cambridge University Press, 2026) — bản PDF miễn phí cho mục đích tự học cá nhân: [HDP-2.pdf (UC Irvine)](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-2.pdf) · trang sách: [HDP-book.html](https://www.math.uci.edu/~rvershyn/papers/HDP-book/HDP-book.html).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập**

Sau bài học này, người học có thể:
1. Phát biểu và áp dụng bất đẳng thức **Hanson–Wright** để kiểm soát độ tập trung của các dạng toàn phương ngẫu nhiên $$X^\top A X$$.
2. Hiểu kỹ thuật **đối xứng hóa (Symmetrization)** và sử dụng **độ phức tạp Rademacher** để khống chế sai số tổng quát hóa đồng đều trong học máy (ERM).
3. Định nghĩa **bề rộng Gaussian** (Gaussian width) $$w(T)$$ và liên hệ với **bất đẳng thức lệch ma trận** (Matrix Deviation Inequality).
4. Giải thích vì sao bài toán tối ưu lồi **Lasso** ($$\ell_1$$-minimization) khôi phục chính xác tín hiệu $$s$$-thưa trong $$\mathbb{R}^d$$ chỉ với $$m = O(s \ln(d/s))$$ phép đo ngẫu nhiên.

</div>

## 1. Bài toán mở đầu

Trong khoa học dữ liệu chiều cao, ta thường gặp bài toán hồi quy tuyến tính thiếu định thức ($$m \ll d$$):

$$y = A x^* + \xi, \qquad A \in \mathbb{R}^{m \times d}, \; x^* \in \mathbb{R}^d.$$

Hệ vô số nghiệm nếu $$x^*$$ tùy ý. Tuy nhiên, nếu $$x^*$$ là vector **$$s$$-thưa** (chỉ có tối đa $$s$$ tọa độ khác $$0$$, ký hiệu $$\lVert x^* \rVert_0 \le s$$), ta có thể giải bài toán tối ưu lồi **Basis Pursuit / Lasso**:

$$\min_{x \in \mathbb{R}^d} \; \lVert x \rVert_1 \quad \text{sao cho} \quad Ax = Ax^* \qquad \text{(hoặc } \min_{x \in \mathbb{R}^d} \frac{1}{2m}\lVert Ax - y \rVert_2^2 + \lambda \lVert x \rVert_1 \text{)}.$$

Song song đó, trong bài toán học có giám sát (ERM), ta không chỉ cần $$\hat{L}(w) \approx L(w)$$ tại **một** vector $$w$$ cố định mà phải kiểm soát đồng đều $$\sup_{w \in \mathcal{W}} \lvert \hat{L}(w) - L(w) \rvert$$ trên **toàn bộ** tập giả thuyết $$\mathcal{W}$$.

**Câu hỏi:** Đại lượng hình học nào đo đúng "độ lớn hiệu dụng" của một tập $$\mathcal{W}$$ (hoặc tập vector thưa) để quyết định sai số tổng quát hóa của ERM và số đo $$m$$ tối thiểu cho Lasso?

## 2. Trực giác và Khám phá

Ba công cụ nối tiếp nhau trong Chương 6–9 của Vershynin giải quyết trọn vẹn bài toán này:

- **Hanson–Wright (Chương 6):** Tổng các bình phương hoặc dạng toàn phương $$X^\top A X$$ là nền tảng của sai số hồi quy bình phương tối thiểu và chuẩn $$\lVert Ax \rVert_2^2$$. Dù các phần tử của $$X^\top A X$$ phụ thuộc lẫn nhau, nếu các tọa độ $$X_i$$ độc lập và sub-Gaussian, $$X^\top A X$$ vẫn tập trung quanh $$\mathbb{E}[X^\top A X]$$ theo cả chuẩn Frobenius $$\lVert A \rVert_F$$ (đuôi Gaussian) và chuẩn phổ $$\lVert A \rVert$$ (đuôi mũ).
- **Đối xứng hóa và độ phức tạp Rademacher (Chương 6–8):** Thay vì tính trực tiếp $$\mathbb{E}\sup_{f \in \mathcal{F}} \lvert \frac{1}{N}\sum_{i=1}^N (f(z_i) - \mathbb{E}f(z_i)) \rvert$$, ta nhân thêm các dấu ngẫu nhiên Rademacher $$\varepsilon_i \in \{-1, +1\}$$ để đo mức độ lớp hàm $$\mathcal{F}$$ "khớp được nhiễu ngẫu nhiên".
- **Bề rộng Gaussian và độ lệch ma trận (Chương 7 & 9):** Đối với một tập $$T \subset \mathbb{R}^d$$, bề rộng Gaussian $$w(T) = \mathbb{E}\sup_{x \in T} \langle g, x \rangle$$ ($$g \sim \mathcal{N}(0, I_d)$$) thay thế vai trò của số chiều $$d$$! Với tập các vector $$s$$-thưa có chuẩn đơn vị trong $$\mathbb{R}^d$$, bề rộng Gaussian bình phương chỉ là $$w(T)^2 \asymp s \ln(d/s) \ll d$$. Do đó chỉ cần $$m \gtrsim s \ln(d/s)$$ phép đo ngẫu nhiên là đủ cho khôi phục thưa!

## 3. Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">

**Định lý 1 (Bất đẳng thức Hanson–Wright).**
Cho $$X = (X_1, \dots, X_d)^\top \in \mathbb{R}^d$$ là vector ngẫu nhiên gồm các tọa độ độc lập, kỳ vọng bằng $$0$$ và thỏa $$\lVert X_i \rVert_{\psi_2} \le K$$. Với mọi ma trận thực $$A \in \mathbb{R}^{d \times d}$$, tồn tại hằng số tuyệt đối $$c > 0$$ sao cho với mọi $$t \ge 0$$,

$$\mathbb{P}\Bigl\{ \bigl\lvert X^\top A X - \mathbb{E}[X^\top A X] \bigr\rvert \ge t \Bigr\} \le 2\exp\left( -c \min\left( \frac{t^2}{K^4 \lVert A \rVert_F^2}, \; \frac{t}{K^2 \lVert A \rVert} \right) \right).$$

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Độ phức tạp Rademacher thực nghiệm).**
Cho lớp hàm $$\mathcal{F}$$ trên không gian mẫu và tập dữ liệu $$S = (z_1, \dots, z_N)$$. Gọi $$\varepsilon_1, \dots, \varepsilon_N$$ là các biến ngẫu nhiên Rademacher độc lập ($$\mathbb{P}\{\varepsilon_i = 1\} = \mathbb{P}\{\varepsilon_i = -1\} = \frac{1}{2}$$). **Độ phức tạp Rademacher thực nghiệm** của $$\mathcal{F}$$ trên $$S$$ là

$$\hat{\mathcal{R}}_S(\mathcal{F}) = \mathbb{E}_{\varepsilon}\left[ \sup_{f \in \mathcal{F}} \frac{1}{N} \sum_{i=1}^{N} \varepsilon_i f(z_i) \right].$$

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 2 (Bổ đề đối xứng hóa và cận tổng quát hóa ERM).**
Cho $$z_1, \dots, z_N$$ độc lập cùng phân phối và lớp hàm $$\mathcal{F}$$. Ta có bất đẳng thức đối xứng hóa:

$$\mathbb{E}\left[ \sup_{f \in \mathcal{F}} \left\lvert \frac{1}{N}\sum_{i=1}^{N} \bigl(f(z_i) - \mathbb{E}[f(z_i)]\bigr) \right\rvert \right] \le 2\, \mathbb{E}\bigl[\hat{\mathcal{R}}_S(\mathcal{F})\bigr].$$

Hơn nữa, nếu $$f(z) \in [0, 1]$$ với mọi $$f \in \mathcal{F}$$, kết hợp bất đẳng thức hiệu bị chặn (McDiarmid) cho ta với xác suất ít nhất $$1 - \delta$$, đồng thời với mọi $$f \in \mathcal{F}$$:

$$\mathbb{E}[f(z)] - \frac{1}{N}\sum_{i=1}^{N} f(z_i) \le 2\, \hat{\mathcal{R}}_S(\mathcal{F}) + 3\sqrt{\frac{\ln(2/\delta)}{2N}}.$$

</div>

<div class="textbook-definition" markdown="1">

**Định nghĩa 2 (Bề rộng Gaussian và Độ lệch ma trận).**
Cho tập bị chặn $$T \subset \mathbb{R}^d$$ và vector Gaussian chuẩn $$g \sim \mathcal{N}(0, I_d)$$. **Bề rộng Gaussian** (Gaussian width) của $$T$$ là

$$w(T) = \mathbb{E}\left[ \sup_{x \in T} \langle g, x \rangle \right].$$

Bình phương bề rộng Gaussian $$d_{\text{eff}}(T) = w(T)^2$$ được xem là **số chiều hiệu dụng** của tập $$T$$ (với mặt cầu đơn vị $$T = \mathbb{S}^{d-1}$$, ta có $$w(\mathbb{S}^{d-1}) \approx \sqrt{d}$$ và $$w(\mathbb{S}^{d-1})^2 \approx d$$).

</div>

<div class="textbook-theorem" markdown="1">

**Định lý 3 (Bất đẳng thức lệch ma trận — Matrix Deviation Inequality).**
Cho $$A \in \mathbb{R}^{m \times d}$$ là ma trận có các hàng độc lập, đẳng hướng ($$\mathbb{E}[A_i A_i^\top] = I_d$$) và sub-Gaussian ($$\lVert A_i \rVert_{\psi_2} \le K$$). Với mọi tập con bị chặn $$T \subset \mathbb{R}^d$$, đặt $$\operatorname{rad}(T) = \sup_{x \in T} \lVert x \rVert_2$$. Khi đó tồn tại hằng số $$C_K > 0$$ (chỉ phụ thuộc $$K$$) sao cho:

$$\mathbb{E}\left[ \sup_{x \in T} \bigl\lvert \lVert Ax \rVert_2 - \sqrt{m}\lVert x \rVert_2 \bigr\rvert \right] \le C_K \cdot w(T).$$

*Hệ quả khôi phục thưa (Lasso / Basis Pursuit):* Với tập các vector đơn vị $$s$$-thưa (hay giao của mặt cầu $$\mathbb{S}^{d-1}$$ với nón tiếp tuyến của quả cầu $$\ell_1$$ tại điểm $$s$$-thưa), ta có $$w(T) \le C\sqrt{s \ln(2d/s)}$$. Do đó, khi

$$m \ge C_1 \varepsilon^{-2} s \ln\left(\frac{2d}{s}\right),$$

phép nhúng ngẫu nhiên $$A/\sqrt{m}$$ bảo toàn gần như đẳng cự mọi hướng thưa (điều kiện **Restricted Isometry / Restricted Eigenvalue**), đảm bảo Lasso khôi phục chính xác (hoặc ổn định với nhiễu) vector $$x^*$$.

</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Số phép đo cho khôi phục thưa so với lấy mẫu đầy đủ).**
Xét tín hiệu $$x^* \in \mathbb{R}^d$$ với $$d = 10\,000$$ nhưng chỉ có $$s = 20$$ thành phần khác $$0$$.
- Không tận dụng tính thưa: cần $$m \ge d = 10\,000$$ phép đo để giải hệ $$Ax = y$$.
- Dùng Lasso + bất đẳng thức lệch ma trận: đại lượng $$s \ln(2d/s)$$ bằng
  $$20 \cdot \ln\left(\frac{20\,000}{20}\right) = 20 \cdot \ln(1000) \approx 20 \cdot 6{,}908 \approx 138{,}2.$$
  Chỉ cần cỡ $$m \sim C s \ln(2d/s)$$ (khoảng vài trăm đến nghìn phép đo tùy độ chính xác và mức nhiễu), nhỏ hơn rất nhiều so với $$d = 10\,000$$.

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Độ phức tạp Rademacher của mô hình tuyến tính ràng buộc chuẩn $$\ell_2$$).**
Xét lớp hàm tuyến tính $$\mathcal{F}_B = \{x \mapsto \langle w, x \rangle : \lVert w \rVert_2 \le B\}$$ trên dữ liệu $$x_1, \dots, x_N$$ thỏa $$\lVert x_i \rVert_2 \le R$$. Tính trực tiếp độ phức tạp Rademacher:

$$\hat{\mathcal{R}}_S(\mathcal{F}_B) = \frac{1}{N} \mathbb{E}_\varepsilon \left[ \sup_{\lVert w \rVert_2 \le B} \left\langle w, \sum_{i=1}^{N} \varepsilon_i x_i \right\rangle \right] = \frac{B}{N} \mathbb{E}_\varepsilon \left\lVert \sum_{i=1}^{N} \varepsilon_i x_i \right\rVert_2.$$

Áp dụng bất đẳng thức Jensen ($$\mathbb{E}\sqrt{Z} \le \sqrt{\mathbb{E}Z}$$) và tính trực giao $$\mathbb{E}[\varepsilon_i \varepsilon_j] = \delta_{ij}$$:

$$\hat{\mathcal{R}}_S(\mathcal{F}_B) \le \frac{B}{N} \sqrt{ \sum_{i=1}^{N} \lVert x_i \rVert_2^2 } \le \frac{B R}{\sqrt{N}}.$$

Cận sai số tổng quát hóa giảm theo $$O(BR / \sqrt{N})$$ và **không hề phụ thuộc vào số chiều $$d$$** — lý giải hiệu quả của regularizer $$\ell_2$$ (Ridge / SVM).

</div>

## 5. Ứng dụng

1. **Hồi quy Lasso và Elastic Net:** Điều kiện Restricted Eigenvalue (suy từ bất đẳng thức lệch ma trận) đảm bảo hàm mục tiêu lồi $$\frac{1}{2m}\lVert Ax - y \rVert_2^2 + \lambda \lVert x \rVert_1$$ có tính lồi mạnh trên nón sai số, giúp đạt sai số ước lượng $$\lVert \hat{x} - x^* \rVert_2 = O\bigl(\sigma\sqrt{\frac{s \ln d}{m}}\bigr)$$.
2. **SVM và mạng nơ-ron có ràng buộc chuẩn:** Bổ đề co Rademacher (Talagrand's Contraction Lemma, Chương 6) kết hợp với độ phức tạp Rademacher của lớp tuyến tính chặn trực tiếp sai số tổng quát hóa khi hàm mất mát Lipschitz (hinge, logistic).
3. **Ước lượng dạng toàn phương & thống kê đồ thị:** Bất đẳng thức Hanson–Wright là công cụ chủ đạo khi phân tích sai số dự báo $$\lVert A(\hat{x} - x^*) \rVert_2^2$$ và thuật toán phân tích phổ.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Với $$d = 5000$$, $$s = 15$$, hãy tính giá trị $$s \ln(2d/s)$$ và so sánh tỉ lệ với số chiều đầy đủ $$d$$.

<details markdown="1">
<summary>Đáp án</summary>

$$s \ln\left(\frac{2d}{s}\right) = 15 \ln\left(\frac{10000}{15}\right) = 15 \ln(666{,}67) \approx 15 \cdot 6{,}502 \approx 97{,}5.$$

Tỉ lệ $$\dfrac{s \ln(2d/s)}{d} \approx \dfrac{97{,}5}{5000} \approx 0{,}0195$$ (chưa đến $$2\%$$ số chiều gốc).

</details>

### Bậc 2: Hiểu khái niệm

2. Giải thích vì sao trong bất đẳng thức Hanson–Wright xuất hiện đồng thời hai chuẩn $$\lVert A \rVert_F$$ và $$\lVert A \rVert$$ của ma trận $$A$$.

<details markdown="1">
<summary>Đáp án</summary>

Bình phương chuẩn Frobenius $$\lVert A \rVert_F^2$$ đóng vai trò **phương sai** của dạng toàn phương $$X^\top A X$$ (quyết định đuôi Gaussian $$e^{-ct^2/\lVert A \rVert_F^2}$$ khi $$t$$ vừa phải), còn chuẩn phổ $$\lVert A \rVert$$ đóng vai trò **biên độ lớn nhất trên một hướng** (quyết định đuôi sub-exponential $$e^{-ct/\lVert A \rVert}$$ khi $$t$$ lớn).

</details>

### Bậc 3: Phân tích và Chứng minh

3. Dùng bất đẳng thức Jensen để chứng minh $$w(T) \le \sqrt{d} \cdot \sup_{x \in T} \lVert x \rVert_2$$ với mọi tập bị chặn $$T \subset \mathbb{R}^d$$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng Cauchy–Schwarz cho mọi $$x \in T$$: $$\langle g, x \rangle \le \lVert g \rVert_2 \lVert x \rVert_2 \le \lVert g \rVert_2 \operatorname{rad}(T)$$. Lấy cực đại theo $$x \in T$$ rồi lấy kỳ vọng:

$$w(T) \le \operatorname{rad}(T) \cdot \mathbb{E}\lVert g \rVert_2 \le \operatorname{rad}(T) \cdot \sqrt{\mathbb{E}\lVert g \rVert_2^2} = \sqrt{d} \cdot \operatorname{rad}(T).$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

4. So sánh độ phức tạp Rademacher của lớp tuyến tính có ràng buộc chuẩn $$\ell_2$$ ($$\lVert w \rVert_2 \le B$$, dữ liệu $$\lVert x_i \rVert_2 \le R$$) với lớp có ràng buộc chuẩn $$\ell_1$$ ($$\lVert w \rVert_1 \le B$$, dữ liệu $$\lVert x_i \rVert_\infty \le R_\infty$$). Khi nào ràng buộc $$\ell_1$$ vượt trội?

<details markdown="1">
<summary>Đáp án</summary>

Ràng buộc $$\ell_2$$ cho cận $$O(BR / \sqrt{N})$$. Ràng buộc $$\ell_1$$ cho cận $$O\bigl(BR_\infty \sqrt{\frac{\ln d}{N}}\bigr)$$ (chỉ phụ thuộc logarit vào $$d$$). Khi dữ liệu có năng lượng dàn trải đều trên mọi tọa độ ($$\lVert x_i \rVert_2 \approx \sqrt{d} R_\infty$$), ràng buộc $$\ell_1$$ thắng tuyệt đối vì $$\sqrt{\ln d} \ll \sqrt{d}$$.

</details>

### Bậc 5: Khám phá mở rộng

5. Cài đặt bài toán Lasso bằng `scikit-learn` (hoặc proximal gradient / ISTA) trong Python với $$d = 500$$, $$s = 10$$, ma trận đo Gaussian $$A \in \mathbb{R}^{m \times d}$$. Quét $$m$$ từ $$20$$ đến $$200$$ và vẽ đường cong xác suất khôi phục thành công ($$\lVert \hat{x} - x^* \rVert_2 / \lVert x^* \rVert_2 < 10^{-3}$$) để quan sát hiện tượng **chuyển pha (phase transition)**.

**Luyện tập thêm.**
Đọc thêm các bài tập về bất đẳng thức Dudley, bổ đề co Rademacher và định lý $$M^*$$ trong *High-Dimensional Probability* (2nd ed., 2026), Chương 6, 8 và 9.

<div class="content-box summary-box textbook-block" markdown="1">

## Tóm tắt

- **Hanson–Wright** mở rộng bất đẳng thức Bernstein cho dạng toàn phương ngẫu nhiên $$X^\top A X$$ thông qua $$\lVert A \rVert_F$$ và $$\lVert A \rVert$$.
- **Đối xứng hóa & Rademacher** chuyển sai số tổng quát hóa đồng đều của ERM thành bài toán đo độ khớp nhiễu ngẫu nhiên $$\hat{\mathcal{R}}_S(\mathcal{F})$$.
- **Bề rộng Gaussian $$w(T)$$ & Matrix Deviation** lượng hóa số chiều hiệu dụng $$w(T)^2$$ của tập $$T$$, là chìa khóa chứng minh Lasso khôi phục tín hiệu $$s$$-thưa chỉ từ $$m = O(s \ln(2d/s))$$ phép đo ngẫu nhiên.

</div>
