# Kế hoạch kiểm định · Nhóm DaiHa

Dữ liệu lúc lập kế hoạch: chỉ số box theo class (`python check_setup.py --data data --counts`), chưa chạy thống kê.

| Lô | Frame | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 6 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 6 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 6 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 6 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 6 | 128 | 59 | 5 | 0 | 0 |

Quy ước: "lô khác" = trung vị của 5 lô còn lại, cùng class. Chỉ bật cờ lỗi cả lô khi class có n ≥ 15 box trong bán kính 50 m. Pedestrian (5–14 box/lô), Truck và Bus (chỉ có ở lo2) không dùng để kết luận lỗi cả lô; lệch ở các class này ghi phiếu lỗi hoặc Hold.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- H1 · L-Z: có lô mà trung vị đáy box Car (z − h/2) lệch > 0,25 m so với −1,74 m và > 0,2 m so với lô khác, vì pre-label có thể bị dịch theo trục z. Bác bỏ nếu mọi lô lệch ≤ 0,1 m so với lô khác.
- H2 · L-SIZE: có lô mà trung vị dài, rộng hoặc cao của Car lệch > 8% so với lô khác, hoặc tỉ lệ box trong Bảng 4.3 thấp hơn lô khác > 25 điểm phần trăm, vì kích thước có thể bị nhân một hệ số. Bác bỏ nếu mọi cạnh lệch ≤ 4%.
- H3 · L-XY: có lô mà trung vị độ lệch (tâm điểm LiDAR trong box − tâm box) theo x hoặc y của Car lệch > 0,25 m so với lô khác, cùng chiều trên ≥ 70% box, vì box có thể bị trượt cùng một phía. Bác bỏ nếu lệch ≤ 0,1 m.
- H4 · L-YAW: có lô mà tỉ lệ box lệch yaw > 135° so với Car gần nhất trong 8 m (tính cho Car và Cyclist) cao hơn lô khác ≥ 30 điểm phần trăm, vì model có thể nhầm đầu và đuôi. Bác bỏ nếu chênh ≤ 10 điểm. Xác nhận bằng ảnh camera ít nhất 2 box.
- H5 · lô sạch: ít nhất 2 lô không có lỗi cả lô (L-NONE). Bác bỏ nếu cả 6 lô đều vượt ngưỡng; khi đó xem lại ngưỡng hoặc coi là lỗi chung của model, không phải lỗi lô.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist | đáy tham chiếu trong README và lô khác | > 0,25 m so với tham chiếu và > 0,2 m so với lô khác |
| Trung vị (đáy box − `ctx.ground_z`) | Car, Cyclist | 0 m và lô khác | > 0,25 m |
| Trung vị dài, rộng, cao | Car, Cyclist | Bảng 4.3 và lô khác | lệch > 8% |
| Tỉ lệ box trong Bảng 4.3 | Car, Cyclist | lô khác | thấp hơn > 25 điểm % |
| Trung vị (tâm điểm trong box − tâm box) theo x, y | Car | lô khác | > 0,25 m, cùng chiều ≥ 70% box |
| Tỉ lệ yaw lệch > 135° so với Car gần nhất trong 8 m | Car, Cyclist | lô khác | cao hơn ≥ 30 điểm % |
| Tỉ lệ box bị cờ E2, E3, E6 | mọi class | lô khác | gấp ≥ 2 lần lô khác (chỉ để tham khảo) |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 3 | 2 | 1 | 6 |
| lo3 | 0 | 3 | 2 | 1 | 6 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| Dự phòng chung (P3 cấp) | | | | 4 | 4 |
| **Cộng** | 0 | 18 | 12 | 10 | **40** |

Cách rút box: lô bị script cảnh báo thì mở 3 box lệch nặng nhất của class bị cảnh báo, ưu tiên box trong 30 m. Lô không bị cảnh báo thì mở 2 box Car ngẫu nhiên với `random.seed("DaiHa")`, lượt thừa trả về dự phòng chung. T1 dùng frame Day 24 nên không tính; nếu lỡ mở box của 6 lô thì ghi vào `audit_log.csv` và trừ dự phòng.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa 3 box, xem view bên (L-Z), view trên (L-SIZE, L-XY) và camera (L-YAW) để xác nhận trước khi sửa cả batch. Sau khi sửa, mở lại 2 box khác để xác minh.
- Coi batch không có lỗi hàng loạt khi không chỉ số nào vượt ngưỡng với n ≥ 15; vẫn mở ngẫu nhiên 2 box để tránh bỏ sót.
- Kết luận là lỗi hàng loạt khi script cảnh báo với n ≥ 15 và ≥ 2/3 box mở ra thấy cùng một lỗi. Chỉ 1/3 khớp, hoặc cảnh báo với n < 15, thì Hold.
- Tham số sửa lấy từ trung vị cả class do script đo, không lấy từ một box. Sửa xong mà chỉ số trong `batch_report_sau_sua.json` xấu đi thì hoàn tác.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 15:10: thêm batch_rule_xy_shift (dò dịch box tối đa số điểm, Car và Cyclist) vì quy tắc XY theo tâm điểm Car bỏ sót lo1; quy tắc đáy − mặt đất chạy cả Cyclist vì lo6 Cyclist lệch +0,56 m.
- thay đổi 16:10: vòng 2 lo5 và vòng 3 lo4 của P4 mở trên máy M4 (tạo lại task D25-DAIHA-lo5 và D25-DAIHA-FIX-lo4) vì máy giữ task gốc đang bận; không đổi box đã chọn.
- thay đổi 16:20: các lượt còn lại (vòng 2 lo1, lo3; vòng 3 lo6, lo1) do P4 mở trên M4 thay P1/P2 để kịp giờ; nhật ký ghi reviewer=P4. Tổng opened=Y là 22/40.
- thay đổi 16:40: QC 60 box do P4 chấm trên M4 bằng số liệu point cloud (thay vì chia cho M1–M4), mức `chinh` khi đáy lệch > 0,6 m hoặc box trống.
