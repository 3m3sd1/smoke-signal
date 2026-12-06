$ErrorActionPreference = 'Stop'

function Stop-Celebrate([string]$Message) {
    [Console]::Error.WriteLine($Message)
    exit 1
}

try {
    $settingsPath = Join-Path (Split-Path -Parent $PSScriptRoot) 'settings.json'
    $settings = [System.IO.File]::ReadAllText($settingsPath, [System.Text.Encoding]::UTF8) |
        ConvertFrom-Json
    $tokenFile = $settings.token_file
    $port = $settings.adapter_port
    if ($tokenFile -isnot [string] -or
        [System.IO.Path]::GetPathRoot($tokenFile).Length -lt 3 -or
        ($port -isnot [int] -and $port -isnot [long]) -or $port -lt 1 -or $port -gt 65535) {
        throw 'Invalid Celebrate settings.'
    }
} catch {
    Stop-Celebrate 'Celebrate settings are missing or invalid. Reinstall the skill from the Smoke Signal app.'
}

try {
    $token = [System.IO.File]::ReadAllText($tokenFile, [System.Text.Encoding]::UTF8).Trim()
    if ($token -cnotmatch '\A[A-Za-z0-9._~+/-]+=*\z') {
        throw 'Invalid adapter token.'
    }
} catch {
    Stop-Celebrate 'The Smoke Signal adapter token file is missing, unreadable, or invalid. Check the app and reinstall Celebrate.'
}

$handler = $client = $request = $response = $null
try {
    Add-Type -AssemblyName System.Net.Http
    $handler = [System.Net.Http.HttpClientHandler]::new()
    $handler.UseProxy = $false
    $handler.AllowAutoRedirect = $false
    $client = [System.Net.Http.HttpClient]::new($handler, $false)
    $client.Timeout = [TimeSpan]::FromSeconds(5)

    $payload = @{
        version = 1
        source = 'smoke-signal-skill'
        event_id = [Guid]::NewGuid().ToString('D')
        kind = 'celebrate'
        occurred_at = [DateTime]::UtcNow.ToString('o', [System.Globalization.CultureInfo]::InvariantCulture)
    } | ConvertTo-Json -Compress
    $uri = [uri]('http://127.0.0.1:{0}/events' -f $port)
    $request = [System.Net.Http.HttpRequestMessage]::new([System.Net.Http.HttpMethod]::Post, $uri)
    $request.Headers.Authorization = [System.Net.Http.Headers.AuthenticationHeaderValue]::new('Bearer', $token)
    $request.Content = [System.Net.Http.StringContent]::new($payload, [System.Text.Encoding]::UTF8, 'application/json')
    $response = $client.SendAsync($request, [System.Net.Http.HttpCompletionOption]::ResponseHeadersRead).
        GetAwaiter().GetResult()
    $status = [int]$response.StatusCode
} catch {
    Stop-Celebrate 'Could not reach the local Smoke Signal adapter. Open the Smoke Signal app and connect it.'
} finally {
    if ($null -ne $response) { $response.Dispose() }
    if ($null -ne $request) { $request.Dispose() }
    if ($null -ne $client) { $client.Dispose() }
    if ($null -ne $handler) { $handler.Dispose() }
}

switch ($status) {
    202 { Write-Output 'Smoke Signal accepted the celebration.' }
    401 { Stop-Celebrate 'Smoke Signal rejected the adapter token. Reinstall Celebrate from the app that is currently running.' }
    403 { Stop-Celebrate 'Smoke Signal rejected the adapter token. Reinstall Celebrate from the app that is currently running.' }
    503 { Stop-Celebrate 'The local Smoke Signal adapter is busy. Request a new celebration when it is available.' }
    default { Stop-Celebrate "Smoke Signal could not accept the celebration (HTTP $status). Check the running app and the Celebrate installation." }
}
