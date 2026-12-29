# fraudulent-chargeback-rebuttal

Skill cho Claude, chuyên kháng chargeback lý do **Fraudulent / Unauthorized** (chủ yếu Shopify Payments).
*A Claude skill for rebutting "Fraudulent" card chargebacks.*

Kết quả: file Rebuttal, file Shipping Documentation và hướng dẫn upload.

## Cài đặt
- **Claude (web/app):** nén thư mục `fraudulent-chargeback-rebuttal` thành .zip rồi tải lên ở phần quản lý Skills.
- **Claude Code:** `cp -r fraudulent-chargeback-rebuttal ~/.claude/skills/`

## Sử dụng
Gửi ảnh đơn hàng, timeline (mở dòng "captured"), gateway data, tracking, trang dispute rồi nhắn: "Kháng chargeback Fraudulent cho đơn này".

## Upload lên Shopify
Add evidence → chọn *The purchase was made by the rightful cardholder* → Rebuttal vào *Any other evidence* → Shipping Documentation vào *Shipping documentation* → Submit.

## Lưu ý
- Không commit ảnh chụp hay file case thật (dữ liệu cá nhân của khách).
- Chỉ nộp thông tin đúng sự thật. Không bảo đảm thắng và không phải tư vấn pháp lý.
