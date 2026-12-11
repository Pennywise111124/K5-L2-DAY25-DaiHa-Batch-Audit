# Ghi chú script · Nhóm DaiHa · P2 (P1 cập nhật 15:10 khi P2 bận, đã báo LC)

## 1. Quy tắc và ngưỡng

Chạy trên đủ 6 lô, chỉ lấy box có tâm trong bán kính 50 m, giữ `p<n>` theo vị trí trong frame gốc. Mỗi lô so với trung vị của các lô còn lại cùng class, cần ít nhất 3 lô đối chiếu đủ mẫu. Chỉ bật cờ khi class có n ≥ 15.

| Quy tắc | Class | Điều kiện cảnh báo |
|---|---|---|
| `batch_rule_base` · L-Z | Car | Đáy trung vị lệch −1,74 m > 0,25 m **và** lệch lô khác > 0,20 m |
| `batch_rule_ground` · L-Z | Car, Cyclist | Trung vị (đáy − mặt đất quanh box) > 0,25 m **và** lệch lô khác > 0,20 m. Cyclist chỉ dùng quy tắc này vì đáy tuyệt đối của Cyclist đổi theo cảnh (lề, làn xe đạp). |
| `batch_rule_size` · L-SIZE | Car | Một cạnh trung vị lệch lô khác > 8%, hoặc tỉ lệ trong Bảng 4.3 thấp hơn > 25 điểm % |
| `batch_rule_xy` · L-XY | Car | Trung vị (tâm điểm trong box − tâm box) theo x/y lệch lô khác > 0,25 m, ≥ 70% box cùng chiều |
| `batch_rule_xy_shift` · L-XY (mới) | Car, Cyclist | Dò một phép dịch chung (dx, dy) trong ±0,6 m (lưới 0,1 m rồi 0,025 m) làm số điểm LiDAR trung bình trong box lớn nhất. Cờ khi \|dịch\| ≥ 0,25 m, số điểm tăng ≥ 30% và \|dịch\| lớn hơn lô khác ≥ 0,2 m. `evidence` ghi luôn `suggested_fix`. |
| `batch_rule_yaw` · L-YAW | Car, Cyclist | Tỉ lệ lệch yaw > 135° so với Car gần nhất trong 8 m cao hơn lô khác ≥ 30 điểm % |
| `batch_rule_box_flags` | mọi class | Chỉ báo tỉ lệ E2/E3/E6, không tự kết luận |

Vì sao thêm `batch_rule_xy_shift`: tâm các điểm trong box luôn lệch về phía cảm biến (chỉ thấy mặt gần của vật), nên cách so tâm điểm của `batch_rule_xy` bị nhiễu theo cảnh và bỏ sót lo1. Cách dò dịch so trực tiếp box với đám điểm: lô sạch đạt cực đại ở (0, 0), lô bị dịch đạt cực đại ở đúng độ dịch. Đã kiểm bằng test dữ liệu giả (`tests/test_batch_checks.py::ShiftRule`) và trên 6 lô thật: lo2, lo3, lo5, lo6 cho \|dịch\| ≤ 0,18 m, số điểm tăng ≤ 8%.

Một lô có nhiều dòng rule. Khi tổng hợp, nhóm theo lô và lấy hợp các dòng `flag=true`; L-NONE của một rule không phủ định rule khác.

## 2. Kết quả trên pre-label gốc (`batch_report.json`)

| Lô | Cờ | Bằng chứng chính |
|---|---|---|
| lo1 | **L-XY** (Car, Cyclist) | Dịch tốt nhất Car dx −0,375, dy +0,325 m (0,50 m), điểm/box 178 → 258 (×1,45); Cyclist dx −0,40, dy +0,35 m, ×1,73. Lô khác: ×1,00–1,08. |
| lo2 | L-SIZE (Car), **nghi nhầm** | Dài +9,1%, rộng +5,7%, cao +4,3% so với lô khác (n=61); 50,8% trong Bảng 4.3 so với 57,4%. Chỉ chiều dài vượt ngưỡng 8%. |
| lo3 | Không | — |
| lo4 | **L-SIZE** (Car) | Dài/rộng/cao 3,54/1,49/1,27 m, nhỏ hơn lô khác 12,3%/14,4%/14,8%; 0% trong Bảng 4.3 so với 57,4% (n=135). Cyclist lo4 bình thường. |
| lo5 | Không | — |
| lo6 | **L-Z** (Car, Cyclist) | Đáy Car −1,230 m so với lô khác −1,699 m (+0,47 m); đáy − mặt đất Car +0,52 m (lô khác 0,08), Cyclist +0,56 m (lô khác 0,12). Pedestrian +0,87 m (n=5, chỉ tham khảo). |

`flags.csv` có 516 cặp box–mã (không phải 516 box). Bảng lô × class × khoảng cách ở `p2_flags_summary.md`.

## 3. Cảnh báo nhầm và chỗ bỏ sót

- **lo2 L-SIZE có thể là cảnh báo nhầm:** chỉ chiều dài vượt ngưỡng (+9,1% so với 8%), các cạnh khác dưới 6%, trung vị vẫn trong Bảng 4.3. lo2 là lô duy nhất có Truck/Bus, có thể là cảnh có nhiều xe lớn. Cần mở box; không rõ thì Hold, không sửa.
- **lo4 bị `batch_rule_xy_shift` gần bật cờ nhầm:** box co nhỏ tự "trượt" về phần dày điểm (dịch 0,39 m) nhưng số điểm chỉ tăng ×1,21 < 1,30 nên không bật. Ngưỡng tăng điểm là thứ chặn cảnh báo nhầm này.
- **lo1 Cyclist L-Z sau khi sửa XY là cảnh báo nhầm biên:** sau khi dịch, đáy − mặt đất của Cyclist lo1 là +0,31 m, lệch lô khác +0,21 m (ngưỡng 0,20). Nhưng phân bố rất rộng (p25 −0,05, p75 +0,57) chứ không dịch đều như lo6, và đỉnh đám điểm cao hơn đỉnh box +0,21 m (lô khác −0,19 đến −0,01). Box bị nâng thật thì đỉnh box phải cao hơn đỉnh điểm, nên đây không giống L-Z. lo4 Cyclist cũng có +0,21 m. Cần xem view bên 1–2 Cyclist lo1 ở vòng 3.
- `batch_rule_base` không dùng cho Cyclist: lo1 và lo4 có đáy Cyclist −1,18/−1,14 m so với −1,56 m tham chiếu nhưng đáy − mặt đất chỉ +0,21 m, nên lệch chủ yếu do cảnh.
- E6 có thể do xa hoặc bị che, không đồng nghĩa box ma. E2 chịu ảnh hưởng địa hình ở vành mặt đất.
- **Không bắt được:** yaw ngược 180° (khung box vẫn khớp đám điểm; so với xe lân cận nhiễu vì xe ngược chiều, tỉ lệ 13–41% ở mọi lô). Phải xem camera ít nhất 2 box. Script cũng không bắt vật bị bỏ sót (E5) và không phân biệt nguyên nhân model/quy trình/cảm biến.
- Pedestrian (5–14 box/lô), Truck, Bus không dùng để kết luận lỗi cả lô.

## 4. Thử sửa (bản nháp trong `local/thu/`, chưa chốt)

| Lô | Lệnh `fix_lot.py` | Trước → sau |
|---|---|---|
| lo1 | `--dx -0.375 --dy 0.325` (mọi class) | Dịch tốt nhất Car 0,50 → 0,00 m; Cyclist 0,53 → 0,04 m. Hết cờ L-XY. |
| lo4 | `--class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base` | Lệch so với lô khác −12,3/−14,4/−14,8% → +1,5/−0,7/−1,2%; trong Bảng 4.3 0% → 52,6%. Hết cờ L-SIZE. |
| lo6 | `--dz -0.45` (mọi class) | Đáy − mặt đất Car 0,52 → 0,07 m, Cyclist 0,56 → 0,11 m. Hết cờ L-Z. |

Cách chọn tham số: lo1 lấy phép dịch dò chung trên mọi box của lô. lo4 lấy trung bình 3 tỉ lệ (lô khác ÷ lo4) = 1,141/1,169/1,174 → 1,16. lo6 lấy trung bình lệch so với lô khác của đáy Car (+0,47) và đáy − mặt đất Car/Cyclist (+0,44/+0,44) → 0,45. P2 ban đầu thử dz −0,50 chỉ cho Car: đổi sang −0,45 cho mọi class vì Cyclist cũng lệch.

Tổng cặp box–mã 516 → 394 ở bản thử. Còn cờ lo2 L-SIZE (chưa sửa, chờ mở box) và cờ biên lo1 Cyclist L-Z (xem mục 3). Đây là kiểm tra số học; chỉ chép sang `ket-qua/lo<n>_fixed.json` sau khi vòng 2 mở box xác nhận ≥ 2/3.

Quy tắc mới có AI hỗ trợ. Nhóm đã kiểm lại bằng: 4 test dữ liệu giả cho `xy_shift`, toàn bộ 67 test chạy qua, và đối chiếu kết quả trên 4 lô không bị dịch (cực đại tại ≤ 0,18 m).


## Bàn giao P2/P3 vòng 1 — cập nhật hiện tại

Giữ toàn bộ luật XY mới và số liệu lo1 của P1 trên main. Phiếu cá nhân đã ghi lo3/lo4 (P2), lo5 (kiêm P3). Chỉ đọc báo cáo ở vòng 1; chưa mở thêm box. Nhật ký cũ có 9 lượt của công cụ; số lượt người dùng mở lại chưa được cung cấp.

Đã chuẩn bị lại lo4 Car ×1,16 keep-base (135 box) và lo6 mọi class dz=−0,45 m (192 box) trong ket-qua từ prelabel gốc. Bản cũ ×1,15 / chỉ Car −0,50 m đã bị thay thế; lịch sử vẫn còn trong fix_log và local/previous_p2_fix. Đây chưa phải bản đã qua pass 3: rechecked trống, chưa xác minh 2 box khác/lô hoặc QC.

Báo cáo sau sửa đang dùng các file hiện có trong ket-qua, không có bản sửa lo1: lo1 vẫn L-XY, lo2 vẫn L-SIZE; lo4 và lo6 hết cờ. Số cặp box–mã 516 →403. Lo4 trong Bảng 4.3 0% →52,59%; lo6 ground Car +0,518 →+0,068 m, Cyclist +0,555 →+0,105 m. Số 394 và thử sửa lo1 trong mục 4 ở trên là thử nghiệm P1, không phải trạng thái các file _fixed hiện tại.

Task CVAT gốc giữ nguyên nhãn gốc. Chưa nhận tệp nhật ký đính kèm mới trong tin phân công, nên giữ audit_log và lịch sử fix_log thực tế; không thay bằng mẫu trống. Chưa thực hiện báo cáo model/tickets P3 trong phần vòng 1 này.
