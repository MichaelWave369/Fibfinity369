$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try { python -m fibfinity369.observatory @args; exit $LASTEXITCODE } finally { Pop-Location }
