$ErrorActionPreference = "Stop"
$docPath = "D:\website badminton\docs\Báo Cáo\Báo Cáo JAVA1.docx"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open($docPath, $false, $true)
    $doc.Bookmarks.ShowHidden = $true
    Write-Output "Total bookmarks (including hidden): $($doc.Bookmarks.Count)"
    $tocCount = 0
    foreach ($bm in $doc.Bookmarks) {
        if ($bm.Name.StartsWith("_Toc") -or $bm.Name.StartsWith("bm_")) {
            $tocCount++
        }
    }
    Write-Output "Matching TOC/bm bookmarks: $tocCount"
    $doc.Close([ref]$false)
} catch {
    Write-Error $_
} finally {
    $word.Quit()
}
