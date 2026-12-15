
import os
from datetime import datetime

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

PLANTNET_API_KEY = os.getenv("PLANTNET_API_KEY")

app = FastAPI(
    title="PlantScan AI",
    description="AI Plant Identification and Agricultural Advisory System",
    version="2.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "https://plant-scan-ai-pearl.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Andhra Pradesh crop advisory knowledge base.
# Recommendations are general guidance and must be
# adapted to the local variety, soil test and crop stage.

CROP_DATA = {
    "wheat": {
        "crop_name": "Wheat",
        "crop_type": "Cereal crop",
        "growing_days": "110–150 days",
        "soil": [
            "Well-drained loamy soil",
            "Clay loam soil",
            "Soil with good organic matter"
        ],
        "fertilizers": [
            "Nitrogen: based on soil test and crop stage",
            "Phosphorus: based on soil test",
            "Potassium: where soil testing indicates a need",
            "Farmyard manure or compost"
        ],
        "pests": [
            {
                "name": "Aphids",
                "damage": "Suck plant sap and may cause yellowing.",
                "protection": "Monitor regularly and conserve natural predators.",
                "pesticide": "Use only a locally registered product labelled for wheat aphids."
            },
            {
                "name": "Termites",
                "damage": "Can damage roots and underground stems.",
                "protection": "Use well-decomposed organic manure and follow local crop protection guidance.",
                "pesticide": "Use only a locally registered, label-approved treatment."
            },
            {
                "name": "Armyworms",
                "damage": "Feed on leaves and can cause defoliation.",
                "protection": "Inspect fields regularly and remove heavily affected plant material where practical.",
                "pesticide": "Choose a locally registered product only after confirming the pest."
            }
        ],
        "seasons": {
            "suitable_months": [10, 11, 12],
            "best_season": "Rabi",
            "note": "Wheat is generally a cool-season crop. Suitability in Andhra Pradesh depends on local climate, irrigation and variety."
        }
    },

    "rice": {
        "crop_name": "Rice",
        "crop_type": "Cereal crop",
        "growing_days": "110–150 days, depending on variety",
        "soil": [
            "Clay loam",
            "Silty clay",
            "Soils that retain water"
        ],
        "fertilizers": [
            "Nitrogen based on soil test and split application",
            "Phosphorus based on soil test",
            "Potassium based on soil test",
            "Zinc only where deficiency is identified"
        ],
        "pests": [
            {
                "name": "Brown planthopper",
                "damage": "Sucks sap and can cause hopper burn.",
                "protection": "Avoid excessive nitrogen and monitor the crop.",
                "pesticide": "Use a registered rice-specific product only when the economic threshold is reached."
            },
            {
                "name": "Stem borer",
                "damage": "Causes dead hearts and white ears.",
                "protection": "Monitor egg masses and use integrated pest management.",
                "pesticide": "Use only a registered product labelled for rice stem borer."
            },
            {
                "name": "Leaf folder",
                "damage": "Folds leaves and feeds inside them.",
                "protection": "Monitor folded leaves and avoid unnecessary spraying.",
                "pesticide": "Choose a locally registered treatment after confirming infestation."
            }
        ],
        "seasons": {
            "suitable_months": [6, 7, 8, 11, 12],
            "best_season": "Kharif and Rabi, depending on irrigation and region",
            "note": "Rice planting schedules vary across Andhra Pradesh districts and irrigation systems."
        }
    },

    "maize": {
        "crop_name": "Maize",
        "crop_type": "Cereal crop",
        "growing_days": "90–120 days",
        "soil": [
            "Well-drained sandy loam",
            "Loamy soil",
            "Soil with good organic matter"
        ],
        "fertilizers": [
            "Nitrogen in split doses based on soil test",
            "Phosphorus based on soil test",
            "Potassium based on soil test",
            "Compost or farmyard manure"
        ],
        "pests": [
            {
                "name": "Fall armyworm",
                "damage": "Feeds on leaves and damages the growing point.",
                "protection": "Scout early, remove egg masses where possible and use integrated pest management.",
                "pesticide": "Use only a registered product specifically labelled for fall armyworm in maize."
            },
            {
                "name": "Stem borer",
                "damage": "Bores into stems and weakens plants.",
                "protection": "Remove crop residues and monitor plants.",
                "pesticide": "Use only a locally registered treatment."
            }
        ],
        "seasons": {
            "suitable_months": [6, 7, 8, 9, 10, 11],
            "best_season": "Kharif and selected Rabi windows",
            "note": "Planting depends on rainfall, irrigation and local temperature."
        }
    },

    "cotton": {
        "crop_name": "Cotton",
        "crop_type": "Fibre crop",
        "growing_days": "150–180 days",
        "soil": [
            "Deep black cotton soil",
            "Well-drained loamy soil",
            "Soils with good moisture retention"
        ],
        "fertilizers": [
            "Nitrogen based on soil test",
            "Phosphorus based on soil test",
            "Potassium based on soil test",
            "Organic manure"
        ],
        "pests": [
            {
                "name": "Whitefly",
                "damage": "Sucks sap and can transmit plant viruses.",
                "protection": "Use yellow sticky traps and conserve beneficial insects.",
                "pesticide": "Use only a registered cotton-specific product when necessary."
            },
            {
                "name": "Aphids",
                "damage": "Suck sap from leaves and tender shoots.",
                "protection": "Monitor crop and avoid excessive nitrogen.",
                "pesticide": "Use only a locally registered product."
            },
            {
                "name": "Pink bollworm",
                "damage": "Damages cotton bolls and reduces fibre quality.",
                "protection": "Use pheromone traps, timely crop termination and field monitoring.",
                "pesticide": "Follow current agricultural department recommendations."
            }
        ],
        "seasons": {
            "suitable_months": [6, 7, 8],
            "best_season": "Kharif",
            "note": "Cotton sowing is generally linked to monsoon onset and local soil moisture."
        }
    },

    "chilli": {
        "crop_name": "Chilli",
        "crop_type": "Spice crop",
        "growing_days": "150–210 days, depending on variety",
        "soil": [
            "Well-drained sandy loam",
            "Loamy soil",
            "Soil rich in organic matter"
        ],
        "fertilizers": [
            "Nitrogen according to crop stage and soil test",
            "Phosphorus according to soil test",
            "Potassium according to soil test",
            "Well-decomposed farmyard manure"
        ],
        "pests": [
            {
                "name": "Thrips",
                "damage": "Cause leaf curling and scarring.",
                "protection": "Use blue sticky traps and monitor new leaves.",
                "pesticide": "Use a registered chilli-specific product after confirming infestation."
            },
            {
                "name": "Mites",
                "damage": "Cause leaf curling, bronzing and stunted growth.",
                "protection": "Monitor leaf undersides and remove severely affected plants where appropriate.",
                "pesticide": "Use only a registered miticide labelled for chilli."
            },
            {
                "name": "Aphids",
                "damage": "Suck sap and may spread viruses.",
                "protection": "Control weeds and monitor plants regularly.",
                "pesticide": "Use only a locally registered product when necessary."
            }
        ],
        "seasons": {
            "suitable_months": [6, 7, 8, 9, 10],
            "best_season": "Depends on region and variety",
            "note": "Chilli planting schedules vary with nursery availability, irrigation and district climate."
        }
    }
}


def identify_crop(scientific_name, common_names):
    text = (
        (scientific_name or "") + " " +
        " ".join(common_names or [])
    ).lower()

    crop_keywords = {
        "wheat": ["triticum"],
        "rice": ["oryza sativa", "rice", "paddy"],
        "maize": ["zea mays", "maize", "corn"],
        "cotton": ["gossypium", "cotton"],
        "chilli": ["capsicum annuum", "chilli", "chili", "pepper"]
    }

    for crop, keywords in crop_keywords.items():
        if any(keyword in text for keyword in keywords):
            return crop

    return None


def get_season_advice(crop, district):
    if not crop:
        return {
            "suitable": "Unknown",
            "current_month": datetime.now().strftime("%B"),
            "best_season": "Not available",
            "message": "Crop not recognised in the advisory database."
        }

    month = datetime.now().month
    season_data = CROP_DATA[crop]["seasons"]

    suitable = month in season_data["suitable_months"]

    return {
        "suitable": "Generally suitable" if suitable else "Not in the usual sowing window",
        "current_month": datetime.now().strftime("%B"),
        "best_season": season_data["best_season"],
        "suitable_months": season_data["suitable_months"],
        "district": district,
        "message": season_data["note"],
        "warning": "This is a general seasonal indication, not a district-level weather forecast. Check local agricultural advisories before sowing."
    }


@app.get("/")
async def home():
    return {
        "message": "PlantScan AI backend is running!",
        "version": "2.0"
    }


@app.get("/api/districts")
async def get_districts():
    return {
        "state": "Andhra Pradesh",
        "districts": [
            "Alluri Sitharama Raju",
            "Anakapalli",
            "Ananthapuramu",
            "Annamayya",
            "Bapatla",
            "Chittoor",
            "Dr. B. R. Ambedkar Konaseema",
            "East Godavari",
            "Eluru",
            "Guntur",
            "Kakinada",
            "Krishna",
            "Kurnool",
            "Nandyal",
            "NTR",
            "Palnadu",
            "Parvathipuram Manyam",
            "Prakasam",
            "Sri Potti Sriramulu Nellore",
            "Sri Sathya Sai",
            "Srikakulam",
            "Tirupati",
            "Visakhapatnam",
            "Vizianagaram",
            "West Godavari",
            "YSR Kadapa"
        ]
    }


@app.post("/api/identify")
async def identify_plant(
    image: UploadFile = File(...),
    district: str = Form("Guntur"),
    organ: str = Form("auto")
):
    if not PLANTNET_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="PlantNet API key is missing. Check your .env file."
        )

    allowed_types = ["image/jpeg", "image/png"]

    if image.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Please upload a JPG or PNG image."
        )

    image_bytes = await image.read()

    if not image_bytes:
        raise HTTPException(status_code=400, detail="Uploaded image is empty.")

    if len(image_bytes) > 10 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Image must be under 10 MB.")

    valid_organs = ["auto", "leaf", "flower", "fruit", "bark"]

    if organ not in valid_organs:
        raise HTTPException(status_code=400, detail="Invalid plant organ.")

    params = {
        "api-key": PLANTNET_API_KEY,
        "lang": "en",
        "nb-results": 5
    }

    data = {}

    if organ != "auto":
        data["organs"] = organ

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                "https://my-api.plantnet.org/v2/identify/all",
                params=params,
                files={
                    "images": (
                        image.filename or "plant.jpg",
                        image_bytes,
                        image.content_type
                    )
                },
                data=data
            )

        if response.status_code == 404:
            raise HTTPException(
                status_code=404,
                detail="Plant could not be identified. Try another clear photo."
            )

        if response.status_code == 429:
            raise HTTPException(
                status_code=429,
                detail="PlantNet request limit reached. Try again later."
            )

        if response.status_code in [401, 403]:
            raise HTTPException(
                status_code=401,
                detail="PlantNet API key is invalid or not authorised."
            )

        if response.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail="Plant identification service returned an error."
            )

        plant_data = response.json()

        predictions = []

        for item in plant_data.get("results", []):
            species = item.get("species", {})

            scientific_name = species.get("scientificNameWithoutAuthor", "Unknown")
            common_names = species.get("commonNames", [])
            family = species.get("family", {}).get("scientificName", "Unknown")

            predictions.append({
                "scientific_name": scientific_name,
                "common_names": common_names,
                "family": family,
                "confidence": round(item.get("score", 0) * 100, 2)
            })

        best_match = predictions[0] if predictions else None

        crop_key = identify_crop(
            best_match["scientific_name"],
            best_match["common_names"]
        ) if best_match else None

        advisory = CROP_DATA.get(crop_key) if crop_key else None

        season = get_season_advice(crop_key, district)

        return {
            "success": True,
            "best_match": best_match,
            "predictions": predictions,
            "crop_key": crop_key,
            "crop_advisory": advisory,
            "season_advice": season,
            "district": district,
            "message": (
                "Plant identification completed."
                if best_match else
                "No reliable plant identification was found. Try a clearer photo."
            )
        }

    except HTTPException:
        raise

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="PlantNet took too long to respond. Please try again."
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Unable to connect to PlantNet. Check your internet connection."
        )
