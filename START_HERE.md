# 🌱 LEAFLENS AI PLANT DOCTOR - QUICK START GUIDE

## 🚀 TO RUN THE APP TODAY:

### Option 1: FASTEST (Just run the app)
1. **Double-click** `run_app.bat` 
2. **Wait** for Flutter to build
3. **App launches** on your connected Android device!

### Option 2: MANUAL (Terminal commands)
```bash
flutter clean
flutter pub get
flutter run --no-enable-impeller
```

---

## 🖥️ TO RUN THE BACKEND SERVER:

### Option 1: Windows
1. **Double-click** `backend/run_backend.bat`
2. **Server starts** on http://localhost:5000

### Option 2: Manual
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### 📦 (Optional) PlantVillage Dataset

If you want the PlantVillage dataset locally for experiments/training:

1. Add Kaggle credentials (`kaggle.json`) to `%USERPROFILE%/.kaggle/` (Windows) or `~/.kaggle/`.
2. Install deps: `pip install -r backend/requirements.txt`
3. Run: `python scripts/download_plantvillage.py`
4. Data goes to `assets/datasets/plantvillage/` (git-ignored).

---

## 📋 REQUIREMENTS:
- ✅ **Flutter** installed
- ✅ **Android device** connected (or emulator running)
- ✅ **Python** (for backend) - optional
- ✅ **USB Debugging** enabled on device

---

## 🔧 FEATURES READY:
- ✅ **Sign In/Sign Up** with SQLite storage
- ✅ **Main Dashboard** with 4 options
- ✅ **Plant Scanner** (AI ready for your models)
- ✅ **Chatbot** for plant questions
- ✅ **Multi-language** (English, Hindi, Marathi)
- ✅ **Settings** page
- ✅ **Backend API** for AI processing

---

## 🤖 AI MODELS:
Your uploaded models are in `assets/models/`:
- `efficientnet_b0_best.pth`
- `resnet18_best.pth` 
- `hybrid_model.pt`
- `alexnet_best.pth`

The app will work with **mock predictions** until models are fully integrated.

---

## 🆘 TROUBLESHOOTING:
1. **Device not detected?** → Enable USB Debugging
2. **Build fails?** → Run `flutter doctor` to check setup
3. **Models not working?** → Backend handles AI processing
4. **App crashes?** → Check `flutter logs`

---

## 🎯 NEXT STEPS:
1. **Test the app** - scan leaves, try chatbot
2. **Backend integration** - connect models to Flask server
3. **Customize** - add your specific plant data
4. **Deploy** - prepare for production

**🚀 YOUR APP IS READY TO RUN TODAY!**
