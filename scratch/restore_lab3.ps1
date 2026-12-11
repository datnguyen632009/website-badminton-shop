$sh = New-Object -ComObject Shell.Application
$rb = $sh.NameSpace(0x0a)
foreach ($item in $rb.Items()) {
    Write-Output "Item: $($item.Name) -> $($item.Path)"
    if ($item.Name -eq "lab3" -or $item.Name -eq "LAB3") {
        $dest = $sh.NameSpace("D:\website badminton\AISOF309")
        $dest.MoveHere($item)
        Write-Output "Moved $($item.Name) to AISOF309"
    }
}
