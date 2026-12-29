# Skill Claude: kháng chargeback lý do "Fraudulent" by Celine

Bạn gửi ảnh chụp màn hình của đơn bị khiếu nại, Claude soạn hồ sơ kháng cho bạn (chủ yếu dùng cho Shopify Payments).

**Bạn nhận được:**
- File PDF **Rebuttal**: thư kháng kèm bằng chứng.
- File PDF **Shipping Documentation**: chứng từ giao hàng.
- Hướng dẫn upload từng file lên Shopify.

> Skill chỉ dùng cho khiếu nại lý do **Fraudulent / Unauthorized** (chủ thẻ nói không thực hiện giao dịch). Không dùng cho lý do khác, như chưa nhận được hàng hay hàng không đúng mô tả.

**Mục lục:** [1. Cài skill](#1-cài-skill) · [2. Chuẩn bị 6 nhóm ảnh](#2-chuẩn-bị-6-nhóm-ảnh) · [3. Gửi cho Claude](#3-gửi-cho-claude) · [4. Kiểm tra file](#4-kiểm-tra-file) · [5. Nộp lên Shopify](#5-nộp-lên-shopify) · [Lỗi thường gặp](#lỗi-thường-gặp)

---

## 1. Cài skill

Chỉ cần làm một lần, trên máy tính.

1. **Tải file skill:** [bấm vào đây để tải `fraudulent-chargeback-rebuttal.skill`](https://github.com/celinenguyen-03/fraudulent-chargeback-rebuttal/releases/latest/download/fraudulent-chargeback-rebuttal.skill). Không cần mở hay giải nén file.
2. Đăng nhập [claude.ai](https://claude.ai).
3. Vào **Settings → Capabilities**, bật **Code execution and file creation**. Không bật mục này thì Claude không tạo được file PDF.
4. Mở [claude.ai/plugins](https://claude.ai/plugins), bấm **Add → Upload plugin**, chọn file vừa tải.
5. Kiểm tra: mở chat mới, gõ `/`. Thấy `fraudulent-chargeback-rebuttal` trong danh sách là đã cài xong.

<details>
<summary>Dùng Claude Code?</summary>

Tải repo này về, mở terminal trong thư mục repo rồi chạy:

```
mkdir -p ~/.claude/skills
cp -r fraudulent-chargeback-rebuttal ~/.claude/skills/
```

</details>

---

## 2. Chuẩn bị 6 nhóm ảnh

Ảnh 1 đến 5 là **bắt buộc**. Ảnh 6 gửi nếu có. Mỗi nhóm có thể gồm nhiều ảnh.

| Ảnh | Nội dung | Phải thấy rõ trong ảnh |
|---|---|---|
| **1** | **Chi tiết đơn hàng** | Mã đơn, ngày đặt, sản phẩm, số tiền, tên khách, email, SĐT, địa chỉ giao hàng và địa chỉ thanh toán |
| **2** | **Xác minh danh tính chủ thẻ** | Tên trên thẻ, 4 số cuối, kết quả AVS (địa chỉ, mã bưu chính), kết quả CVC, IP đặt hàng |
| **3** | **Tracking và bằng chứng giao hàng** | Mã tracking, trạng thái **Delivered**, ngày giờ và nơi giao, toàn bộ lịch trình; kèm ảnh giao hàng, chữ ký hoặc thư POD của hãng vận chuyển |
| **4** | **Timeline đơn hàng** | Các mốc đặt hàng, thanh toán, gửi email xác nhận, giao hàng |
| **5** | **Thông tin khiếu nại** | Lý do, nội dung khách khiếu nại, số tiền, phí, ngày mở, **hạn phản hồi** |
| **6** | **Giao tiếp với khách** (nếu có) | Email, SMS, tin nhắn trước và sau khiếu nại, thấy rõ ngày gửi và người gửi |

### Lấy ảnh ở đâu?

- **Ảnh 1:** Shopify → **Orders** → mở đơn bị khiếu nại.
- **Ảnh 2:** trong trang đơn, kéo xuống **Timeline**, bấm mở dòng có chữ **captured**, rồi mở **Information from the gateway**. Chụp hết phần hiện ra. IP và AVS cũng có thể nằm ở phần phân tích rủi ro của đơn hoặc trang khiếu nại.
- **Ảnh 3:** trang tracking của hãng vận chuyển. Nếu hàng đổi hãng ở chặng cuối, chụp cả hai. Ảnh giao hàng hoặc thư POD có thể xin từ hãng.
- **Ảnh 4:** phần **Timeline** trong trang đơn, chụp từ lúc đặt đến lúc giao.
- **Ảnh 5:** mở trang khiếu nại từ thông báo chargeback trong đơn. Nếu có form của ngân hàng, gửi **đủ mọi trang**.
- **Ảnh 6:** hộp mail hỗ trợ, SMS, tin nhắn. Nếu khách không trả lời, kiểm tra cả Spam và Trash trước khi ghi là "không phản hồi".

**Mẹo chụp:** chữ phải đọc được, không cắt mất ngày tháng, đặt tên file theo số (`1-don-hang.png`, `2-chu-the.png`...). Không gửi số thẻ đầy đủ, mã CVC hay mật khẩu.

---

## 3. Gửi cho Claude

1. Mở **chat mới**. Mỗi đơn dùng một chat riêng để không lẫn dữ liệu.
2. Kéo thả tất cả ảnh vào khung chat.
3. Copy mẫu dưới đây, điền thông tin rồi gửi:

```
Dùng skill fraudulent-chargeback-rebuttal để kháng chargeback Fraudulent cho đơn này.

THÔNG TIN SHOP
- Tên shop:
- Email hỗ trợ:
- Website:
- Tên hiện trên sao kê thẻ của khách (billing descriptor):

THÔNG TIN CASE
- Mã đơn:
- Hạn phản hồi:

ẢNH GỬI KÈM
- Ảnh 1: Chi tiết đơn hàng
- Ảnh 2: Xác minh danh tính chủ thẻ
- Ảnh 3: Tracking đã giao + bằng chứng giao hàng
- Ảnh 4: Timeline đơn hàng
- Ảnh 5: Thông tin khiếu nại
- Ảnh 6: Giao tiếp với khách (nếu không có, ghi "không có")

Kiểm tra xem còn thiếu gì thì hỏi mình trước. Đủ rồi thì xuất 2 file PDF
(Rebuttal và Shipping Documentation) và hướng dẫn mình upload lên Shopify.
```

4. Nếu Claude hỏi thêm, trả lời hoặc gửi bổ sung ảnh. Không có thông tin nào thì nói là không có, **đừng đoán**.

---

## 4. Kiểm tra file

Mở cả 2 PDF và so với ảnh gốc:

- [ ] Tên khách, mã đơn, số tiền, địa chỉ đúng.
- [ ] Ngày đặt, ngày giao và mã tracking khớp nhau ở cả 2 file.
- [ ] Ảnh rõ, đúng mục, không bị cắt.
- [ ] Tên shop, email, website là của bạn.
- [ ] Không có câu nào nói quá những gì ảnh thể hiện.

Có lỗi thì nhắn ngay trong chat, ví dụ: `Ngày giao sai, đúng là 01/09. Sửa cả 2 file.`

---

## 5. Nộp lên Shopify

1. Mở đơn bị khiếu nại, bấm **Add evidence**.
2. Ở phần lý do, chọn **The purchase was made by the rightful cardholder**.
3. File **Rebuttal** → mục **Any other evidence that supports your case**.
4. File **Shipping Documentation** → mục **Shipping documentation**. Nếu có sẵn file tracking tự tạo, thay bằng file này.
5. Mở lại từng file để chắc đã upload đúng.
6. Bấm **Submit** trước hạn. Hãy coi như **nộp rồi là không sửa được**.

---

## Lỗi thường gặp

| Vấn đề | Cách xử lý |
|---|---|
| Claude không nhận file `.skill` | Đổi đuôi `.skill` thành `.zip` rồi upload lại |
| Tải nhầm "Source code (zip)" | Đó không phải file cài. Dùng link tải ở [bước 1](#1-cài-skill) |
| Gõ `/` không thấy skill | Kiểm tra skill đã bật ở [claude.ai/plugins](https://claude.ai/plugins), rồi mở chat mới |
| Không thấy nút Add hoặc Upload | Tài khoản Team/Enterprise: nhờ admin bật skill |
| Claude chỉ trả lời chữ, không có PDF | Bật **Code execution and file creation**, rồi nhắn: `Xuất 2 file PDF` |
| Shopify báo file quá nặng | Nhắn Claude: `Nén ảnh để mỗi PDF dưới 2 MB` |

---

## Lưu ý

- Chỉ nộp thông tin đúng sự thật. Nếu bằng chứng cho thấy đơn không phải do chủ thẻ đặt, hoặc hàng chưa giao, nên cân nhắc chấp nhận khiếu nại.
- Skill không bảo đảm thắng và không phải tư vấn pháp lý.
- Ảnh có dữ liệu cá nhân của khách: không đăng lên GitHub, kể cả trong Issues.

---

*English: a Claude skill that builds an evidence package (rebuttal PDF and shipping documentation PDF) for "Fraudulent" card chargebacks, mainly on Shopify Payments. Licensed under [MIT](LICENSE).*
