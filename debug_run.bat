@echo off
echo ========================================
echo    LEAFLENS DEBUG RUN
echo ========================================
echo.

echo [1] Checking Flutter doctor...
flutter doctor

echo.
echo [2] Checking connected devices...
flutter devices

echo.
echo [3] Checking ADB devices...
adb devices

echo.
echo [4] Cleaning project...
flutter clean

echo.
echo [5] Getting dependencies...
flutter pub get

echo.
echo [6] Running app with verbose output...
flutter run --verbose

pause
