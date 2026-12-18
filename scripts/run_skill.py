#!/usr/bin/env python3
"""Python runner and input validator for reb-property-due-diligence-law2024."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "326",
  "slug": "reb-property-due-diligence-law2024",
  "title": "Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024",
  "description": "Thực hiện thẩm định toàn diện tình trạng pháp lý quyền sử dụng đất, quyền sở hữu nhà ở và điều kiện đưa bất động sản vào kinh doanh theo Luật Đất đai 2024 và Luật Kinh doanh bất động sản 2023 (hiệu lực 01/08/2024).",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Giấy chứng nhận (Sổ đỏ/Sổ hồng)",
      "detail": "Bản chụp rõ nét trang 1 đến trang 4, bao gồm trang bổ sung, số vào sổ, thông tin thửa đất, mục đích sử dụng và thời hạn sử dụng."
    },
    {
      "field": "Thông tin chủ sở hữu và nhân thân",
      "detail": "CCCD, đăng ký kết hôn hoặc xác nhận tình trạng hôn nhân, di chúc hoặc văn bản khai nhận thừa kế nếu có yếu tố đồng sở hữu."
    },
    {
      "field": "Hồ sơ quy hoạch và hiện trạng",
      "detail": "Trích lục bản đồ địa chính, thông tin quy hoạch sử dụng đất, lộ giới, chỉ giới xây dựng và hiện trạng công trình trên đất."
    },
    {
      "field": "Hồ sơ dự án (nếu mua từ chủ đầu tư)",
      "detail": "Chấp thuận chủ trương đầu tư, giấy phép xây dựng, văn bản đủ điều kiện bán nhà hình thành trong tương lai và bảo lãnh ngân hàng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra tính xác thực và thông tin trên Giấy chứng nhận",
      "actions": [
        "Đối chiếu số phát hành, số vào sổ cấp GCN, mã vạch/QR và nội dung chỉnh lý biến động tại trang 3-4 (thế chấp, kê biên, hạn chế chuyển nhượng).",
        "Xác định loại đất (đất ở, đất TMDV, đất nông nghiệp), nguồn gốc sử dụng (nhà nước giao có thu tiền hay thuê đất trả tiền hàng năm) và thời hạn còn lại."
      ]
    },
    {
      "stepTitle": "Xác minh chủ thể có quyền định đoạt tài sản",
      "actions": [
        "Kiểm tra tài sản chung vợ chồng, tài sản hộ gia đình (xác định tất cả thành viên có chung quyền sử dụng đất tại thời điểm cấp GCN) hoặc đồng sở hữu theo phần.",
        "Nếu giao dịch qua ủy quyền, kiểm tra phạm vi ủy quyền, thời hạn còn hiệu lực và tính hợp pháp của hợp đồng ủy quyền có công chứng."
      ]
    },
    {
      "stepTitle": "Tra cứu quy hoạch, tranh chấp và tình trạng ngăn chặn",
      "actions": [
        "Kiểm tra thông tin quy hoạch phân khu, kế hoạch sử dụng đất hàng năm cấp huyện và hành lang bảo vệ an toàn công trình (điện, đê điều, giao thông).",
        "Tra cứu tại Văn phòng đăng ký đất đai hoặc cổng thông tin công chứng về tình trạng thế chấp, kê biên thi hành án, tranh chấp hoặc quyết định thu hồi đất."
      ]
    },
    {
      "stepTitle": "Đánh giá điều kiện giao dịch đối với BĐS hình thành trong tương lai",
      "actions": [
        "Kiểm tra điều kiện theo Điều 24 Luật KDBĐS 2023: đã nghiệm thu phần móng (đối với chung cư), có văn bản thông báo đủ điều kiện bán của Sở Xây dựng.",
        "Xác minh chứng thư bảo lãnh nghĩa vụ tài chính của chủ đầu tư hoặc văn bản từ chối bảo lãnh hợp lệ của người mua, và tiến độ thu tiền lần đầu không quá 30%."
      ]
    },
    {
      "stepTitle": "Tổng hợp báo cáo rủi ro và khuyến nghị điều kiện giao dịch",
      "actions": [
        "Phân loại rủi ro thành 3 mức (Đỏ - Ngừng giao dịch, Vàng - Cần bổ sung điều kiện giải chấp/công chứng, Xanh - Đủ điều kiện giao dịch).",
        "Đề xuất các điều kiện tiên quyết (Conditions Precedent) đưa vào hợp đồng đặt cọc và lộ trình thanh toán an toàn."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc 5 đủ theo Luật Đất đai 2024: Có GCN hợp pháp + Đất không tranh chấp + Không bị kê biên bảo đảm thi hành án + Trong thời hạn sử dụng + Không bị áp dụng biện pháp khẩn cấp tạm thời.",
    "Giới hạn thanh toán nhà ở hình thành trong tương lai (Luật KDBĐS 2023): Lần đầu <= 30% (đã gồm tiền cọc), tổng trước khi bàn giao <= 70% (hoặc <= 50% nếu bên bán là DN có vốn đầu tư nước ngoài), chưa có sổ <= 95%.",
    "Tiền đặt cọc mua nhà hình thành trong tương lai không được vượt quá 5% giá bán theo Điều 23 Luật KDBĐS 2023."
  ],
  "pitfalls": [
    "Đặt cọc mua đất sổ chung hoặc đất hộ gia đình nhưng chỉ có một người đứng ra ký nhận cọc, dẫn đến vô hiệu do thiếu chữ ký đồng sở hữu.",
    "Mua đất nông nghiệp hoặc đất thuê trả tiền hàng năm nhưng không kiểm tra điều kiện chuyển nhượng hoặc khả năng chuyển mục đích sử dụng đất.",
    "Bỏ qua việc kiểm tra nợ tiền sử dụng đất ghi nợ trên trang 4 GCN hoặc nghĩa vụ tài chính chưa hoàn thành của chủ cũ."
  ],
  "checklist": [
    "Báo cáo thẩm định pháp lý BĐS (Legal Due Diligence Report) phân mức độ rủi ro.",
    "Bảng kiểm hồ sơ gốc cần đối chiếu tại thời điểm công chứng.",
    "Danh mục điều kiện tiên quyết (CPs) bắt buộc trước khi giải ngân thanh toán.",
    "Phiếu xác minh thông tin quy hoạch, thế chấp và tình trạng tranh chấp."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
