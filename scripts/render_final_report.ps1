$ErrorActionPreference = 'Stop'
$reportDir = Join-Path $PSScriptRoot '..\docs\submission\final'
$documentPath = [IO.Path]::GetFullPath((Join-Path $reportDir 'FINAL_PROJECT_REPORT.docx'))
$pdfPath = [IO.Path]::GetFullPath((Join-Path $reportDir 'FINAL_PROJECT_REPORT.pdf'))
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $document = $word.Documents.Open($documentPath, $false, $true)
    $document.Repaginate()
    $document.ExportAsFixedFormat($pdfPath, 17)
    Write-Output ('Rendered PDF pages=' + $document.ComputeStatistics(2))
    $document.Close($false)
} finally {
    $word.Quit()
}
