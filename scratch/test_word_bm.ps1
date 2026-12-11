$ErrorActionPreference = "Stop"
$docPath = "D:\website badminton\docs\Báo Cáo\Báo Cáo JAVA1.docx"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    Write-Output "Opening $docPath"
    $doc = $word.Documents.Open($docPath, $false, $true)
    Write-Output "Opened: $($doc.Name)"
    Write-Output "Bookmark bm_sec_1 exists: $($doc.Bookmarks.Exists('bm_sec_1'))"
    if ($doc.Bookmarks.Exists('bm_sec_1')) {
        $bm = $doc.Bookmarks.Item('bm_sec_1')
        Write-Output "bm_sec_1 text: '$($bm.Range.Text)' page: $($bm.Range.Information(3))"
    }
    $doc.Close([ref]$false)
} catch {
    Write-Error $_
} finally {
    $word.Quit()
}
