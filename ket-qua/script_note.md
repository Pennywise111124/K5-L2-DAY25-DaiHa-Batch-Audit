# Ghi chú script · Nhóm DaiHa · P2

## 1. Quy tắc và ngưỡng

Chạy trên đủ 6 lô; lọc tâm box trong bán kính 50 m, giữ nguyên `p<n>` theo vị trí trong frame gốc. Đối chiếu với trung vị thống kê của các lô còn lại cùng class; cần ít nhất 3 lô đối chiếu đủ mẫu. Không dùng số box gộp của lô khác để áp đảo một lô ít box.

| Quy tắc | Điều kiện cảnh báo | Số mẫu dùng |
|---|---|---|
| L-Z / base | Car: đáy trung vị lệch REF_BASE −1,74 m >0,25 m và lệch lô khác >0,20 m | ≥15 Car |
| L-Z / ground | Car: trung vị (đáy − ground) lệch 0 >0,25 m và lệch lô khác >0,20 m | ≥15 Car có ground hợp lệ |
| L-SIZE | Car: cạnh trung vị lệch lô khác >8%, hoặc tỷ lệ trong Bảng 4.3 thấp hơn >25 điểm phần trăm | ≥15 Car |
| L-XY | Car: trung vị offset điểm trong box theo x/y lệch lô khác >0,25 m và ≥70% offset cùng chiều lệch | ≥15 Car có ≥5 điểm trong box |
| L-YAW | Car/Cyclist: tỷ lệ lệch yaw >135° so với Car gần nhất trong 8 m cao hơn lô khác ≥30 điểm phần trăm | ≥15 box có Car lân cận |
| Box flags | E2: đáy cách ground >0,30 m; E3: ngoài Bảng 4.3 đã nới 15%; E6: <5 điểm | Chỉ báo cáo, không tự kết luận lỗi cả lô |

Ground dùng percentile 5 ở vành quanh footprint; vành thưa trả None và bị loại khỏi mẫu ground. Offset dùng trung vị tọa độ các điểm trong box. Có xuất offset xuyên tâm/ngang và số điểm trung vị để xem thiên lệch mặt nhìn thấy của LiDAR. So sánh XY chính vẫn theo x/y như giả thuyết; không tự thay ngưỡng. Tỷ lệ cùng chiều dùng dấu offset thô theo trục có chênh lệch, chưa hiệu chỉnh theo vị trí/vật che khuất.

Mỗi rule có `n_<class>`, số mẫu hợp lệ riêng, thống kê và giá trị đối chiếu trong evidence. Một lô có nhiều dòng rule, kể cả dòng không bật cờ. Khi tổng hợp phải nhóm theo lot, lấy hợp các dòng `flag=true`; L-NONE của một rule không phủ định cảnh báo rule khác. Hai rule base/ground cùng bật trên lo6 là một loại lỗi L-Z, không phải hai lỗi khác nhau.

## 2. Kết quả chạy dữ liệu gốc

| Lô | Cờ script | Bằng chứng Car |
|---|---|---|
| lo1 | Không có cờ cả lô | n=141; đáy −1,6269 m |
| lo2 | L-SIZE, cần xác minh | n=61; dài 4,3863 m so với 4,0191 m, +9,14%; 50,82% box trong Bảng 4.3 |
| lo3 | Không có cờ cả lô | n=138; đáy −1,71925 m |
| lo4 | L-SIZE | n=135; dài/rộng/cao 3,5398/1,4863/1,2741 m; thấp hơn lô khác 12,34%/14,42%/14,81%; 0% trong Bảng 4.3 so với 57,45% |
| lo5 | Không có cờ cả lô | n=123; đáy khoảng −1,62 m |
| lo6 | L-Z | n=128; đáy −1,2297 m so với tham chiếu −1,74 m và lô khác −1,69885 m; 117 mẫu ground, lệch ground trung vị +0,51785 m |

516 dòng cờ từng box trong `flags.csv` là số cặp box–mã, không phải 516 box khác nhau. Bảng lô × class × khoảng cách đã xuất ở `p2_flags_summary.md` cho P3.

## 3. Cảnh báo nhầm và chỗ bỏ sót

- Chưa có xác nhận CVAT nên chưa biết cảnh báo nào đúng/nhầm. lo2 là ứng viên cảnh báo nhầm: chiều dài trung vị 4,3863 m vẫn trong Bảng 4.3, nhưng nhỉnh hơn nhóm xe ở lô khác hơn ngưỡng 8%. Không tự sửa lo2 theo cờ này.
- E6 có thể do xa, che khuất hoặc box sai vị trí/kích thước; không đồng nghĩa box ma. E2 có thể chịu ảnh hưởng địa hình ở vành ground. E3 từng box dùng biên nới 15%, trong khi tỷ lệ kích thước cả lô dùng bảng gốc.
- XY có thiên lệch về cảm biến và phụ thuộc những điểm còn lọt vào box; box dịch quá xa không còn điểm sẽ bị loại. Phải kiểm top view/camera để bù, không lấy offset một box làm tham số cả lô.
- Yaw ngược 180° giữ nguyên footprint, không thể xác nhận bằng đám điểm. So xe lân cận dễ nhầm khi khác làn/ngược chiều; bắt buộc xem camera ít nhất 2 box. Không có cờ yaw không chứng minh yaw đúng.
- Script không bắt được vật thật bị bỏ sót (E5), và không tự phân biệt lỗi model với quy trình/cảm biến. Pedestrian/Truck/Bus không dùng kết luận lỗi cả lô theo kế hoạch này.
- Cờ chỉ là đầu vào kiểm tra: cần ≥2/3 box cùng lỗi mới chốt sửa; ít bằng chứng thì chuyển cho P1 xem xét Hold. P1 duyệt ngưỡng và ghi thay đổi kế hoạch nếu cần.

## 4. Thử sửa để kiểm quy tắc AI hỗ trợ

Đã thử riêng Car trong `local/`, chưa chốt bản sửa chính thức:

| Lô | Tham số thử | Chỉ số trước → sau |
|---|---|---|
| lo4 | scale l/w/h =1,15; keep-base | Tỷ lệ trong Bảng 4.3: 0% → 45,19%; hết cờ L-SIZE; giữ đáy |
| lo6 | dz=−0,50 m | Đáy −1,2297 → −1,7297 m; lệch ground +0,51785 → +0,01785 m; hết cờ L-Z |

Tổng cặp box–mã 516 →410 ở bản thử. Cờ lo2 vẫn còn. Đây là kiểm tra số học, chưa phải bằng chứng box khớp vật thật. Các class khác vẫn giữ gốc; không suy rộng tham số Car cho Cyclist/Pedestrian khi chưa kiểm tra.

Quy tắc do AI hỗ trợ được kiểm bằng test dữ liệu giả: lô sạch, lệch chung mọi lô, từng lỗi riêng, thiếu mẫu/thiếu ground/thiếu peer, yaw vòng 0–360°, và giữ đáy/metadata khi sửa. Cần người kiểm lại các box trong CVAT và ghi bằng chứng thực tế trước khi P1 duyệt. Chưa mở box bằng công cụ trong phiên này.

## 5. Phần còn phụ thuộc thao tác nhóm

Chưa có `_fixed.json` chính thức trong `ket-qua/` và chưa xuất `batch_report_sau_sua.json` chính thức: phải xác nhận CVAT, chốt phạm vi class, ghi phép sửa, rồi chạy lại. Không dùng báo cáo thử trong `local/` thay báo cáo sau sửa đã xác minh.

Lệnh Windows và cách bàn giao nằm trong `p2_huong_dan.md`. P3 và quyết định Release/Hold/Rework chưa thực hiện.
