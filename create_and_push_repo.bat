@echo off
echo 🚀 Creating and Pushing AI Hedge Fund Repository to CCCBPL...
echo.

echo ✅ Step 1: Creating repository in CCCBPL organization...
gh repo create CCCBPL/ai-hedge-fund --public --description "Complete AI Hedge Fund System with 12 Investment Analysts and Modern Portfolio Theory"

echo.
echo ✅ Step 2: Adding all files...
git add .

echo.
echo ✅ Step 3: Committing changes...
git commit -m "Complete AI Hedge Fund System for CCCBPL Organization"

echo.
echo ✅ Step 4: Pushing to new repository...
git push cccbpl_repo Abdul_Haque

echo.
echo 🎉 Repository created and code pushed successfully!
echo https://github.com/CCCBPL/ai-hedge-fund
echo.
pause