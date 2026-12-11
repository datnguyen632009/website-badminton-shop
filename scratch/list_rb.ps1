$sh = New-Object -ComObject Shell.Application
$rb = $sh.NameSpace(0x0a)
foreach ($item in $rb.Items()) {
    Write-Output "$($item.Name) | $($item.Path)"
}
