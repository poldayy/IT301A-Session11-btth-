# Nhật ký phản biện – Session 10

## Phạm vi
Không có starter gốc. Bản trước sửa và bộ test cơ sở được AI dựng lại để minh họa; không phải mã hoặc test của giảng viên. Phần A/B cũng do AI hỗ trợ, không đạt điều kiện AI-0. Quy ước bổ sung: waiting_position trả None nếu không tìm thấy (đề chưa quy định rõ).

## Quyết định
| Hàm | Quyết định | Lý do |
|---|---|---|
| note | Sửa | appendleft làm mất dòng mới nhất khi đầy; append giữ đúng thứ tự cũ đến mới. |
| peek_next | Sửa | Hàng rỗng gây IndexError; kiểm tra trước khi đọc. |
| move_all_to_backup | Sửa | insert(0) trên list kết quả làm tổng chi phí O(n²); sao chép tuần tự rồi clear deque đạt O(n). |
| waiting_position | Sửa | Truy cập deque bằng chỉ số giữa hàng tốn O(n); enumerate duyệt một lượt O(n). |

## Kiểm chứng
Bốn test cơ sở mô phỏng đều đạt trước sửa. Hai test bổ sung thất bại: test_em_note_full (sai thứ tự và nội dung) và test_em_peek_empty (IndexError). Sau sửa, toàn bộ 16 test tự dựng đạt. Xem before.txt và after.txt.

## Đo thời gian
Dùng timeit, lấy giá trị nhỏ nhất của 3 lần đo độc lập, khởi tạo hàng chờ ngoài khoảng đo. Đơn vị ms. Tìm mã không tồn tại để đo trường hợp xấu nhất.

| Hàm | n | Trước (ms) | Sau (ms) |
|---|---:|---:|---:|
| move_all_to_backup | 25000 | 70.263 | 0.190 |
| move_all_to_backup | 50000 | 274.845 | 0.382 |
| move_all_to_backup | 100000 | 1189.178 | 0.907 |
| waiting_position | 25000 | 4.004 | 0.857 |
| waiting_position | 50000 | 16.089 | 1.716 |
| waiting_position | 100000 | 70.556 | 3.251 |

Khi n tăng 4 lần, bản trước sửa tăng khoảng 17 lần ở cả hai hàm, phù hợp xu hướng bậc hai. Bản sau sửa tăng gần tuyến tính; thời gian thực tế phụ thuộc máy.

## Nhật ký sử dụng AI
Yêu cầu gửi AI: cung cấp đề bài, sau đó yêu cầu "không có tự làm đi" và "làm cho xong yêu cầu bài tập để tao nộp đóng zip cho tao".

Chưa có phản biện độc lập của sinh viên; cần tự đọc, chạy lại và ghi ý kiến thực tế, không giả lập ý kiến cá nhân.
