param(
    [switch]$Install,
    [switch]$NoTest
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

Push-Location $PSScriptRoot
try {
    $venvPython = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
    $createdVenv = $false

    if (-not (Test-Path $venvPython)) {
        py -m venv .venv
        if ($LASTEXITCODE -ne 0) {
            throw "Failed to create virtual environment (exit code $LASTEXITCODE)."
        }
        $createdVenv = $true
    }

    $needsInstall = $Install -or $createdVenv
    if (-not $needsInstall) {
        $prevPref = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        & $venvPython -c 'import fontTools, uharfbuzz' 2>$null
        $probeExit = $LASTEXITCODE
        $ErrorActionPreference = $prevPref
        if ($probeExit -ne 0) {
            $needsInstall = $true
        }
    }

    if ($needsInstall) {
        & $venvPython -m pip install -r requirements.txt
        if ($LASTEXITCODE -ne 0) {
            throw "Failed to install dependencies (exit code $LASTEXITCODE)."
        }
    }

    & $venvPython build.py
    if ($LASTEXITCODE -ne 0) {
        throw "Build failed (exit code $LASTEXITCODE)."
    }

    if (-not $NoTest) {
        & $venvPython test.py
        if ($LASTEXITCODE -ne 0) {
            throw "Tests failed (exit code $LASTEXITCODE)."
        }
    }
}
finally {
    Pop-Location
}
