@echo off
echo ========================================
echo    LEAFLENS AI PLANT DOCTOR
echo ========================================
echo.

echo [1/3] Cleaning Flutter project...
flutter clean

echo.
echo [2/3] Getting Flutter dependencies...
flutter pub get

echo.
echo [3/3] Starting Flutter app...
echo App will launch on your connected device
echo.

flutter run --no-enable-impeller

pause
