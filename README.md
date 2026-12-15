# 🌱 PlantScan AI – AI-Powered Plant Identification & Agricultural Advisory System

**PlantScan AI** is an AI-powered web application that identifies plants from uploaded images and provides useful agricultural information, crop recommendations, and seasonal advisory based on the identified plant and selected district.

🚀 **Live Website:** https://plant-scan-ai-pearl.vercel.app/

---

## 🌐 Live Demo

Try PlantScan AI here:

👉 https://plant-scan-ai-pearl.vercel.app/

Upload a plant image, select your district, and get plant identification results with agricultural advisory.

## ✨ Features

- 🌿 **AI Plant Identification** – Identify plants using uploaded images.
- 📸 **Image Upload** – Upload plant photographs for analysis.
- 🎯 **Confidence Score** – View the confidence percentage of identification results.
- 🔍 **Multiple Predictions** – Displays alternative possible plant matches.
- 🌾 **Crop Advisory** – Provides crop-related agricultural recommendations.
- 📍 **District-Based Advisory** – Select a district for relevant agricultural guidance.
- 🌦️ **Seasonal Recommendations** – Provides seasonal crop advice.
- ⚡ **Fast API Integration** – Connects the React frontend with a FastAPI backend.

## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- JavaScript
- CSS
- Lucide React Icons

### Backend
- Python
- FastAPI
- Uvicorn
- HTTPX

### AI & Plant Identification
- PlantNet API

### Deployment
- **Frontend:** Vercel
- **Backend:** Render
- **Version Control:** Git & GitHub

## 🏗️ Project Architecture

```text
PlantScan-AI/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   └── frontend/
│       ├── src/
│       │   ├── App.jsx
│       │   └── index.css
│       ├── package.json
│       └── index.html
│
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/koushikreddy2461/PlantScan-AI.git
```

```bash
cd PlantScan-AI
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

**Mac/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory:

```env
PLANTNET_API_KEY=your_plantnet_api_key
```

Replace the placeholder with your own PlantNet API key. Never upload your actual API key to GitHub.

### 4. Run the Backend

```bash
uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Frontend Setup

Open a new terminal and navigate to:

```bash
cd frontend/frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the local URL displayed in your terminal.

## 🔗 API Endpoint

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/identify` | Identifies a plant from an uploaded image |
| GET | `/` | Backend health/status endpoint |

The plant identification endpoint accepts an image along with district and plant-organ information.

## 🔄 How It Works

1. User opens the PlantScan AI website.
2. User uploads a plant image.
3. The frontend sends the image to the FastAPI backend.
4. The backend communicates with the PlantNet API.
5. The API returns possible plant matches and confidence scores.
6. The application displays the best match and alternative predictions.
7. Agricultural and seasonal advisory information is presented to the user.

## 🎯 Project Objective

The main objective of PlantScan AI is to make plant identification easier and provide accessible agricultural information through an interactive AI-powered web application.

It aims to help users understand plant species and access useful crop-related guidance.

## 👨‍💻 Developer

**Koushik Reddy**

B.Tech – Computer Science and Engineering

VIT-AP University

## 🔗 Project Links

- 🌐 **Live Website:** https://plant-scan-ai-pearl.vercel.app/
- 💻 **GitHub Repository:** https://github.com/koushikreddy2461/PlantScan-AI
- ⚙️ **Backend API:** https://plantscan-ai.onrender.com
- 📖 **API Documentation:** https://plantscan-ai.onrender.com/docs

---

⭐ If you find this project interesting, consider giving the repository a star!

**PlantScan AI – Identify Plants. Discover Nature. Empower Agriculture.** 🌱
