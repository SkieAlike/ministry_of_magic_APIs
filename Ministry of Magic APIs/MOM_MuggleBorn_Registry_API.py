from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
import csv
from pathlib import Path
from datetime import date

app = FastAPI(
            title="Ministry of Magic - Muggle Born Registry",
            description="""
                        Welcome to the official Ministry of Magic Muggle Born Registry!  
                        This API allows Ministry workers to register all muggle-born children and monitor the moment they reveal their magical powers.  
                        Keep all records safe and up-to-date to ensure proper guidance and integration into the wizarding world.
                        """,
            version="1.0.0")

# CSV file path
CSV_FILE = Path(r"Database of Ministry of Magic\muggle_born_registry.csv")

# Ensure CSV file exists with headers
if not CSV_FILE.exists():
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "name", "surname", "age", "date_of_birth", "mother_name", "father_name",
            "place_of_birth", "place_of_residence", "date_revealed_powers",
            "age_revealed_powers", "power_type"
        ])

# Pydantic model with field descriptions
class MuggleBorn(BaseModel):
    name: str = Field(..., description="First name of the muggle-born child")
    surname: str = Field(..., description="Last name of the child")
    age: int = Field(..., description="Current age of the child in years")
    date_of_birth: date = Field(..., description="Birth date of the child")
    mother_name: str = Field(..., description="Full name of the mother")
    father_name: str = Field(..., description="Full name of the father")
    place_of_birth: str = Field(..., description="City or town where the child was born")
    place_of_residence: str = Field(..., description="Current residence of the child")
    date_revealed_powers: date = Field(..., description="Date when the child first revealed magical powers")
    age_revealed_powers: int = Field(..., description="Age when magical powers were revealed")
    power_type: str = Field(..., description="Type of magical power revealed")

@app.post("/register/", summary="Register a new muggle-born child", description="Add a muggle-born child to the Ministry's registry. All fields are required.")
def register_muggle_born(child: MuggleBorn):
    """Register a new muggle-born child in the Ministry of Magic registry."""
    try:
        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                child.name, child.surname, child.age, child.date_of_birth,
                child.mother_name, child.father_name, child.place_of_birth,
                child.place_of_residence, child.date_revealed_powers,
                child.age_revealed_powers, child.power_type
            ])
        return {"message": f"{child.name} {child.surname} has been registered successfully!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/registry/", summary="View all registered muggle-born children", description="Retrieve the full registry of muggle-born children currently monitored by the Ministry of Magic.")
def get_registry():
    """Get the complete registry of muggle-born children."""
    try:
        with open(CSV_FILE, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)
        return {"registry": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)