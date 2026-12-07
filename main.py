from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd

app = FastAPI(title="XamarHealth AI Backend")

# Oggolow in Frontend-ka (index.html) uu la hadlo Backend-kan
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = "mogadishu_data.csv"

class NewCase(BaseModel):
    district: str
    cases: int
    symptoms: str

@app.get("/api/data")
def get_health_data():
    df = pd.read_csv(DATA_FILE)
    df = df.sort_values(by="cases", ascending=False)
    
    total_cases = int(df["cases"].sum())
    top_district = df.iloc[0]
    second_district = df.iloc[1]
    
    # AI Epidemiological Analysis Engine
    ai_report = (
        f"Falanqaynta AI-ga (XamarHealth Engine): Guud ahaan Gobolka Banaadir waxaa "
        f"diiwaangashan {total_cases} kiis oo xumad ah. Meelaha ugu halista badan (Hotspots) "
        f"waa {top_district['district']} ({top_district['cases']} kiis) iyo "
        f"{second_district['district']} ({second_district['cases']} kiis). "
        f"Calaamadaha ugu badan waa '{top_district['symptoms']}', taas oo xiriir la leh "
        f"isticmaalka biyaha '{top_district['water_source']}' iyo taranka kaneecada. "
        f"Talo Degdeg ah: In gurmad caafimaad loo diro {top_district['clinic']}."
    )
    
    return {
        "total_cases": total_cases,
        "hotspot": top_district["district"],
        "ai_insight": ai_report,
        "districts": df.to_dict(orient="records")
    }

@app.post("/api/add-case")
def add_new_case(entry: NewCase):
    df = pd.read_csv(DATA_FILE)
    if entry.district in df["district"].values:
        df.loc[df["district"] == entry.district, "cases"] += entry.cases
        if entry.symptoms.strip():
            df.loc[df["district"] == entry.district, "symptoms"] = entry.symptoms
        df.to_csv(DATA_FILE, index=False)
        return {"status": "success", "message": f"Xogta {entry.district} waa la cusboonaysiiyey"}
    return {"status": "error", "message": "Degmada lama helin"}
