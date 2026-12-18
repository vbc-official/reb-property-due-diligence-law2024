# Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-property-due-diligence-law2024` | **Giấy phép:** MIT

Thực hiện thẩm định toàn diện tình trạng pháp lý quyền sử dụng đất, quyền sở hữu nhà ở và điều kiện đưa bất động sản vào kinh doanh theo Luật Đất đai 2024 và Luật Kinh doanh bất động sản 2023 (hiệu lực 01/08/2024).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trước khi đặt cọc mua bán, nhận chuyển nhượng quyền sử dụng đất, nhà ở hoặc dự án bất động sản.
- Khi kiểm tra điều kiện mở bán nhà ở hình thành trong tương lai hoặc chuyển nhượng hợp đồng mua bán.
- Khi đánh giá tài sản bảo đảm bất động sản để thế chấp ngân hàng hoặc góp vốn đầu tư.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-property-due-diligence-law2024` để thực hiện: Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Đất đai số 31/2024/QH15 (hiệu lực 01/08/2024) và các Nghị định hướng dẫn thi hành (Nghị định 101/2024/NĐ-CP, Nghị định 102/2024/NĐ-CP).
- Luật Kinh doanh bất động sản số 29/2023/QH15 (hiệu lực 01/08/2024) và Luật Nhà ở số 27/2023/QH15.
- Bộ luật Dân sự 2015 và quy định về công chứng, đăng ký biến động đất đai, giao dịch bảo đảm.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Giấy chứng nhận (Sổ đỏ/Sổ hồng)** | Bản chụp rõ nét trang 1 đến trang 4, bao gồm trang bổ sung, số vào sổ, thông tin thửa đất, mục đích sử dụng và thời hạn sử dụng. |
| **Thông tin chủ sở hữu và nhân thân** | CCCD, đăng ký kết hôn hoặc xác nhận tình trạng hôn nhân, di chúc hoặc văn bản khai nhận thừa kế nếu có yếu tố đồng sở hữu. |
| **Hồ sơ quy hoạch và hiện trạng** | Trích lục bản đồ địa chính, thông tin quy hoạch sử dụng đất, lộ giới, chỉ giới xây dựng và hiện trạng công trình trên đất. |
| **Hồ sơ dự án (nếu mua từ chủ đầu tư)** | Chấp thuận chủ trương đầu tư, giấy phép xây dựng, văn bản đủ điều kiện bán nhà hình thành trong tương lai và bảo lãnh ngân hàng. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Giấy chứng nhận (Sổ đỏ/Sổ hồng)": "<Bản chụp rõ nét trang 1 đến trang 4, bao gồm tra>",
  "Thông tin chủ sở hữu và nhân thân": "<CCCD, đăng ký kết hôn hoặc xác nhận tình trạng h>",
  "Hồ sơ quy hoạch và hiện trạng": "<Trích lục bản đồ địa chính, thông tin quy hoạch >",
  "Hồ sơ dự án (nếu mua từ chủ đầu tư)": "<Chấp thuận chủ trương đầu tư, giấy phép xây dựng>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra tính xác thực và thông tin trên Giấy chứng nhận
  - Đối chiếu số phát hành, số vào sổ cấp GCN, mã vạch/QR và nội dung chỉnh lý biến động tại trang 3-4 (thế chấp, kê biên, hạn chế chuyển nhượng).
  - Xác định loại đất (đất ở, đất TMDV, đất nông nghiệp), nguồn gốc sử dụng (nhà nước giao có thu tiền hay thuê đất trả tiền hàng năm) và thời hạn còn lại.

### Bước 2: Xác minh chủ thể có quyền định đoạt tài sản
  - Kiểm tra tài sản chung vợ chồng, tài sản hộ gia đình (xác định tất cả thành viên có chung quyền sử dụng đất tại thời điểm cấp GCN) hoặc đồng sở hữu theo phần.
  - Nếu giao dịch qua ủy quyền, kiểm tra phạm vi ủy quyền, thời hạn còn hiệu lực và tính hợp pháp của hợp đồng ủy quyền có công chứng.

### Bước 3: Tra cứu quy hoạch, tranh chấp và tình trạng ngăn chặn
  - Kiểm tra thông tin quy hoạch phân khu, kế hoạch sử dụng đất hàng năm cấp huyện và hành lang bảo vệ an toàn công trình (điện, đê điều, giao thông).
  - Tra cứu tại Văn phòng đăng ký đất đai hoặc cổng thông tin công chứng về tình trạng thế chấp, kê biên thi hành án, tranh chấp hoặc quyết định thu hồi đất.

### Bước 4: Đánh giá điều kiện giao dịch đối với BĐS hình thành trong tương lai
  - Kiểm tra điều kiện theo Điều 24 Luật KDBĐS 2023: đã nghiệm thu phần móng (đối với chung cư), có văn bản thông báo đủ điều kiện bán của Sở Xây dựng.
  - Xác minh chứng thư bảo lãnh nghĩa vụ tài chính của chủ đầu tư hoặc văn bản từ chối bảo lãnh hợp lệ của người mua, và tiến độ thu tiền lần đầu không quá 30%.

### Bước 5: Tổng hợp báo cáo rủi ro và khuyến nghị điều kiện giao dịch
  - Phân loại rủi ro thành 3 mức (Đỏ - Ngừng giao dịch, Vàng - Cần bổ sung điều kiện giải chấp/công chứng, Xanh - Đủ điều kiện giao dịch).
  - Đề xuất các điều kiện tiên quyết (Conditions Precedent) đưa vào hợp đồng đặt cọc và lộ trình thanh toán an toàn.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 5 đủ theo Luật Đất đai 2024: Có GCN hợp pháp + Đất không tranh chấp + Không bị kê biên bảo đảm thi hành án + Trong thời hạn sử dụng + Không bị áp dụng biện pháp khẩn cấp tạm thời.
- Giới hạn thanh toán nhà ở hình thành trong tương lai (Luật KDBĐS 2023): Lần đầu <= 30% (đã gồm tiền cọc), tổng trước khi bàn giao <= 70% (hoặc <= 50% nếu bên bán là DN có vốn đầu tư nước ngoài), chưa có sổ <= 95%.
- Tiền đặt cọc mua nhà hình thành trong tương lai không được vượt quá 5% giá bán theo Điều 23 Luật KDBĐS 2023.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đặt cọc mua đất sổ chung hoặc đất hộ gia đình nhưng chỉ có một người đứng ra ký nhận cọc, dẫn đến vô hiệu do thiếu chữ ký đồng sở hữu.
- [!] Mua đất nông nghiệp hoặc đất thuê trả tiền hàng năm nhưng không kiểm tra điều kiện chuyển nhượng hoặc khả năng chuyển mục đích sử dụng đất.
- [!] Bỏ qua việc kiểm tra nợ tiền sử dụng đất ghi nợ trên trang 4 GCN hoặc nghĩa vụ tài chính chưa hoàn thành của chủ cũ.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo thẩm định pháp lý BĐS (Legal Due Diligence Report) phân mức độ rủi ro.
- [ ] Bảng kiểm hồ sơ gốc cần đối chiếu tại thời điểm công chứng.
- [ ] Danh mục điều kiện tiên quyết (CPs) bắt buộc trước khi giải ngân thanh toán.
- [ ] Phiếu xác minh thông tin quy hoạch, thế chấp và tình trạng tranh chấp.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-property-due-diligence-law2024.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-property-due-diligence-law2024` (Windows) hoặc `~/.gemini/config/plugins/reb-property-due-diligence-law2024` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-property-due-diligence-law2024/` vào `.agents/skills/reb-property-due-diligence-law2024` hoặc `.claude/skills/reb-property-due-diligence-law2024`.

### Cấu trúc tệp trong Repository
```text
reb-property-due-diligence-law2024/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-property-due-diligence-law2024/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
