param(
    [string]$Python = 'python'
)

$ErrorActionPreference = 'Stop'
$project = Split-Path -Parent $PSScriptRoot
$inputs = 'desktop_client.py', 'windows_apps.py', 'windows_tray.py', 'activity_adapters.py', 'adapter_state.py',
    'display_profile.py', 'profile_avatar.py',
    'celebrate_skill_installer.py', 'skills\celebrate\SKILL.md', 'skills\celebrate\scripts\send-celebrate.ps1',
    'claude_code_installer.py', 'adapters\claude-code\hook.cs', 'adapters\claude-code\logo.png',
    'assets\smoke-signal.ico', 'adapters\codex\adapter.py', 'adapters\codex\logo.png',
    'tools\build-desktop.ps1'
$toolchain = & $Python -c 'import platform, sys, PIL, PyInstaller; print(sys.executable, sys.version, platform.machine(), PyInstaller.__version__, PIL.__version__)'
if ($LASTEXITCODE -ne 0) { throw 'Python with Pillow and PyInstaller is required to build Smoke Signal.' }

function Get-BuildFingerprint([string]$Root) {
    $hashes = foreach ($inputPath in $inputs) {
        (Get-FileHash -LiteralPath (Join-Path $Root $inputPath)).Hash
    }
    "$toolchain|$($hashes -join '|')"
}

$cacheRoot = Join-Path ([IO.Path]::GetTempPath()) 'SmokeSignalDesktopBuild'
[IO.Directory]::CreateDirectory($cacheRoot) | Out-Null
$cacheRoot = (Resolve-Path -LiteralPath $cacheRoot).ProviderPath
$stamp = Join-Path $cacheRoot 'last-build.json'
$dist = Join-Path $project 'dist'
$exe = Join-Path $dist 'Smoke Signal.exe'
$buildId = [guid]::NewGuid().ToString('N')
$stage = Join-Path $cacheRoot "stage-$buildId"
$publish = Join-Path $dist "Smoke Signal.$buildId.new"
$backup = Join-Path $dist "Smoke Signal.$buildId.previous"
$buildLock = [IO.File]::Open((Join-Path $cacheRoot 'build.lock'), 'OpenOrCreate', 'ReadWrite', 'None')

try {
    $fingerprint = Get-BuildFingerprint $project
    if ((Test-Path -LiteralPath $stamp -PathType Leaf) -and (Test-Path -LiteralPath $exe -PathType Leaf)) {
        $previous = Get-Content -LiteralPath $stamp -Raw | ConvertFrom-Json -ErrorAction SilentlyContinue
        if ($previous.project -eq $project -and $previous.fingerprint -eq $fingerprint -and
            $previous.exeHash -eq (Get-FileHash -LiteralPath $exe).Hash) {
            Write-Output 'Smoke Signal desktop build is current. Skipped packaging.'
            return
        }
    }

    foreach ($inputPath in $inputs) {
        $stagedPath = Join-Path $stage $inputPath
        [IO.Directory]::CreateDirectory((Split-Path -Parent $stagedPath)) | Out-Null
        Copy-Item -LiteralPath (Join-Path $project $inputPath) -Destination $stagedPath
    }
    if ((Get-BuildFingerprint $stage) -ne $fingerprint) { throw 'Desktop inputs changed while staging.' }

    $icon = Join-Path $stage 'assets\smoke-signal.ico'
    $codexLogo = Join-Path $stage 'adapters\codex\logo.png'
    $celebrateSkill = Join-Path $stage 'skills\celebrate'
    $claudeCode = Join-Path $stage 'adapters\claude-code'
    & $Python -B (Join-Path $stage 'claude_code_installer.py') $claudeCode
    if ($LASTEXITCODE -ne 0) { throw 'The Claude Code hook could not be built.' }
    $output = Join-Path $stage 'output'
    & $Python -m PyInstaller --noconfirm --onefile --windowed --noupx --log-level WARN `
        --name 'Smoke Signal' --icon $icon --add-data "${icon}:assets" --add-data "${codexLogo}:adapters/codex" --add-data "${claudeCode}:adapters/claude-code" --add-data "${celebrateSkill}:skills/celebrate" `
        --specpath $stage --workpath (Join-Path $stage 'work') --distpath $output `
        (Join-Path $stage 'desktop_client.py')
    if ($LASTEXITCODE -ne 0) { throw 'Smoke Signal desktop build failed.' }

    $candidate = Join-Path $output 'Smoke Signal.exe'
    if ((Get-Item -LiteralPath $candidate).Length -eq 0) { throw 'The staged executable is empty.' }
    $exeHash = (Get-FileHash -LiteralPath $candidate).Hash
    [IO.Directory]::CreateDirectory($dist) | Out-Null
    Copy-Item -LiteralPath $candidate -Destination $publish
    if ((Get-BuildFingerprint $project) -ne $fingerprint) {
        throw 'Desktop inputs changed during packaging. The installed executable was kept.'
    }
    if (Test-Path -LiteralPath $exe -PathType Leaf) {
        [IO.File]::Replace($publish, $exe, $backup, $true)
    } else {
        [IO.File]::Move($publish, $exe)
    }
    if ((Get-FileHash -LiteralPath $exe).Hash -ne $exeHash) {
        throw "Installed executable hash mismatch. Previous build backup: $backup"
    }
    @{ project = $project; fingerprint = $fingerprint; exeHash = $exeHash } |
        ConvertTo-Json -Compress | Set-Content -LiteralPath $stamp -Encoding UTF8
    Remove-Item -LiteralPath $backup -Force -ErrorAction SilentlyContinue
    Write-Output "Built and verified $exe"
} finally {
    $buildLock.Dispose()
    Remove-Item -LiteralPath $publish -Force -ErrorAction SilentlyContinue
    if (Test-Path -LiteralPath $stage -PathType Container) {
        $resolvedStage = (Resolve-Path -LiteralPath $stage).ProviderPath
        if ((Split-Path -Parent $resolvedStage) -eq $cacheRoot -and (Split-Path -Leaf $resolvedStage) -eq "stage-$buildId") {
            Remove-Item -LiteralPath $resolvedStage -Recurse -Force
        }
    }
}
