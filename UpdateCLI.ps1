$ErrorActionPreference = 'Stop'
if (Get-Command npm.cmd -ErrorAction SilentlyContinue) {
    $packages = @('wrangler','@earendil-works/pi-coding-agent','firebase-tools')
    $installed = (npm.cmd list --global --depth=0 --json | ConvertFrom-Json).dependencies
    foreach ($pkg in $packages) {
        $target = (npm.cmd view $pkg version).Trim()
        if ($installed.$pkg.version -eq $target) { Write-Output "$pkg $target already current"; continue }
        if ($installed.$pkg.version -and ([version]$installed.$pkg.version -gt [version]$target)) {continue}
        npm.cmd install --global "$pkg@$target"
        if ($LASTEXITCODE) {throw "npm could not update $pkg"}
    }
} else {Write-Warning 'Node.js with npm is required for Wrangler, Pi and Firebase.'}
if (Get-Command winget.exe -ErrorAction SilentlyContinue) {
    if (Get-Command gh.exe -ErrorAction SilentlyContinue) {
        winget.exe upgrade --id GitHub.cli --exact
    } else {winget.exe install --id GitHub.cli --exact}
} else {Write-Warning 'GitHub CLI update requires winget.'}
if (Get-Command py.exe -ErrorAction SilentlyContinue) {
    py.exe -3 -m pip install --upgrade google-colab-cli
} elseif (Get-Command python.exe -ErrorAction SilentlyContinue) {
    python.exe -m pip install --upgrade google-colab-cli
} else { Write-Warning 'Python is required for the Colab CLI.' }
