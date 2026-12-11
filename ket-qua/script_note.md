# Ghi chú script · Nhóm DaiHa · P2

## Quy tắc hiện tại

Lọc tâm box trong 50 m; tối thiểu 15 box/class. So với trung vị các lô còn lại cùng class, cần ít nhất 3 lô peer đủ mẫu. Mọi rule xuất n, mẫu hợp lệ và số liệu kể cả khi không có cờ.

| Rule | Class kết luận | Ngưỡng |
|---|---|---|
| base / L-Z | Car | Lệch REF_BASE −1,74 m >0,25 m và lệch peer >0,20 m |
| ground / L-Z | Car, Cyclist | Trung vị đáy−ground lệch 0 >0,25 m và lệch peer >0,20 m; ≥15 mẫu ground hợp lệ |
| size / L-SIZE | Car | Cạnh trung vị lệch peer >8% hoặc tỷ lệ trong Bảng 4.3 thấp hơn >25 điểm phần trăm |
| xy / L-XY | Car | Offset x/y lệch peer >0,25 m, ≥70% cùng chiều, ≥15 box có ít nhất 5 điểm |
| yaw / L-YAW | Car, Cyclist | Tỷ lệ lệch >135° với Car gần nhất trong 8 m cao hơn peer ≥30 điểm phần trăm; camera xác nhận ≥2 box |
| box flags | Mọi class | E2: đáy−ground >0,30 m; E3: ngoài bảng nới 15%; E6: <5 điểm; chỉ là cờ tham khảo |

Ground bỏ mẫu thiếu dữ liệu. XY dùng trung vị điểm trong box, kèm offset xuyên tâm/ngang và số điểm; không tự loại được thiên lệch phía cảm biến. Yaw tính khoảng cách góc 0–180°. Không kết luận lỗi cả lô cho Pedestrian/Truck/Bus ít mẫu. Nhiều dòng rule cùng lot phải lấy hợp các cờ true; L-NONE ở một rule không phủ định rule khác.

Cập nhật theo chỉ dẫn mới: ground áp dụng cả Cyclist. Base tuyệt đối vẫn chỉ dùng Car để tránh suy rộng lệch mặt đất cố định cho Cyclist ở lô khác. P1 cần ghi thay đổi này trong kế hoạch nếu kế hoạch đã khóa.

## Báo cáo gốc cho vòng 1

| Lô | Cờ | Số chính |
|---|---|---|
| lo1 | Không có cờ cả lô | Car n=141, đáy −1,627 m |
| lo2 | L-SIZE, cần xác minh | Car n=61, dài 4,3863 m so peer 4,0191 m (+9,14%), vẫn trong Bảng 4.3 |
| lo3 | Không có cờ cả lô | Car n=138, đáy −1,719 m, l/w/h=4,019/1,737/1,495 m |
| lo4 | L-SIZE | Car n=135, 3 cạnh nhỏ hơn peer 12,34%/14,42%/14,81%, 0% trong bảng. Kích thước Cyclist bình thường (96,67% trong bảng) |
| lo5 | Không có cờ cả lô | Car n=123, đáy −1,620 m, l/w/h=4,116/1,741/1,504 m; không có cờ XY |
| lo6 | L-Z | Car ground +0,51785 m (117 mẫu); Cyclist +0,55467 m (56 mẫu) |

Vòng 1 chỉ đọc báo cáo gốc, chưa mở thêm box. Phiếu cá nhân đã ghi lo3/lo4 và lo5 do người dùng kiêm P2/P3. Những lượt đã mở trước vẫn giữ trong audit_log.csv; không đặt lại ngân sách.

## Các bản sửa theo chỉ dẫn mới

Đã tạo lại từ prelabel gốc, không áp dụng chồng bản cũ:

- lo4: chỉ Car ×1,16 cho dài/rộng/cao, giữ đáy; 135 box.
- lo6: dz=−0,45 m cho mọi class; 192 box, gồm Car/Cyclist/Pedestrian.
- lo2: giữ nguyên; cảnh báo L-SIZE vẫn cần người quyết định đối chiếu bằng chứng.

Bản cũ lo4 ×1,15 / lo6 chỉ Car −0,50 m đã thay thế; lịch sử vẫn ở fix_log.csv và bản sao local/previous_p2_fix/. Các file mới chưa được coi đã qua pass 3: rechecked để trống, chưa QC, chưa quyết định Release/Hold/Rework.

Báo cáo sau sửa: lo4/lo6 hết cờ tương ứng; lo2 vẫn L-SIZE. Số cặp box–mã 516 →403 (không phải số box riêng biệt). Xem chi tiết batch_report_sau_sua.json và fix_log.csv.

## Cảnh báo nhầm, chỗ bỏ sót và kiểm lại

Lo2 có thể khác cơ cấu xe: dài trung vị vẫn trong bảng chuẩn nhưng vượt peer 8%; không tự sửa theo cờ. E6 có thể do xa/che khuất, không đồng nghĩa box ma. Ground có thể bị địa hình/vành nhiễu; XY chỉ đo điểm còn lọt box, box trượt xa có thể không còn điểm. Yaw 180° không đổi footprint, phải đối chiếu camera; xe ngược chiều dễ gây cờ nhầm. Script không phát hiện vật bị bỏ sót E5.

Quy tắc AI hỗ trợ được kiểm bằng dữ liệu giả: lô sạch, lệch chung mọi lô, từng lỗi riêng, mẫu thưa/thiếu peer, yaw vòng góc, Cyclist có ground hợp lệ riêng, và phép sửa giữ đáy/metadata. Đã mở 9 box gốc trong lần kiểm trước; nhận xét còn thận trọng ở p2_cvat_review.md. Chưa ghi nhận kết luận từng box từ người dùng hoặc số lượt người dùng mở lại, nên chưa tự điền code/OK và chưa khẳng định ngân sách tổng còn bao nhiêu.
