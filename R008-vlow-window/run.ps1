param($v,$tags=@("case","rest","eigen"))
$a=$PSScriptRoot
foreach($tag in $tags){
$exe='bin/batch.exe'
if($tag -eq 'eigen'){
$exe='bin/ebatch.exe'
go build "-overlay=.tmp/overlay.json" -buildvcs=true -o "bin/e$v.exe" ./cmd/backtest
if(!(Test-Path $exe)){go build "-overlay=.tmp/overlay.json" -o $exe ./tools/research/batch}
}
& $exe -plan "$a/$v-$tag.json" -out "output/batches/$v-$tag" -jobs 3
if($LASTEXITCODE){break}
}

