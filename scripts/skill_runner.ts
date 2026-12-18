import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
