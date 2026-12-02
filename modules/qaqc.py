from datetime import date

def inspect_checklist(activity, details):
    return f"""### CHECKLIST QA/QC – {activity}
**Thông tin đầu vào:** {details or "Chưa cung cấp"}

| STT | Nội dung cần kiểm tra | Phương pháp / hồ sơ đối chiếu | Kết quả | Ghi chú |
|---:|---|---|---|---|
| 1 | Đúng vị trí, trục, cao độ, kích thước theo bản vẽ được duyệt | Bản vẽ IFC/shop drawing mới nhất, đo đạc | ☐ Đạt ☐ Không đạt | |
| 2 | Vật liệu, chứng chỉ và phê duyệt vật liệu | MAR, CO/CQ, kết quả thí nghiệm | ☐ Đạt ☐ Không đạt | |
| 3 | Trình tự và điều kiện thi công | Method Statement, ITP | ☐ Đạt ☐ Không đạt | |
| 4 | Kích thước, hình học và dung sai | Bản vẽ/specification/tiêu chuẩn áp dụng | ☐ Đạt ☐ Không đạt | |
| 5 | An toàn, vệ sinh và điều kiện nghiệm thu | Quy trình dự án | ☐ Đạt ☐ Không đạt | |
| 6 | Hồ sơ nghiệm thu và ảnh hiện trường | WIR/MIR/checklist/test report | ☐ Đạt ☐ Không đạt | |

**Lưu ý:** Đây là checklist khung. Phải bổ sung tiêu chí và giới hạn chấp nhận từ bản vẽ, specification, ITP và tiêu chuẩn hiện hành của dự án trước khi sử dụng nghiệm thu.
"""

def analyze_ncr(defect, location, evidence):
    return f"""### PHÂN TÍCH NCR – BẢN NHÁP
- **Mô tả:** {defect}
- **Vị trí:** {location or "Chưa cung cấp"}
- **Bằng chứng:** {evidence or "Chưa cung cấp"}

#### 1. Thông tin cần xác minh
- Yêu cầu thiết kế/specification/tiêu chuẩn áp dụng và phiên bản.
- Kết quả đo/thí nghiệm, thiết bị đo và tình trạng hiệu chuẩn.
- Phạm vi, số lượng, mức độ ảnh hưởng và ảnh hiện trường.

#### 2. Phân tích nguyên nhân (5 Why – cần xác minh)
1. Hiện tượng không phù hợp cụ thể là gì?
2. Công đoạn nào phát sinh?
3. Yếu tố con người, vật liệu, thiết bị, phương pháp hay môi trường có liên quan?
4. Vì sao kiểm soát trước đó không phát hiện?
5. Lỗ hổng hệ thống nào cần loại bỏ?

#### 3. Hành động đề xuất
- **Containment:** Khoanh vùng, nhận diện và tạm dừng công việc liên quan nếu cần.
- **Correction:** Đề xuất sửa chữa/khắc phục sau khi được thiết kế và tư vấn giám sát chấp thuận khi cần.
- **Corrective action:** Loại bỏ nguyên nhân gốc, cập nhật biện pháp/ITP và đào tạo.
- **Verification:** Kiểm tra lại, lập bằng chứng và đóng NCR sau phê duyệt.

**Không tự kết luận chấp nhận hoặc chỉ định sửa chữa kết cấu khi chưa có đánh giá của người có thẩm quyền.**
"""

def build_report(project, period, achievements, issues, actions):
    return f"""# BÁO CÁO QA/QC
- **Dự án:** {project or "Chưa nhập"}
- **Kỳ báo cáo:** {period}
- **Ngày lập:** {date.today().isoformat()}

## 1. Công việc đã nghiệm thu / hoàn thành
{achievements or "Chưa cập nhật"}

## 2. Tồn tại, NCR và công việc chưa đạt
{issues or "Chưa cập nhật"}

## 3. Biện pháp và kế hoạch tiếp theo
{actions or "Chưa cập nhật"}

## 4. Xác nhận
- Người lập:
- QA/QC:
- Chỉ huy trưởng / người phê duyệt:
"""
