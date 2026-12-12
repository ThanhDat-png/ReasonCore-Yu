# ReasonCore-Yu
Dự án học và xây dựng hệ thống giải toán, phân tích tình huống và lập kế hoạch với kết quả có thể kiểm chứng.

## Mục tiêu

- Giải các bài toán có cấu trúc.
- Giải thích các bước tính toán có thể kiểm tra.
- Kiểm chứng kết quả bằng bộ kiểm tra riêng

## Phạm vi ban đầu

- Số học : Cộng, trừ, nhân, chia.
- Phương trình bậc nhất một ẩn : ax + b = 0
- Nhận dữ liệu có cấu trúc bằng JSON.
- Chạy qua giao diện dòng lệnh (CLI)

## Luồng xử lý dự kiến
Đầu vào → kiểm tra dữ liệu → chọn bộ giải → tính toán
→ kiểm chứng → trả kết quả.

Dữ liệu thiếu hoặc không hợp lệ phải báo rõ không tự bổ sung dữ kiện chưa cung cấp.

## Công nghệ dự kiến 
- python
- CLI trước, API sau
- Chưa chọn thư viện hoặc mô hình AI

## Lộ trình
- M0 : Chuẩn bị bài mẫu, đáp án và hợp đồng dữ liệu
- M1: xây CLI giải số học và phương trình đơn giản.
- M2: tìm đường và phân công trong mô phỏng lưới.
- M3: bổ sung khả năng hiểu ngôn ngữ.
- M4: phối hợp nhiều tác tử trong mô phỏng.
- M5: kết nối thử với game thông qua adapter.

## Trạng thái
 Bắt đầu M0
 Dữ liệu thiếu hoặc không hợp lệ phải được báo rõ.
Không tự bổ sung dữ kiện chưa được cung cấp.