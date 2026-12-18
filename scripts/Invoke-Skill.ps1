<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-property-due-diligence-law2024.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-property-due-diligence-law2024'
)

$ErrorActionPreference = 'Stop'
$SkillId = '326'
$SkillSlug = 'reb-property-due-diligence-law2024'
$RepoUrl = 'https://github.com/vbc-official/reb-property-due-diligence-law2024.git'

$RequiredInputs = @(
    @{ Field = 'Giấy chứng nhận (Sổ đỏ/Sổ hồng)'; Detail = 'Bản chụp rõ nét trang 1 đến trang 4, bao gồm trang bổ sung, số vào sổ, thông tin thửa đất, mục đích sử dụng và thời hạn sử dụng.' },
    @{ Field = 'Thông tin chủ sở hữu và nhân thân'; Detail = 'CCCD, đăng ký kết hôn hoặc xác nhận tình trạng hôn nhân, di chúc hoặc văn bản khai nhận thừa kế nếu có yếu tố đồng sở hữu.' },
    @{ Field = 'Hồ sơ quy hoạch và hiện trạng'; Detail = 'Trích lục bản đồ địa chính, thông tin quy hoạch sử dụng đất, lộ giới, chỉ giới xây dựng và hiện trạng công trình trên đất.' },
    @{ Field = 'Hồ sơ dự án (nếu mua từ chủ đầu tư)'; Detail = 'Chấp thuận chủ trương đầu tư, giấy phép xây dựng, văn bản đủ điều kiện bán nhà hình thành trong tương lai và bảo lãnh ngân hàng.' }
)
$Checklist = @(
    'Báo cáo thẩm định pháp lý BĐS (Legal Due Diligence Report) phân mức độ rủi ro.',
    'Bảng kiểm hồ sơ gốc cần đối chiếu tại thời điểm công chứng.',
    'Danh mục điều kiện tiên quyết (CPs) bắt buộc trước khi giải ngân thanh toán.',
    'Phiếu xác minh thông tin quy hoạch, thế chấp và tình trạng tranh chấp.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thẩm định pháp lý bất động sản theo Luật Đất đai và KDBĐS 2024'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
