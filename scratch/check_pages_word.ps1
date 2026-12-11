$ErrorActionPreference = "Stop"
$docxPath = "d:\website badminton\docs\LAB4\Lab4.docx"

try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = [Microsoft.Office.Interop.Word.WdAlertLevel]::wdAlertsNone

    $doc = $word.Documents.Open($docxPath, $false, $true)
    $pageCount = $doc.ComputeStatistics([Microsoft.Office.Interop.Word.WdStatistic]::wdStatisticPages)
    $wordCount = $doc.ComputeStatistics([Microsoft.Office.Interop.Word.WdStatistic]::wdStatisticWords)

    Write-Host "LAB 4 - TỔNG SỐ TRANG: $pageCount"
    Write-Host "LAB 4 - TỔNG SỐ TỪ: $wordCount"

    # Duyệt kiểm tra từng trang
    for ($i = 1; $i -le $pageCount; $i++) {
        $pageRange = $doc.GoTo([Microsoft.Office.Interop.Word.WdGoToItem]::wdGoToPage, [Microsoft.Office.Interop.Word.WdGoToDirection]::wdGoToAbsolute, $i)
        $endRange = $pageRange.GoToNext([Microsoft.Office.Interop.Word.WdGoToItem]::wdGoToPage)
        if ($endRange.Start -gt $pageRange.Start) {
            $range = $doc.Range($pageRange.Start, $endRange.Start)
        } else {
            $range = $doc.Range($pageRange.Start, $doc.Content.End)
        }
        $wordsOnPage = $range.ComputeStatistics([Microsoft.Office.Interop.Word.WdStatistic]::wdStatisticWords)
        Write-Host "  -> Trang $i : $wordsOnPage từ"
    }

    $doc.Close($false)
    $word.Quit()
} catch {
    Write-Host "Lỗi kiểm tra Word COM: $_"
    if ($word) {
        try { $word.Quit() } catch {}
    }
}
