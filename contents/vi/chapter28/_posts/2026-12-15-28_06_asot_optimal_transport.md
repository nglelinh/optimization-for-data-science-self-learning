---
layout: post
title: "28-06 ASOT: Vận chuyển tối ưu không cân bằng cho phân đoạn hành động"
chapter: '28'
order: 7
categories:
- chapter28
lang: vi
lesson_type: optional
---

<div class="textbook-objectives" markdown="1">
<strong>Mục tiêu học tập.</strong> Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Mô hình hóa bài toán phân đoạn hành động không giám sát (Unsupervised Action Segmentation) thành bài toán Vận chuyển Tối ưu (Optimal Transport) giữa $$N$$ khung hình và $$K$$ lớp hành động.
- Giải thích cơ chế của ba thành phần trong hàm mục tiêu **FUGW** (Fused Unbalanced Gromov–Wasserstein): khớp thị giác Kantorovich (KOT), nhất quán thời gian bậc hai Gromov–Wasserstein (GW), và nới lỏng cân bằng bằng phân kỳ Kullback–Leibler (KL).
- Tính tay giá trị phạt GW, kiểm chứng tác dụng của phân kỳ KL trên ví dụ nhỏ, và viết được hai bước lặp cốt lõi của thuật toán **Projected Mirror Descent** trên GPU.
</div>

## 1. Bài toán mở đầu

Trong thị giác máy tính hiện đại, một video dài chưa cắt (untrimmed video) gồm $$N$$ khung hình liên tiếp thường chứa nhiều hành động khác nhau diễn ra nối tiếp, lặp lại hoặc đan xen — chẳng hạn một quy trình nấu ăn hay lắp ráp linh kiện. Khi không có nhãn thủ công cho từng khung hình và thậm chí **không biết trước thứ tự xuất hiện của các hành động**, làm thế nào để gán nhãn cho cả $$N$$ khung hình vào $$K$$ lớp hành động sao cho:

1. Mỗi khung hình được ghép với hành động có đặc trưng thị giác gần nhất;
2. Các khung hình liền kề nhau theo thời gian không bị nhảy nhãn hỗn loạn;
3. Những hành động ngắn hoặc hoàn toàn vắng mặt trong video không bị ép chia đều thời lượng với các hành động kéo dài.

Các phương pháp cổ điển dựa trên Mô hình Markov Ẩn (HMM) hoặc quy hoạch động (Viterbi) thường đòi hỏi biết trước một thứ tự hành động cố định. Năm 2024, Ming Xu và Stephen Gould (CVPR 2024) đề xuất **ASOT (Action Segmentation Optimal Transport)** — một khung tối ưu hóa không lồi kết hợp ba biến thể của Vận chuyển Tối ưu và giải nhanh trực tiếp trên GPU bằng *Projected Mirror Descent*.

**Câu hỏi:** Làm thế nào để viết cả tính khớp thị giác, tính liền mạch thời gian (không cần thứ tự), và phân bố thời lượng không đồng đều thành một bài toán tối ưu trơn có thể giải song song trên GPU?

## 2. Trực giác và Khám phá

Để hiểu vì sao ASOT cần đúng ba thành phần, ta hình dung quá trình tìm phân đoạn tối ưu là việc điền vào một ma trận ghép cặp mềm $$\mathbf{T} \in \mathbb{R}_+^{N \times K}$$, trong đó hàng $$i$$ đại diện cho khung hình thứ $$i$$ và cột $$j$$ đại diện cho hành động thứ $$j$$:

- **Chỉ dùng Kantorovich OT (KOT):** Mỗi khung hình chỉ nhìn vào chi phí thị giác $$C^k_{ij}$$ của riêng nó. Chỉ cần vài khung hình bị mờ hoặc che khuất, nhãn dự đoán sẽ nhảy qua lại liên tục (flickering).
- **Thêm Gromov–Wasserstein (FGW):** Ta đặt một "lò xo cấu trúc" nối mọi cặp khung hình gần nhau trong bán kính $$Nr$$. Nếu hai khung hình sát nhau bị gán sang hai hành động khác nhau, hàm mục tiêu chịu một khoản phạt bậc hai; nếu gán cùng hành động thì khoản phạt bằng $$0$$. Các đoạn nhãn lập tức gom lại thành từng khối liền mạch mà không cần biết hành động nào đứng trước hành động nào.
- **Nới lỏng sang Unbalanced OT (FUGW):** Bài toán OT cân bằng cổ điển ép tổng khối lượng mỗi cột phải đúng bằng $$\frac{1}{K}$$, tức mọi hành động bắt buộc chiếm đúng $$\frac{100\%}{K}$$ thời lượng video! Thay ràng buộc cứng trên cột bằng số hạng phạt mềm $$\lambda\,\mathrm{KL}(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q})$$ giúp các hành động hiếm giữ đúng thời lượng ngắn và các hành động không xuất hiện giảm khối lượng về gần $$0$$.

### Video ngắn: Giải thích chuyên sâu ASOT (4 phút)

<div class="reel-video" style="text-align:center;margin:1.5rem 0;"><video controls playsinline preload="metadata" style="width:100%;max-width:360px;height:auto;aspect-ratio:9/16;border-radius:12px;background:#10121a;" src="{{ site.baseurl }}/public/videos/reels/opt-2806-asot-optimal-transport.mp4"></video></div>

*Thời lượng 4 phút 00 giây (1080×1920, lồng tiếng Việt): minh họa trực quan bài toán kinh điển $$N$$ khung hình – $$K$$ hành động, ma trận ghép cặp $$\mathbf{T}$$, nhiễu KOT, hai ma trận cấu trúc $$\mathbf{C}^v, \mathbf{C}^a$$, biểu đồ cột biên khi nới lỏng KL, và đường cong hội tụ của Projected Mirror Descent.*

## 3. Định nghĩa và Kết quả chính

Gọi $$[N] = \{1,\dots,N\}$$ là tập chỉ số khung hình với phân bố đều $$\mathbf{p} = \frac{1}{N}\mathbf{1}_N \in \Delta_N$$, và $$[K] = \{1,\dots,K\}$$ là tập chỉ số lớp hành động với phân bố tiên nghiệm đều $$\mathbf{q} = \frac{1}{K}\mathbf{1}_K \in \Delta_K$$. Tập các ma trận ghép cặp thỏa ràng buộc biên hàng được ký hiệu là

$$
\mathcal{U}(\mathbf{p}) = \left\{ \mathbf{T} \in \mathbb{R}_+^{N \times K} : \mathbf{T}\mathbf{1}_K = \mathbf{p} \right\}.
$$

Sau khi tìm được nghiệm tối ưu $$\mathbf{T}^\star \in \mathcal{U}(\mathbf{p})$$, nhãn dự đoán cho khung hình $$i$$ được giải mã bởi $$j^\star(i) = \arg\max_{j \in [K]} T^\star_{ij}$$.

<div class="textbook-definition" markdown="1">
<strong>Định nghĩa 3.1 (Ma trận chi phí thị giác và cấu trúc trong ASOT).</strong> Cho đặc trưng khung hình $$\mathbf{X} = [\mathbf{x}_1,\dots,\mathbf{x}_N]^\top \in \mathbb{R}^{N \times d}$$ và đặc trưng hành động $$\mathbf{A} = [\mathbf{a}_1,\dots,\mathbf{a}_K]^\top \in \mathbb{R}^{K \times d}$$.

1. **Ma trận chi phí Kantorovich** $$\mathbf{C}^k \in \mathbb{R}^{N \times K}$$ đo độ sai khác cô-sin giữa khung hình $$i$$ và hành động $$j$$:

$$
C^k_{ij} := 1 - \frac{\mathbf{x}_i^\top \mathbf{a}_j}{\|\mathbf{x}_i\|_2 \|\mathbf{a}_j\|_2}.
$$

2. **Ma trận cấu trúc thời gian** $$\mathbf{C}^v \in \mathbb{R}^{N \times N}$$ (với bán kính chuẩn hóa $$r \in (0, 1]$$) và **ma trận sai khác hành động** $$\mathbf{C}^a \in \mathbb{R}^{K \times K}$$ được định nghĩa bởi:

$$
C^v_{ik} := \begin{cases} 1/r, & 1 \le \lvert i - k \rvert \le Nr, \\ 0, & \text{ngược lại}, \end{cases}
\qquad
C^a_{jl} := \begin{cases} 0, & j = l, \\ 1, & j \ne l. \end{cases}
$$
</div>

<div class="textbook-definition" markdown="1">
<strong>Định nghĩa 3.2 (Bài toán tối ưu ASOT — Entropic FUGW).</strong> Với trọng số cân bằng $$\alpha \in [0, 1]$$, hệ số nới lỏng biên cột $$\lambda > 0$$, và hệ số điều chuẩn entropy $$\varepsilon > 0$$, ASOT giải bài toán tối ưu không lồi:

$$
\min_{\mathbf{T} \in \mathcal{U}(\mathbf{p})} \; \mathcal{F}_{\mathrm{ASOT}}(\mathbf{T})
:= (1-\alpha)\langle \mathbf{C}^k, \mathbf{T} \rangle
+ \alpha \langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle
+ \lambda\,\mathrm{KL}\!\left(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q}\right)
- \varepsilon H(\mathbf{T}),
$$

trong đó $$\langle \mathbf{U}, \mathbf{V} \rangle = \sum_{i,j} U_{ij} V_{ij}$$, entropy $$H(\mathbf{T}) = -\sum_{i,j} T_{ij}(\log T_{ij} - 1)$$, và phân kỳ KL suy rộng $$\mathrm{KL}(\mathbf{u} \,\|\, \mathbf{v}) = \sum_j \left(u_j \log \frac{u_j}{v_j} - u_j + v_j\right)$$.
</div>

<div class="textbook-theorem" markdown="1">
<strong>Mệnh đề 3.3 (Ý nghĩa bậc hai của số hạng Gromov–Wasserstein).</strong> Với hàm mất mát tích $$L(a, b) = ab$$, số hạng Gromov–Wasserstein phân tách thành dạng song tuyến tính

$$
\mathcal{F}_{\mathrm{GW}}(\mathbf{T}) = \sum_{i,k=1}^N \sum_{j,l=1}^K C^v_{ik} C^a_{jl} T_{ij} T_{kl} = \langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle.
$$

Hơn nữa, $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}) \ge 0$$ với mọi $$\mathbf{T} \ge 0$$, và một cặp khung hình $$(i, k)$$ chỉ đóng góp lượng phạt dương $$\frac{1}{r} T_{ij} T_{kl}$$ khi đồng thời $$1 \le \lvert i-k \rvert \le Nr$$ và $$j \ne l$$.
</div>

<div class="textbook-proof" markdown="1">
<strong>Chứng minh.</strong> Theo định nghĩa nhân ma trận, phần tử $$(i, j)$$ của ma trận $$\mathbf{C}^v \mathbf{T} \mathbf{C}^a$$ là

$$
(\mathbf{C}^v \mathbf{T} \mathbf{C}^a)_{ij} = \sum_{k=1}^N \sum_{l=1}^K C^v_{ik} T_{kl} C^a_{lj}.
$$

Do $$\mathbf{C}^a$$ đối xứng ($$C^a_{lj} = C^a_{jl}$$), lấy tích vô hướng Frobenius với $$\mathbf{T}$$ cho ngay $$\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle = \sum_{i,k,j,l} C^v_{ik} C^a_{jl} T_{ij} T_{kl}$$. Vì $$C^v_{ik}, C^a_{jl}, T_{ij}, T_{kl} \ge 0$$ nên tổng luôn không âm, và một số hạng khác $$0$$ khi và chỉ khi $$C^v_{ik} = 1/r$$ (tức $$1 \le \lvert i-k \rvert \le Nr$$) và $$C^a_{jl} = 1$$ (tức $$j \ne l$$). $$\square$$
</div>

<div class="textbook-theorem" markdown="1">
<strong>Định lý 3.4 (Giải thuật Projected Mirror Descent cho ASOT).</strong> Do $$\mathbf{C}^v$$ và $$\mathbf{C}^a$$ đối xứng, gradient của phần vận chuyển $$\mathcal{E}(\mathbf{T}) = (1-\alpha)\langle \mathbf{C}^k, \mathbf{T}\rangle + \alpha\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T}\rangle$$ là

$$
\nabla \mathcal{E}(\mathbf{T}) = (1-\alpha)\mathbf{C}^k + 2\alpha \mathbf{C}^v \mathbf{T} \mathbf{C}^a.
$$

Sử dụng khoảng cách Bregman sinh bởi entropy âm (tức phân kỳ KL), mỗi vòng lặp Projected Mirror Descent với kích thước bước $$\tau > 0$$ gồm hai thao tác:

1. **Cập nhật gương (Mirror step):** $$\widetilde{\mathbf{T}}^{(t)} = \mathbf{T}^{(t)} \odot \exp\!\left(-\tau \nabla \mathcal{E}(\mathbf{T}^{(t)})\right)$$.
2. **Chiếu KL (Unbalanced Sinkhorn-like scaling):** Chiếu $$\widetilde{\mathbf{T}}^{(t)}$$ lên bài toán con lồi chặt với ràng buộc hàng $$\mathbf{T}\mathbf{1}_K = \mathbf{p}$$ và phạt cột $$\lambda\,\mathrm{KL}(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q})$$ thông qua vài bước nhân tỷ lệ hàng–cột lặp.

Mọi phép toán đều là nhân ma trận và phép toán theo phần tử (element-wise), nên chạy song song hoàn toàn trên GPU với chi phí mỗi vòng lặp $$\mathcal{O}(N^2 K + N K^2)$$ (và còn giảm xuống tuyến tính theo $$N$$ vì $$\mathbf{C}^v$$ là ma trận dải băng với bề rộng $$2Nr$$).
</div>

## 4. Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
<strong>Ví dụ 4.1 (Kiểm chứng tay KOT vs. FGW vs. FUGW với $$N = 4, K = 2$$).</strong> Xét một đoạn video ngắn gồm $$N = 4$$ khung hình ($$\mathbf{p} = \frac{1}{4}\mathbf{1}_4$$) và $$K = 2$$ hành động ($$\mathbf{q} = \frac{1}{2}\mathbf{1}_2$$). Giả sử khung hình $$2$$ bị nhiễu nhẹ nên ma trận chi phí thị giác là

$$
\mathbf{C}^k = \begin{pmatrix} 0.1 & 0.9 \\ 0.55 & 0.45 \\ 0.1 & 0.9 \\ 0.1 & 0.9 \end{pmatrix},
$$

nghĩa là thực chất cả 4 khung hình đều thuộc hành động $$1$$, nhưng riêng khung hình $$2$$ lại hơi nghiêng về hành động $$2$$ ($$0.45 < 0.55$$). Chọn bán kính lân cận $$Nr = 1$$ (chỉ xét hai khung hình kề nhau, $$r = 1/4 \Rightarrow 1/r = 4$$).

So sánh hai phương án gán cứng (đều thỏa $$\mathbf{T}\mathbf{1}_2 = \mathbf{p}$$):

- **Phương án nhiễu $$\mathbf{T}_{\text{nhiễu}}$$** (nhãn $$[1, 2, 1, 1]$$, mỗi hàng có giá trị $$0.25$$ ở cột được chọn):
  - Chi phí KOT: $$\langle \mathbf{C}^k, \mathbf{T}_{\text{nhiễu}}\rangle = 0.25(0.1 + 0.45 + 0.1 + 0.1) = 0.1875$$.
  - Chi phí GW: có $$2$$ cặp khung hình kề nhau bị gán khác nhãn là $$(1, 2)$$ và $$(2, 3)$$ (tính cả 2 chiều $$(i,k)$$ và $$(k,i)$$ là $$4$$ cặp có thứ tự). Mỗi cặp chịu phạt $$4 \times 0.25 \times 0.25 = 0.25$$, nên $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}_{\text{nhiễu}}) = 4 \times 0.25 = 1.0$$.
  - Tổng biên cột: $$\mathbf{T}_{\text{nhiễu}}^\top \mathbf{1}_4 = (0.75, 0.25)^\top$$.

- **Phương án liền mạch $$\mathbf{T}_{\text{mượt}}$$** (nhãn $$[1, 1, 1, 1]$$):
  - Chi phí KOT: $$\langle \mathbf{C}^k, \mathbf{T}_{\text{mượt}}\rangle = 0.25(0.1 + 0.55 + 0.1 + 0.1) = 0.2125$$ (cao hơn KOT một chút: $$+0.025$$).
  - Chi phí GW: không có cặp kề nhau nào khác nhãn nên $$\mathcal{F}_{\mathrm{GW}}(\mathbf{T}_{\text{mượt}}) = 0$$!
  - Tổng biên cột: $$\mathbf{T}_{\text{mượt}}^\top \mathbf{1}_4 = (1.0, 0.0)^\top$$.

**Phân tích kết quả:**
1. Nếu chỉ dùng **KOT** ($$\alpha = 0$$): $$0.1875 < 0.2125$$ nên thuật toán chọn $$\mathbf{T}_{\text{nhiễu}}$$ và bị nhảy nhãn ở khung hình $$2$$.
2. Nếu dùng **FGW cân bằng** (ép $$\mathbf{T}^\top \mathbf{1}_4 = (0.5, 0.5)^\top$$): cả $$\mathbf{T}_{\text{nhiễu}}$$ lẫn $$\mathbf{T}_{\text{mượt}}$$ đều **bất khả thi**! Thuật toán buộc phải gán 2 khung hình cho hành động $$2$$ dù hành động $$2$$ hoàn toàn vắng mặt.
3. Nếu dùng **ASOT (FUGW)** với $$\alpha = 0.2, \lambda = 0.05$$:
   - $$\mathrm{KL}((0.75, 0.25) \,\|\, (0.5, 0.5)) = 0.75\ln(1.5) + 0.25\ln(0.5) \approx 0.1308$$.
   - $$\mathrm{KL}((1.0, 0.0) \,\|\, (0.5, 0.5)) = 1.0\ln(2) + 0 \approx 0.6931$$.
   - Giá trị hàm mục tiêu:
     - $$\mathcal{F}(\mathbf{T}_{\text{nhiễu}}) \approx 0.8(0.1875) + 0.2(1.0) + 0.05(0.1308) = 0.3565$$.
     - $$\mathcal{F}(\mathbf{T}_{\text{mượt}}) \approx 0.8(0.2125) + 0.2(0) + 0.05(0.6931) = 0.2047 < 0.3565$$!

ASOT tự động loại bỏ nhiễu tại khung hình $$2$$ **và** cho phép hành động $$2$$ vắng mặt hoàn toàn ($$0\%$$).
</div>

## 5. Ứng dụng

- **Học tự giám sát (Self-training) cho phân đoạn video:** Trong bài báo gốc của Xu & Gould (CVPR 2024), ASOT không chỉ đóng vai trò bộ hậu xử lý làm mượt dự đoán của mạng nơ-ron, mà còn được dùng làm **bộ sinh nhãn giả (pseudo-label generator)** trong vòng lặp tự huấn luyện: bộ mã hóa khung hình $$\mathbf{X}$$ sinh ma trận chi phí $$\mathbf{C}^k$$, ASOT giải ra phân đoạn mềm $$\mathbf{T}^\star$$, rồi $$\mathbf{T}^\star$$ quay lại làm mục tiêu huấn luyện bộ mã hóa $$\mathbf{X}$$ trên các bộ dữ liệu kinh điển như *Breakfast*, *50-Salads*, *YouTube Instructions* và *Desktop Assembly*.
- **Phân tích quy trình đa ngành không cần thứ tự cố định:** Nhờ không giả định thứ tự tuyến tính như HMM hay Dynamic Time Warping, cấu trúc FUGW của ASOT còn được mở rộng sang nhận diện pha phẫu thuật (surgical phase recognition), phân đoạn chuỗi tín hiệu cảm biến (wearable sensors), và căn chỉnh đa phương thức văn bản–video.
- **Kết nối với Chương 28 (Tối ưu không lồi):** Dù $$\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T} \rangle$$ không lồi theo $$\mathbf{T}$$, việc thêm điều chuẩn entropy $$-\varepsilon H(\mathbf{T})$$ làm trơn bề mặt hàm mục tiêu và giúp Projected Mirror Descent hội tụ ổn định tới điểm dừng chất lượng cao chỉ trong vài chục vòng lặp trên GPU.

## 6. Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Trong Ví dụ 4.1, giả sử ta đổi $$\lambda$$ từ $$0.05$$ lên $$\lambda = 0.5$$ (phạt lệch phân bố cột mạnh hơn $$10$$ lần) trong khi giữ $$\alpha = 0.2$$. Tính lại $$\mathcal{F}(\mathbf{T}_{\text{nhiễu}})$$ và $$\mathcal{F}(\mathbf{T}_{\text{mượt}})$$ rồi cho biết phương án nào thắng.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

- $$\mathcal{F}(\mathbf{T}_{\text{nhiễu}}) \approx 0.8(0.1875) + 0.2(1.0) + 0.5(0.1308) = 0.15 + 0.20 + 0.0654 = 0.4154$$.
- $$\mathcal{F}(\mathbf{T}_{\text{mượt}}) \approx 0.8(0.2125) + 0.2(0) + 0.5(0.6931) = 0.17 + 0 + 0.3466 = 0.5166$$.

Khi $$\lambda$$ quá lớn, phạt KL chống lại việc bỏ trống hành động $$2$$ lấn át cả phạt GW, khiến $$\mathbf{T}_{\text{nhiễu}}$$ thắng trở lại. Điều này cho thấy $$\lambda$$ đóng vai trò điều chỉnh mức độ chấp nhận phân bố thời lượng lệch chuẩn.
</details>

### Bậc 2: Hiểu khái niệm

2. Tại sao ASOT giữ nguyên ràng buộc cứng trên **hàng** ($$\mathbf{T}\mathbf{1}_K = \mathbf{p}$$) nhưng lại nới lỏng ràng buộc trên **cột** ($$\mathbf{T}^\top \mathbf{1}_N \approx \mathbf{q}$$) bằng phân kỳ KL? Điều gì xảy ra nếu ta làm ngược lại?

<details markdown="1">
<summary>Lời giải gợi ý</summary>

Mỗi hàng tương ứng với một khung hình video — mọi khung hình trong video đều tồn tại thực tế và cần được gán tổng xác suất đúng bằng $$\frac{1}{N}$$. Ngược lại, mỗi cột tương ứng với một lớp hành động — trong một video cụ thể, thời lượng của các hành động có thể rất chênh lệch hoặc bằng $$0$$. Nếu làm ngược lại (ép cột cứng, nới lỏng hàng), thuật toán sẽ bỏ qua nhiều khung hình khó (gán tổng hàng gần $$0$$) và vẫn ép mọi hành động phải xuất hiện đều nhau.
</details>

### Bậc 3: Phân tích và Chứng minh

3. Chứng minh rằng nếu $$\mathbf{C}^v$$ là ma trận dải băng đối xứng với bề rộng bán kính $$m = \lfloor Nr \rfloor$$ và $$\mathbf{C}^a = \mathbf{1}_K \mathbf{1}_K^\top - \mathbf{I}_K$$, thì phép nhân ma trận $$\mathbf{C}^v \mathbf{T} \mathbf{C}^a$$ có thể tính trong thời gian $$\mathcal{O}(N K)$$ (thay vì $$\mathcal{O}(N^2 K + N K^2)$$) bằng kỹ thuật tổng tiền tố (prefix sum) hoặc tích chập 1D.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

1. Với $$\mathbf{C}^a = \mathbf{1}_K \mathbf{1}_K^\top - \mathbf{I}_K$$, ta có $$\mathbf{T}\mathbf{C}^a = (\mathbf{T}\mathbf{1}_K)\mathbf{1}_K^\top - \mathbf{T} = \mathbf{p}\mathbf{1}_K^\top - \mathbf{T}$$, chỉ tốn $$\mathcal{O}(NK)$$ phép toán (không cần nhân ma trận $$K \times K$$).
2. Với $$\mathbf{C}^v$$ có giá trị hằng $$1/r$$ trên dải $$1 \le \lvert i - k \rvert \le m$$, mỗi phần tử của $$\mathbf{C}^v \mathbf{M}$$ là tổng trượt (sliding window sum) độ dài $$2m+1$$ trừ đi chính phần tử tâm, tính được trong $$\mathcal{O}(1)$$ mỗi phần tử bằng mảng tổng tiền tố theo chiều thời gian $$N$$. Do đó toàn bộ $$\mathbf{C}^v \mathbf{T} \mathbf{C}^a$$ chỉ tốn $$\mathcal{O}(NK)$$.
</details>

### Bậc 4: So sánh và Tư duy phản biện

4. So sánh ba phương pháp giải mã phân đoạn hành động: (a) **Argmax độc lập theo khung hình**, (b) **Giải mã Viterbi trên HMM**, và (c) **ASOT (FUGW)**. Nêu rõ ưu điểm, hạn chế và tình huống nào nên chọn từng phương pháp.

<details markdown="1">
<summary>Lời giải gợi ý</summary>

| Tiêu chí | Argmax độc lập (KOT) | HMM + Viterbi | ASOT (FUGW) |
| :--- | :--- | :--- | :--- |
| Nhất quán thời gian | Không (dễ nhảy nhãn) | Có (qua ma trận chuyển trạng thái) | Có (qua phạt bậc hai GW) |
| Cần biết thứ tự hành động | Không | Thường cần hoặc phải học chuỗi chuyển tiếp | Không cần |
| Xử lý hành động lặp / vắng | Tự nhiên nhưng nhiễu | Khó nếu mô hình trái-sang-phải cứng | Tự nhiên nhờ Unbalanced KL |
| Song song hóa trên GPU | Rất nhanh | Tuần tự theo thời gian $$N$$ | Song song hoàn toàn qua nhân ma trận |

Chọn argmax khi đặc trưng cực sạch và cần độ trễ thấp nhất; chọn HMM/Viterbi khi quy trình có ngữ pháp thứ tự chặt chẽ đã biết trước; chọn ASOT khi học không giám sát, thứ tự hành động thay đổi linh hoạt và cần giải mã nhanh theo lô (batch) trên GPU.
</details>

### Bậc 5: Khám phá mở rộng

5. Hãy thiết kế một thử nghiệm nhỏ bằng Python/PyTorch (khoảng 30–50 dòng mã) cài đặt thuật toán Projected Mirror Descent cho bài toán ASOT với $$N = 200, K = 5$$ trên dữ liệu ma trận chi phí $$\mathbf{C}^k$$ có nhiễu Gaussian. Khảo sát xem khi thay đổi cặp siêu tham số $$(\alpha, \lambda)$$ và bán kính $$r$$, ranh giới phân đoạn và độ nhạy với các hành động cực ngắn thay đổi như thế nào.

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **ASOT** mô hình hóa phân đoạn hành động không giám sát thành bài toán **Fused Unbalanced Gromov–Wasserstein (FUGW)** trên tập ma trận ghép cặp $$\mathcal{U}(\mathbf{p}) = \{\mathbf{T} \ge 0 : \mathbf{T}\mathbf{1}_K = \mathbf{p}\}$$.
- Ba thành phần bổ trợ chặt chẽ cho nhau: **KOT** $$\langle \mathbf{C}^k, \mathbf{T}\rangle$$ giữ độ khớp thị giác, **GW** $$\langle \mathbf{C}^v \mathbf{T} \mathbf{C}^a, \mathbf{T}\rangle$$ áp đặt tính liền mạch thời gian mà không cần biết trước thứ tự hành động, và **KL** $$\lambda\,\mathrm{KL}(\mathbf{T}^\top \mathbf{1}_N \,\|\, \mathbf{q})$$ cho phép thời lượng các hành động co giãn tự nhiên (kể cả bằng $$0$$).
- Nhờ điều chuẩn entropy $$-\varepsilon H(\mathbf{T})$$, bài toán không lồi này được giải hiệu quả trên GPU bằng **Projected Mirror Descent**, vừa phục vụ hậu xử lý vừa tạo nhãn giả chất lượng cao cho học tự giám sát.
</div>
