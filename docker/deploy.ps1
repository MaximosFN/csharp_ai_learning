Write-Host "C# Pro - Deployment Script" -ForegroundColor Green
Write-Host "==========================" -ForegroundColor Green

# Check Docker
if (!(Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host "Docker is not installed. Please install Docker Desktop first." -ForegroundColor Red
    exit 1
}

# Build and start
Write-Host "`nBuilding and starting services..." -ForegroundColor Yellow
docker-compose -f docker/docker-compose.yml up --build -d

if ($?) {
    Write-Host "`nC# Pro is running!" -ForegroundColor Green
    Write-Host "Frontend: http://localhost:80" -ForegroundColor Cyan
    Write-Host "Backend API: http://localhost:8000/api" -ForegroundColor Cyan
    Write-Host "Admin Panel: http://localhost:8000/admin" -ForegroundColor Cyan
    
    Write-Host "`nView logs with:" -ForegroundColor Yellow
    Write-Host "docker-compose -f docker/docker-compose.yml logs -f" -ForegroundColor Gray
    
    Write-Host "`nStop with:" -ForegroundColor Yellow
    Write-Host "docker-compose -f docker/docker-compose.yml down" -ForegroundColor Gray
} else {
    Write-Host "Deployment failed. Check logs for details." -ForegroundColor Red
}
