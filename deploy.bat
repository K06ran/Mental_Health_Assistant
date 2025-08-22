@echo off
echo ========================================
echo    Mental Health Assistant Deployer
echo ========================================
echo.

echo Step 1: Setting up Git repository...
echo.

echo Please enter your GitHub username:
set /p GITHUB_USERNAME=

echo Please enter your repository name:
set /p REPO_NAME=

echo.
echo Setting up Git repository...
git init
git add .
git commit -m "Initial commit: Mental Health Assistant"
git branch -M main
git remote add origin https://github.com/%GITHUB_USERNAME%/%REPO_NAME%.git
git push -u origin main

echo.
echo ========================================
echo    Git Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Go to https://vercel.com
echo 2. Sign up/login and click "New Project"
echo 3. Import your GitHub repository: %REPO_NAME%
echo 4. Add environment variable: GEMINI_API_KEY
echo 5. Deploy!
echo.
echo Your app will be live at: https://%REPO_NAME%.vercel.app
echo.
pause
