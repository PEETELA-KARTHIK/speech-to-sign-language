# 🤟 Speech to Sign Language Converter

A web application that converts live audio speech into Indian Sign Language (ISL) animations in real-time. Supports multi-language input with automatic translation to English before generating sign language output.

![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-NLP-blue?style=for-the-badge)

---

## 📋 Problem Statement

Over **63 million people** in India are deaf or hard of hearing (Census 2011). Communication between hearing and deaf individuals remains a significant barrier due to the scarcity of ISL interpreters. Real-time sign language interpretation services are expensive, unavailable in most regions, and do not scale.

## 💡 Solution Overview

This application bridges the communication gap by:

1. **Capturing speech** via the browser's Web Speech API
2. **Processing the text** using NLP (tokenization, POS tagging, lemmatization)
3. **Detecting language** and auto-translating non-English input to English
4. **Rendering 3D sign language animations** created in Blender for each word/letter

The result is an accessible, browser-based tool that converts spoken language into sign language animation instantly.

## ✨ Features

- 🎤 **Live Speech Recognition** — Real-time audio capture via Web Speech API
- 🌐 **Multi-Language Support** — Auto-detects and translates 100+ languages to English
- 📝 **Manual Text Input** — Type text directly for conversion
- 🧠 **NLP Pipeline** — Tokenization, POS tagging, stopword removal, lemmatization (NLTK)
- 🎬 **3D Animated Output** — Blender-created character performing ISL gestures
- 🔡 **Fingerspelling Fallback** — Unknown words are spelled out letter-by-letter
- 🔐 **User Authentication** — Sign up and login system via Django auth
- 📱 **Responsive Design** — Works on desktop and mobile browsers

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3.7+, Django |
| **Speech Recognition** | JavaScript Web Speech API |
| **NLP Processing** | NLTK (tokenizer, POS tagger, lemmatizer, stopwords) |
| **Translation** | googletrans (Google Translate API) |
| **Language Detection** | langdetect |
| **3D Animations** | Blender 3D (pre-rendered .mp4 files) |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Database** | SQLite (Django default) |

## 🏗️ System Architecture

```
┌──────────────────┐     ┌──────────────────────────────┐
│   Browser Mic    │────▶│  Web Speech API (JS)          │
└──────────────────┘     └──────────┬───────────────────┘
                                    │ text
                                    ▼
                         ┌──────────────────────────────┐
                         │   Django Backend (views.py)   │
                         │                              │
                         │  1. Language Detection        │
                         │  2. Auto-Translation (→ EN)   │
                         │  3. NLTK Tokenization         │
                         │  4. POS Tagging               │
                         │  5. Stopword Removal          │
                         │  6. Lemmatization              │
                         │  7. Word → Animation Mapping   │
                         └──────────┬───────────────────┘
                                    │ [word list]
                                    ▼
                         ┌──────────────────────────────┐
                         │  Animation Renderer           │
                         │  (Blender 3D .mp4 files)      │
                         └──────────────────────────────┘
```

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- A browser that supports Web Speech API (Chrome recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/speech-to-sign-language.git
cd speech-to-sign-language
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download NLTK Data

```python
python -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger'); nltk.download('stopwords'); nltk.download('wordnet')"
```

### Step 5: Run Migrations & Start Server

```bash
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in Chrome.

## 📖 Usage

1. **Sign Up** — Create an account to access the converter
2. **Click the Mic** — Start speaking into your microphone
3. **Watch the Animation** — ISL animations play for each recognized word
4. **Type Text** — Alternatively, type text manually and submit
5. **Multi-Language** — Speak in any language; it auto-translates to English first

## 📁 Folder Structure

```
speech-to-sign-language/
├── A2SL/                       # Django app (core logic)
│   ├── views.py                # NLP pipeline & animation routing
│   ├── urls.py                 # URL patterns
│   ├── settings.py             # Django configuration
│   └── trans.py                # Translation utilities
├── assets/                     # 3D animation files (.mp4)
│   ├── a.mp4, b.mp4, ...      # Individual letter animations
│   └── hello.mp4, ...         # Word-level animations
├── templates/                  # HTML templates
│   ├── home.html               # Landing page
│   ├── animation.html          # Main converter interface
│   ├── login.html              # Login page
│   └── signup.html             # Registration page
├── manage.py                   # Django management script
├── setup.py                    # Project setup
├── requirements.txt            # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## 🎬 Demo

📺 **Project Demo Video**: [Watch on YouTube](https://youtu.be/YiHhD0QGrno)

## 🔮 Future Improvements

- [ ] Add support for **American Sign Language (ASL)** alongside ISL
- [ ] Replace pre-rendered videos with **real-time 3D rendering** (Three.js)
- [ ] Implement **reverse translation** — sign language → text via hand gesture recognition
- [ ] Add **continuous speech mode** (streaming recognition)
- [ ] Deploy as a **Progressive Web App (PWA)** for offline use
- [ ] Support **regional Indian languages** (Hindi, Telugu, Tamil) without translation
- [ ] Add **user-submitted word animations** to expand the dictionary

## 👤 Author

**Karthik** — AI/ML Enthusiast & Full-Stack Developer

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
