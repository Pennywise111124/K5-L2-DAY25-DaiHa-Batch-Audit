# P2 · DaiHa · Hướng dẫn chạy và bàn giao

Môi trường Python 3.12 và thư viện đã cài trong `.venv/`. PowerShell chạy trực tiếp interpreter dưới đây, không cần kích hoạt venv. Dữ liệu đủ 6 lô nằm trong `data/`; gói mã hóa và bản sửa thử ở `local/`, đã được gitignore.

## Đo bản gốc

```powershell
.\.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
.\.venv\Scripts\python.exe -X utf8 scripts/summarize_flags.py data ket-qua/flags.csv --out ket-qua/p2_flags_summary.md
.\.venv\Scripts\python.exe -X utf8 -m labkit --checkpoint script
```

Checkpoint script còn kiểm tra `audit_plan.md` của P1. Nếu thiếu thì P1 phải hoàn tất; không tạo kế hoạch giả để vượt kiểm tra.

## Các bản thử đang có (cập nhật 15:10)

- `local/thu/lo1_fixed.json`: mọi class dx −0,375, dy +0,325 m.
- `local/thu/lo4_fixed.json`: Car ×1,16 cho dài/rộng/cao, giữ đáy.
- `local/thu/lo6_fixed.json`: mọi class dz −0,45 m (thay bản cũ chỉ Car dz −0,50 vì Cyclist cũng lệch +0,56 m).
- lo2: không có bản sửa thử; cần mở box xác minh cảnh báo kích thước trước.

Các file này chỉ là nháp. Sau khi nhóm xác nhận ≥2/3 box cùng lỗi, mới chạy lại phép sửa vào `ket-qua/lo<n>_fixed.json`. Nếu tham số đã dùng ở CVAT khác bản thử thì không chép nguyên bản thử. Ghi nhật ký sửa thực tế theo nhiệm vụ P3.

Lệnh sửa, chỉ dùng khi đã xác nhận:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo1/prelabel.json --out ket-qua/lo1_fixed.json --dx -0.375 --dy 0.325
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo4/prelabel.json --out ket-qua/lo4_fixed.json --class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45
```

Tạo lại bản thử trên máy chung (ghi vào `local/thu/`):

```powershell
New-Item -ItemType Directory -Force local/thu | Out-Null
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo1/prelabel.json --out local/thu/lo1_fixed.json --dx -0.375 --dy 0.325 --force
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo4/prelabel.json --out local/thu/lo4_fixed.json --class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base --force
.\.venv\Scripts\python.exe -X utf8 scripts/fix_lot.py data/lo6/prelabel.json --out local/thu/lo6_fixed.json --dz -0.45 --force
.\.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --fixed local/thu --out local/thu/batch_report_thu.json --flags local/thu/flags_thu.csv
```

Không tự ghi đè file đã có; `--force` chỉ dùng khi chủ động thay bản sửa. Yaw tính bằng radian. Khi đổi chiều cao dùng `--keep-base` nếu cần giữ đáy. Công cụ giữ metadata và `pp_id`; chỉ xóa box mới thay vị trí `p<n>` của các box sau đó.

## Đo sau khi chốt sửa

```powershell
.\.venv\Scripts\python.exe -X utf8 src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json --flags local/flags_sau_sua.csv
.\.venv\Scripts\python.exe -X utf8 scripts/summarize_flags.py data local/flags_sau_sua.csv --fixed ket-qua --out local/p2_flags_sau_sua.md
```

Giữ `ket-qua/flags.csv` là bản gốc để đối chiếu trước/sau. Chỉ chạy QC khi mọi bản sửa đã chốt; việc rút mẫu và đánh giá QC thuộc P4.

## Kiểm thử và nộp mã

```powershell
$env:PYTHONUTF8='1'
.\.venv\Scripts\python.exe -m pytest -q
git status --short
```

Phần P2 được bàn giao qua nhánh riêng và pull request vào main. P1 phụ trách các mốc tag khóa/nộp bài. Chưa tạo nhật ký mở box, phiếu lỗi hoặc báo cáo P3.
