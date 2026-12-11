# P2 · DaiHa · Lệnh hiện tại

## Vòng 1

Chỉ đọc ket-qua/batch_report.json và script_note.md. Phiếu vòng 1 ở ngay-25/phieu-ca-nhan.md đã ghi lo3/lo4 (P2) và lo5 (kiêm P3). Không mở thêm box trong bước này. Nhật ký cũ giữ nguyên; số lượt người dùng mở lại chưa được cung cấp.

## Đo dữ liệu gốc

```powershell
.\.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
.\.venv\Scripts\python.exe -X utf8 scripts/summarize_flags.py data ket-qua/flags.csv --out ket-qua/p2_flags_summary.md
```

## Tham số theo chỉ dẫn mới

File đã chuẩn bị trong ket-qua nhưng chưa qua xác minh pass 3. Các lệnh tái tạo dưới đây luôn lấy prelabel gốc, không lấy file đã sửa để tránh cộng dồn. Nếu đầu ra đã có thì công cụ dừng; chỉ thêm --force khi chủ động thay bản hiện tại.

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo4/prelabel.json --out ket-qua/lo4_fixed.json --class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45
.\.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json --flags local/flags_sau_sua.csv
```

Lo4 chỉ sửa Car. Lo6 không truyền --class nên dịch mọi class. Bản local/lo4_fixed.json và local/lo6_fixed.json cũ chỉ là lịch sử thử, không phải bản hiện tại. Lo2 giữ nguyên, cảnh báo chưa được kết luận là lỗi cả lô.

## Còn phải xác minh

Không ghi rechecked=Y khi chưa mở 2 box khác/lô trên task chứa bản sửa mới. Task gốc lo4 #68, lo6 #69, lo2 #70 hiện giữ prelabel gốc, không tự đổi thành bản sửa. QC chỉ rút sau khi chốt các bản sửa; P1 phụ trách quyết định lô và tag khóa/nộp. Chưa thực hiện model_defect_report hoặc tickets P3 trong phần vòng 1 này.

```powershell
$env:PYTHONUTF8='1'
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -X utf8 -m labkit --checkpoint audit
git status --short
```

Mọi người báo kết quả mở box/phép sửa cho người giữ vai P3 cập nhật audit_log.csv và fix_log.csv. Chưa nhận được tệp đính kèm mới trong tin phân công; không ghi đè nhật ký hiện có bằng mẫu trống.


Đã đồng bộ main có batch_rule_xy_shift của P1. Báo cáo gốc có lo1 L-XY; hiện chưa có lo1_fixed.json trong ket-qua nên báo cáo sau sửa vẫn cảnh báo lo1 cùng lo2. Chỉ lo4/lo6 đã được chuẩn bị bản sửa mới; không hiểu nhầm toàn bộ 6 lô đã hết cờ.
