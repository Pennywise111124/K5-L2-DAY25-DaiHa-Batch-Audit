# TEAM · Day 25

- Mã nhóm: DaiHa
- Lớp: K5-L2

Mỗi người có một mã vai `P1` … `P4`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 04070 | Nguyễn Văn Đại | P1 | Hướng dẫn và nhắc giờ: kế hoạch, luật quyết định, nguyên nhân gốc, decision.md, diagnosis.json, slide, báo cáo nhóm, khóa và nộp bài |
| 03271 | Triệu Hoàng Hiếu | P2 | Script và máy chung: batch_checks.py, fix_lot.py, batch_report.json, script_note.md, batch_report_sau_sua.json |
| 03294 | Hà Huy Dũng | P3 | Nhật ký: audit_log.csv, fix_log.csv, ngân sách 40 lượt, báo cáo lỗi model, phiếu lỗi |
| 04048 | Đỗ Thị Huyền | P4 | T1 và QC: prelabel_report.md, rút mẫu và chấm qc.csv |

## Chia vòng

Nhóm 4 người.

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

## Máy giữ task CVAT

| Máy | Người | Task gốc |
| --- | --- | --- |
| M1 | P1 | lo1, lo2 |
| M2 (máy chung, đủ 6 lô trong `data/`) | P2 | lo3, lo4 |
| M3 | P3 | lo5 |
| M4 | P4 | lo6 |

## Vai trò

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 (`decision.md` do P1 viết từ kết quả QC) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P1 kiêm |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.