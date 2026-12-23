# Cai skill-ngon-ngu-human-tu-nhien cho Claude Code tren Windows.
# Tac gia: Steve Nguyen - https://github.com/ciphile/skill-ngon-ngu-human-tu-nhien
#
# Cach dung (PowerShell):
#   irm https://raw.githubusercontent.com/ciphile/skill-ngon-ngu-human-tu-nhien/main/install.ps1 | iex
# Hoac, khi da tai repo ve may:
#   powershell -ExecutionPolicy Bypass -File install.ps1
#
# Tuy chon (dat truoc khi chay):
#   $env:SKILL_DEST = "D:\du-an\.claude\skills"   # cai vao thu muc khac thay vi ~/.claude/skills
#
# Script chi lam 3 viec: tai repo tu GitHub (neu can), cat ban cu vao Temp, chep thu muc skill.

$ErrorActionPreference = 'Stop'
$Repo   = 'ciphile/skill-ngon-ngu-human-tu-nhien'
$Branch = 'main'
$Name   = 'skill-ngon-ngu-human-tu-nhien'

$SkillsRoot = if ($env:SKILL_DEST) { $env:SKILL_DEST } else { Join-Path $HOME '.claude\skills' }
$Dest = Join-Path $SkillsRoot $Name

# 1. Tim thu muc skill: uu tien ban nam canh script, neu khong co thi tai tu GitHub.
$Src = $null
$Tmp = $null
if ($PSScriptRoot) {
    $local = Join-Path $PSScriptRoot "skills\$Name"
    if (Test-Path (Join-Path $local 'SKILL.md')) { $Src = $local }
}
if (-not $Src) {
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $Tmp = Join-Path ([IO.Path]::GetTempPath()) ("$Name-" + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $Tmp | Out-Null
    $zip = Join-Path $Tmp 'repo.zip'
    Write-Host "Dang tai $Repo tu GitHub..."
    Invoke-WebRequest -Uri "https://github.com/$Repo/archive/refs/heads/$Branch.zip" -OutFile $zip -UseBasicParsing
    Expand-Archive -Path $zip -DestinationPath $Tmp -Force
    $Src = Get-ChildItem -Path $Tmp -Directory |
        ForEach-Object { Join-Path $_.FullName "skills\$Name" } |
        Where-Object { Test-Path (Join-Path $_ 'SKILL.md') } |
        Select-Object -First 1
    if (-not $Src) { throw "Khong tim thay skills\$Name\SKILL.md trong ban tai ve." }
}

# 2. Ban cu (neu co) duoc cat vao Temp, khong de lai trong thu muc skills de Claude khong thay 2 ban.
if (Test-Path $Dest) {
    $backup = Join-Path ([IO.Path]::GetTempPath()) ("$Name-ban-cu-" + (Get-Date -Format 'yyyyMMdd-HHmmss'))
    Move-Item -Path $Dest -Destination $backup
    Write-Host "Da cat ban cu vao: $backup"
}

# 3. Chep skill.
New-Item -ItemType Directory -Path $Dest -Force | Out-Null
Copy-Item -Path (Join-Path $Src '*') -Destination $Dest -Recurse -Force
if ($Tmp) { Remove-Item -Path $Tmp -Recurse -Force -ErrorAction SilentlyContinue }

Write-Host ""
Write-Host "Xong! Skill da nam o: $Dest" -ForegroundColor Green
Write-Host "Mo lai Claude Code (hoac mo cua so moi) roi thu: /$Name"
