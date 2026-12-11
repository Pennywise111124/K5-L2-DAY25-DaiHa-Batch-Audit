# Kiểm tra CVAT P2 · DaiHa · Bản nháp chờ người kiểm lại

Đã mở 9 box gốc trên CVAT, 3 box/lô ở lo4, lo6, lo2. Không áp dụng phép scale/dịch/xoay vào task gốc; chưa chốt lỗi cả lô hoặc bản sửa chính thức. Nhật ký thực tế ở `audit_log.csv` (reviewer=P2, pass=2, fixed=N).

## Task và box để kiểm lại

| Lô | Job CVAT | Frame index | Frame | box gốc | Shape trong UI | pp_id |
|---|---|---:|---|---|---:|---|
| lo4 | [79](http://localhost:8080/tasks/68/jobs/79) | 5 | s05f09 | p1 | 147 | 949 |
| lo4 | [79](http://localhost:8080/tasks/68/jobs/79) | 3 | s04f07 | p22 | 124 | 823 |
| lo4 | [79](http://localhost:8080/tasks/68/jobs/79) | 2 | s03f52 | p27 | 87 | 188 |
| lo6 | [80](http://localhost:8080/tasks/69/jobs/80) | 0 | s01f43 | p33 | 33 | 439 |
| lo6 | [80](http://localhost:8080/tasks/69/jobs/80) | 5 | s05f41 | p5 | 170 | 311 |
| lo6 | [80](http://localhost:8080/tasks/69/jobs/80) | 3 | s03f57 | p5 | 111 | 615 |
| lo2 | [81](http://localhost:8080/tasks/70/jobs/81) | 5 | s05f28 | p4 | 115 | trống trong nguồn |
| lo2 | [81](http://localhost:8080/tasks/70/jobs/81) | 1 | s01f44 | p21 | 45 | trống trong nguồn |
| lo2 | [81](http://localhost:8080/tasks/70/jobs/81) | 4 | s04f12 | p19 | 108 | trống trong nguồn |

Nhập frame index ở thanh trên rồi Enter. Có thể dùng Filters > Objects > ObjectID == Shape trong UI để chọn đúng box. Chọn Details và xem Top/Side/Front; nhấn biểu tượng fullscreen của từng góc nhìn để phóng lớn. Shape UI là số trong phiên giao diện hiện tại; đối chiếu thêm frame, pp_id hoặc tọa độ JSON nếu CVAT đánh lại số sau thay đổi.

## Nhận xét sau khi mở

| Lô | Quan sát trực quan | Bằng chứng script | Trạng thái trước khi chốt |
|---|---|---|---|
| lo4 | p22 và p27 có cụm điểm vượt cạnh box; p1 thưa/tối, chưa rõ. Phù hợp nghi vấn kích thước thiếu, nhưng chưa đủ khẳng định mọi điểm ngoài cạnh thuộc cùng vật thể | 135 Car; trung vị l/w/h thấp hơn peer 12,34%/14,42%/14,81%; 0% trong Bảng 4.3 | Giữ bản thử Car ×1,15 và keep-base trong local; người dùng kiểm lại trước khi xác nhận E3/phạm vi lô |
| lo6 | p33 và s05f41 p5 có cụm điểm xuống dưới cạnh đáy; s03f57 p5 thưa/tối, chưa xác định rõ mặt đường. Phù hợp nghi vấn nâng Z, không dùng một box để chọn dz | 128 Car; 117 ground hợp lệ; đáy−ground trung vị +0,51785 m | Giữ bản thử Car dz=−0,50 m trong local; người dùng xác nhận mặt đường và phạm vi sửa |
| lo2 | Các box có vùng trống/điểm tập trung một mặt; chưa phân biệt chắc box lớn với che khuất hoặc khác loại xe. Không xác nhận được phép scale chung | 61 Car trong 50 m; dài trung vị 4,3863 m so peer 4,0191 m (+9,14%), vẫn trong Bảng 4.3 | Không sửa lo2 chỉ vì cờ; người dùng kiểm lại camera/loại xe và kích thước thực tế |

Đây là quan sát sơ bộ, không ghi các box chưa rõ là OK hoặc tự điền E3/E2. Cột code/level/scope trong nhật ký để trống chờ người kiểm kết luận; chưa coi là đạt điều kiện ≥2/3 box xác nhận cùng một lỗi. Chưa điền quyết định Release/Hold/Rework.

## Độ chính xác dữ liệu nạp vào CVAT

- Task lo4 #68: 6 frame, 170 cuboid; lo6 #69: 6 frame, 192 cuboid; lo2 #70: 6 frame, 145 cuboid. Đây là toàn bộ dữ liệu task, khác số mẫu đã lọc 50 m trong báo cáo script.
- Lần import Datumaro ban đầu làm tròn tọa độ/kích thước/yaw tới 2 chữ số, sai khác tối đa 0,005 (m hoặc radian theo trường). Kiểm tra này đã phát hiện và khôi phục độ chính xác JSON gốc cho đủ 507 cuboid; không áp dụng tham số sửa lỗi.
- Trước khi khôi phục, tất cả 507 cuboid đều khớp duy nhất dữ liệu nguồn sau làm tròn, nên không ghi đè thay đổi thủ công khác. Giữ nguyên số box, label, frame, ID và thuộc tính của task.
- Các quan sát ở trên được thực hiện trên bản import ban đầu, có sai khác làm tròn tối đa 0,005. Khi người dùng xem lại hãy refresh trang để lấy tọa độ gốc đã khôi phục. Không tính thao tác import/khôi phục độ chính xác thành phép sửa lỗi cả lô.

## Việc còn chờ người dùng

1. Xem lại các box trong bảng và kết luận box nào thực sự có E2/E3, box nào chưa đủ rõ. Ghi cả lượt mở lại theo quy tắc ngân sách.
2. Xác nhận phạm vi class của phép sửa; bản thử hiện chỉ tác động Car, không suy rộng tự động sang Cyclist/Pedestrian.
3. Chỉ sau khi xác nhận đủ bằng chứng mới đưa bản sửa vào ket-qua, ghi fix_log và tạo task chứa bản sửa để kiểm 2 box khác mỗi lô.
4. Sau đó xuất batch_report_sau_sua.json chính thức, chốt các file trước khi rút QC.

Nhật ký hiện có dùng 9 lượt, còn 31/40 theo máy này. Phải cộng các lượt của thành viên khác trước khi sử dụng số lượt còn lại. Chưa commit/push kết quả kiểm trực quan trong lần này.


## Sau xác nhận của người dùng

Người dùng đã phản hồi kiểm thấy ổn và đồng ý bản thử. Đã áp dụng Car lo4 ×1,15 cho dài/rộng/cao, giữ đáy; Car lo6 dz=−0,50 m. Lo2 giữ nguyên. Đã lưu ket-qua/lo4_fixed.json, lo6_fixed.json, batch_report_sau_sua.json và fix_log.csv.

Báo cáo sau sửa: lo4/lo6 hết cờ tương ứng; lo2 vẫn còn L-SIZE. Số cặp box–mã 516 → 410. Chưa xác minh pass=3 bằng 2 box khác/lô; cột rechecked để trống. Đây chưa phải quyết định Release/Hold/Rework hay nghiệm thu QC.

Người dùng chưa cung cấp số lượt mở lại cụ thể. Nhật ký hiện chỉ đếm 9 lượt đã ghi của công cụ; chưa thể khẳng định ngân sách tổng thực tế còn 31. Không tự tạo thêm dòng mở box hoặc gán mã lỗi/OK theo lời xác nhận chung.


## Cập nhật chỉ dẫn mới — thay thế tham số cũ

Đã chuẩn bị lại lo4 chỉ Car ×1,16 keep-base và lo6 mọi class dz=−0,45 m từ dữ liệu gốc. Bản cũ không còn là bản đang dùng. Báo cáo sau sửa mới có 403 cặp box–mã; chỉ lo2 còn L-SIZE. Chưa mở thêm box ở vòng 1 và chưa kiểm pass 3 trên các bản mới; toàn bộ nhận xét CVAT trong bảng trên là bản gốc, không phải xác minh bản sửa mới. Lịch sử fix_log được giữ, 2 dòng mới ghi rõ thay thế từ nguồn gốc.


## Đồng bộ main của nhóm

Đã tích hợp luật batch_rule_xy_shift và báo cáo mới của P1 (commit e2081e8). Báo cáo gốc hiện có thêm lo1 L-XY. Báo cáo sau sửa hiện tại vẫn có lo1 L-XY và lo2 L-SIZE; lo4/lo6 hết cờ tương ứng. Chưa sửa lo1 vì chưa có xác nhận/phép sửa của lô này trong phạm vi công việc hiện tại. Mọi câu trước đây nói chỉ lo2 còn cờ được thay thế bởi cập nhật này.
