#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="326"
SKILL_SLUG="reb-property-due-diligence-law2024"
REPO_URL="https://github.com/vbc-official/reb-property-due-diligence-law2024.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Giấy chứng nhận (Sổ đỏ/Sổ hồng)" "Bản chụp rõ nét trang 1 đến trang 4, bao gồm trang bổ sung, số vào sổ, thông tin thửa đất, mục đích sử dụng và thời hạn sử dụng."
  printf '  - %s: %s\n' "Thông tin chủ sở hữu và nhân thân" "CCCD, đăng ký kết hôn hoặc xác nhận tình trạng hôn nhân, di chúc hoặc văn bản khai nhận thừa kế nếu có yếu tố đồng sở hữu."
  printf '  - %s: %s\n' "Hồ sơ quy hoạch và hiện trạng" "Trích lục bản đồ địa chính, thông tin quy hoạch sử dụng đất, lộ giới, chỉ giới xây dựng và hiện trạng công trình trên đất."
  printf '  - %s: %s\n' "Hồ sơ dự án (nếu mua từ chủ đầu tư)" "Chấp thuận chủ trương đầu tư, giấy phép xây dựng, văn bản đủ điều kiện bán nhà hình thành trong tương lai và bảo lãnh ngân hàng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Báo cáo thẩm định pháp lý BĐS (Legal Due Diligence Report) phân mức độ rủi ro."
  printf '%s\n' "2. [ ] Bảng kiểm hồ sơ gốc cần đối chiếu tại thời điểm công chứng."
  printf '%s\n' "3. [ ] Danh mục điều kiện tiên quyết (CPs) bắt buộc trước khi giải ngân thanh toán."
  printf '%s\n' "4. [ ] Phiếu xác minh thông tin quy hoạch, thế chấp và tình trạng tranh chấp."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
