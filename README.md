# 🇸🇴 XamarHealth AI — Full Stack GIS & AI Fever Surveillance System

**XamarHealth AI** is an end-to-end Full Stack AI and Geographic Information System (GIS) platform designed to track, visualize, and analyze fever and vector-borne illness outbreaks across the districts of Mogadishu (Banadir Region), Somalia.

## 🚀 Key Features
* **Interactive GIS Surveillance Map:** Dark-mode geospatial visualization powered by Leaflet.js mapping cases across Banadir districts (Dayniile, Hodan, Wadajir, Dharkenley, etc.) with dynamic severity indicators.
* **AI Epidemiological Insight Engine:** Automated Python backend analysis that identifies outbreak hotspots, correlates symptoms with water sources, and recommends targeted clinical interventions.
* **Real-Time Full Stack Data Pipeline:** FastAPI RESTful backend connected to a live frontend dashboard, allowing health workers to submit new case reports that dynamically update the CSV dataset, charts, and map.

## 🛠️ Tech Stack
* **Frontend:** HTML5, CSS3 (Dark UI), JavaScript (ES6+), Leaflet.js (GIS), Chart.js
* **Backend & AI Engine:** Python 3, FastAPI, Uvicorn, Pandas
* **Data Layer:** Structured Geospatial CSV Dataset (`mogadishu_data.csv`)

## ⚙️ How to Run Locally
1. **Start the Python FastAPI Backend:**
   ```bash
   pip install -r requirements.txt
   python3 -m uvicorn main:app --reload
   ```
2. **Launch the Frontend:**
   Open `index.html` using VS Code / Cursor **Live Server** (`http://127.0.0.1:5500`).

---
*Built as a Full Stack AI & GIS Engineering Portfolio Project.*
