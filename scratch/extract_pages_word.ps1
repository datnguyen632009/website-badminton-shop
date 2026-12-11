$ErrorActionPreference = "Stop"
$docPath = "D:\website badminton\docs\Báo Cáo\Báo Cáo JAVA1.docx"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docPath, $false, $true)
    $pageCount = $doc.ComputeStatistics(2) # wdStatisticPages
    Write-Output "Document opened. Page count: $pageCount"
    
    $doc.Bookmarks.ShowHidden = $true
    Write-Output "Total bookmarks in doc: $($doc.Bookmarks.Count)"

    # Extract bookmark pages
    $bmPages = @{}
    foreach ($bm in $doc.Bookmarks) {
        $name = $bm.Name
        if ($name.StartsWith("bm_") -or $name.StartsWith("_Toc_")) {
            $pg = $bm.Range.Information(3) # wdActiveEndPageNumber
            $bmPages[$name] = $pg
        }
    }
    Write-Output "Total managed bookmarks extracted: $($bmPages.Count)"
    
    # Save to bookmark_pages.json
    $jsonPath = "D:\website badminton\docs\Báo Cáo\bookmark_pages.json"
    $bmPages | ConvertTo-Json | Set-Content -Path $jsonPath -Encoding UTF8
    Write-Output "Saved updated bookmark_pages.json successfully."

    $doc.Close([ref]$false)
} catch {
    Write-Error $_
} finally {
    if ($word) {
        try { $word.Quit() } catch {}
    }
}
