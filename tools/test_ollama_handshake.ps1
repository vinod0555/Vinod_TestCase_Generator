
$url = "http://localhost:11434/api/tags"
try {
    $response = Invoke-RestMethod -Uri $url -Method Get
    Write-Host "STATUS: 200 OK"
    Write-Host "Available Models:"
    $response.models | ForEach-Object { Write-Host " - $($_.name)" }
} catch {
    Write-Host "Error connecting to Ollama: $_"
    Write-Host "Make sure Ollama is running on port 11434"
}
