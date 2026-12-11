$docPath = "D:\website badminton\docs\Báo Cáo\Báo Cáo JAVA1.docx"
$outPath = "D:\website badminton\docs\Báo Cáo\bookmark_pages.json"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open($docPath, [ref]$true)
    $res = @{}
    foreach ($bm in $doc.Bookmarks) {
        $name = $bm.Name
        if ($name.StartsWith("_Toc_") -or $name.StartsWith("bm_")) {
            $pg = $bm.Range.Information(3) # wdActiveEndPageNumber
            $res[$name] = $pg
        }
    }
    
    $json = $res | ConvertTo-Json -Compress
    [System.IO.File]::WriteAllText($outPath, $json, [System.Text.Encoding]::UTF8)
    Write-Host "Exported $($res.Count) bookmarks to $outPath"
    
    $doc.Close([ref]$false)
    $word.Quit()
} catch {
    Write-Host "Caught:" $_.Exception.Message
    try { $word.Quit() } catch {}
}
