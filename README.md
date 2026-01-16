# Leaflens - AI Plant Doctor 🌱

An AI-powered Flutter application for plant disease detection and care assistance with **ChatGPT integration** for intelligent plant care advice.

## ✨ Features

### 🤖 AI-Powered Disease Detection
- **Upload plant images** for instant disease diagnosis using hybrid AI models
- **Real-time analysis** with confidence scores and detailed treatment recommendations
- **Multiple AI architectures** (AlexNet, EfficientNet-B0, ResNet-18, Hybrid model)

### 💬 Intelligent Chatbot with ChatGPT
- **ChatGPT integration** for natural, contextual conversations about plant care
- **Context-aware responses** based on detected diseases and user questions
- **Fallback to local knowledge base** when API unavailable
- **Plant-specific advice** for watering, sunlight, fertilizing, and pest control

### 🌿 Plant Database & Care
- **Medicinal plants encyclopedia** with detailed care instructions
- **Personalized plant care reminders** for watering, fertilizing, and pruning
- **Comprehensive growing guides** and treatment recommendations

### 🎨 Modern UI/UX
- **Custom color scheme** using your brand colors (#166e44, #43d991, etc.)
- **Responsive design** for all screen sizes and devices
- **Intuitive navigation** with bottom tab bar and smooth animations
- **Beautiful plant cards** and disease result displays

### 🔒 Privacy & Security
- **Local processing** for disease detection (on-device AI)
- **Optional ChatGPT integration** (requires API key)
- **SQLite database** for secure local storage
- **Multi-language support** (English, Hindi, Marathi)

## Technology Stack

- **Framework**: Flutter (3.10.0+)
- **Database**: SQLite for local data storage
- **State Management**: Provider for reactive state management
- **AI/ML**:
  - **Local Models**: PyTorch/TensorFlow Lite for on-device disease detection
  - **ChatGPT**: OpenAI API for intelligent conversational responses
- **HTTP Client**: Dio for API communication
- **Localization**: Flutter Intl (English, Hindi, Marathi)
- **Image Processing**: Image Picker, Camera plugins
- **Storage**: Shared Preferences for settings

## Project Structure

```
lib/
├── main.dart                 # App entry point
├── models/                   # Data models
│   ├── user_model.dart
│   └── plant_disease_model.dart
├── providers/                # State management
│   ├── auth_provider.dart
│   ├── language_provider.dart
│   └── plant_provider.dart
├── screens/                  # UI screens
│   ├── signin_screen.dart
│   ├── signup_screen.dart
│   ├── main_screen.dart
│   ├── home_screen.dart
│   ├── scanner_screen.dart
│   ├── chatbot_screen.dart
│   └── settings_screen.dart
├── services/                 # Business logic
│   └── plant_ai_service.dart
├── utils/                    # Utilities
│   ├── app_localizations.dart
│   └── database_helper.dart
└── widgets/                  # Reusable widgets
    ├── medicinal_plant_card.dart
    ├── reminder_card.dart
    ├── disease_result_card.dart
    └── chat_message.dart

assets/
├── data/
│   ├── localization/         # Language files
│   │   ├── en.json
│   │   ├── hi.json
│   │   └── mr.json
│   ├── disease_info.json     # Disease information database
│   └── chatbot_responses.json # Chatbot response database
├── images/                   # App images
├── models/                   # AI model files (placeholder)
└── icons/                    # App icons
```

## Setup Instructions

### Prerequisites

- Flutter SDK (>=3.0.0)
- Dart SDK
- Android Studio / VS Code
- Android/iOS device or emulator

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd leaflens
   ```

2. **Install dependencies**
   ```bash
   flutter pub get
   ```

3. **Create asset directories**
   ```bash
   mkdir -p assets/images
   mkdir -p assets/models
   mkdir -p assets/icons
   ```

4. **Add placeholder images** (optional)
   - Add medicinal plant images to `assets/images/`
   - Add app icons to `assets/icons/`

5. **Run the app**
   ```bash
   flutter run
   ```

### PlantVillage Dataset (Optional, for training/evaluation)

1. Install Kaggle CLI dependency:
   ```bash
   pip install -r backend/requirements.txt
   ```
2. Place your Kaggle API token at `%USERPROFILE%/.kaggle/kaggle.json` (Windows) or `~/.kaggle/kaggle.json` (Linux/macOS). Create one at `https://www.kaggle.com/settings/account`.
3. Download the dataset:
   ```bash
   python scripts/download_plantvillage.py
   ```
4. The dataset will be extracted to `assets/datasets/plantvillage/` and is git-ignored.

## AI Model Integration

The app is designed to work with a hybrid model combining EfficientNet B0 and ResNet 18 for plant disease detection. Currently, it uses mock data for demonstration.

### To integrate real AI models:

1. **Train your models** on the Plant Village Dataset with 38 disease classes
2. **Convert models** to TensorFlow Lite format
3. **Place model files** in `assets/models/`
4. **Update** `plant_ai_service.dart` to load and use the actual models
5. **Configure** model input/output processing

### Model Requirements:
- Input: 224x224 RGB images
- Output: 38 disease classes with confidence scores
- Format: TensorFlow Lite (.tflite)

## Database Schema

### Users Table
- id (INTEGER PRIMARY KEY)
- username (TEXT UNIQUE)
- email (TEXT UNIQUE)
- password (TEXT)
- created_at (TEXT)

### Plant Reminders Table
- id (INTEGER PRIMARY KEY)
- user_id (INTEGER FOREIGN KEY)
- plant_name (TEXT)
- reminder_type (TEXT)
- reminder_time (TEXT)
- is_active (INTEGER)
- created_at (TEXT)

### Scan History Table
- id (INTEGER PRIMARY KEY)
- user_id (INTEGER FOREIGN KEY)
- plant_name (TEXT)
- disease_name (TEXT)
- confidence (REAL)
- image_path (TEXT)
- scan_date (TEXT)

## Localization

The app supports three languages:
- English (en)
- Hindi (hi)
- Marathi (mr)

Language files are located in `assets/data/localization/`. To add a new language:

1. Create a new JSON file (e.g., `es.json` for Spanish)
2. Add translations for all keys
3. Update `app_localizations.dart` to include the new locale
4. Add the language to `language_provider.dart`

## Disease Information

Disease information is stored in `assets/data/disease_info.json` with the following structure:

```json
{
  "Disease_Name": {
    "description": "Disease description",
    "symptoms": ["symptom1", "symptom2"],
    "treatment": ["treatment1", "treatment2"],
    "prevention": ["prevention1", "prevention2"],
    "careInfo": {
      "watering": "Watering instructions",
      "sunlight": "Sunlight requirements",
      "temperature": "Temperature requirements",
      "humidity": "Humidity requirements",
      "safetyMeasures": ["safety1", "safety2"]
    }
  }
}
```

## Chatbot Responses

Chatbot responses are configured in `assets/data/chatbot_responses.json`:

```json
{
  "general": {
    "keyword": ["response1", "response2"]
  },
  "disease_specific": {
    "Disease_Name": ["response1", "response2"]
  },
  "plant_specific": {
    "Plant_Name": ["response1", "response2"]
  }
}
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Plant Village Dataset for disease classification
- Flutter team for the excellent framework
- TensorFlow team for ML capabilities
- Contributors and testers

## Future Enhancements

- [ ] Real AI model integration
- [ ] Push notifications for reminders
- [ ] Plant care calendar
- [ ] Community features
- [ ] Offline mode support
- [ ] Advanced image preprocessing
- [ ] More plant species support
- [ ] Weather integration
- [ ] Plant growth tracking
- [ ] Expert consultation features
