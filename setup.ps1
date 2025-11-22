# Simple setup script for Personal Finance Tracker
# Creates a data folder and initializes balance file if missing

$dataDir = Join-Path -Path (Get-Location) -ChildPath "data"
if (-not (Test-Path $dataDir)) {
    New-Item -Path $dataDir -ItemType Directory | Out-Null
    Write-Host "Created folder: $dataDir"
} else {
    Write-Host "Folder already exists: $dataDir"
}

$balanceFile = Join-Path -Path (Get-Location) -ChildPath "balance.txt"
if (-not (Test-Path $balanceFile)) {
    "0.00" | Out-File -FilePath $balanceFile -Encoding utf8
    Write-Host "Initialized balance file: $balanceFile"
} else {
    Write-Host "Balance file already present: $balanceFile"
}

Write-Host "Setup complete. Run the tracker with: python .\expenses-tracker.py"
