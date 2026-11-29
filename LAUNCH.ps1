<#
    Pharma Labs launcher.
    Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
    Research and teaching use only. Not a medical device.
#>
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$tools = Get-ChildItem -Path (Join-Path $root 'dist') -Filter *.exe -Recurse |
         Sort-Object Name | Select-Object -ExpandProperty FullName

if (-not $tools) {
    Write-Host "No executables found. Run: python build_exes.py" -ForegroundColor Red
    exit 1
}

Write-Host "Pharma Labs - 20 analytical applications" -ForegroundColor Cyan
Write-Host "S M Nazmuz Sakib <sakibpedia@gmail.com> - (c) 2026`n"
for ($i = 0; $i -lt $tools.Count; $i++) {
    Write-Host ("{0,2}. {1}" -f ($i + 1), (Split-Path $tools[$i] -Leaf))
}
$choice = Read-Host "Select a tool number (or Q to quit)"
if ($choice -match '^\d+$' -and [int]$choice -ge 1 -and [int]$choice -le $tools.Count) {
    $exe = $tools[[int]$choice - 1]
    Write-Host "Launching $exe with --help. Pass your own arguments directly to the exe for other commands."
    & $exe --help
} else {
    Write-Host "Bye."
}
