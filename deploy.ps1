Write-Host "========================================" -ForegroundColor Cyan
Write-Host "    Mental Health Assistant Deployer" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Step 1: Setting up Git repository..." -ForegroundColor Yellow
Write-Host ""

$githubUsername = Read-Host "Please enter your GitHub username"
$repoName = Read-Host "Please enter your repository name"

Write-Host ""
Write-Host "Setting up Git repository..." -ForegroundColor Green

# Initialize git repository
git init
git add .
git commit -m "Initial commit: Mental Health Assistant"
git branch -M main
git remote add origin "https://github.com/$githubUsername/$repoName.git"
git push -u origin main

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "    Git Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Go to https://vercel.com" -ForegroundColor White
Write-Host "2. Sign up/login and click 'New Project'" -ForegroundColor White
Write-Host "3. Import your GitHub repository: $repoName" -ForegroundColor White
Write-Host "4. Add environment variable: GEMINI_API_KEY" -ForegroundColor White
Write-Host "5. Deploy!" -ForegroundColor White
Write-Host ""
Write-Host "Your app will be live at: https://$repoName.vercel.app" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to continue..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
