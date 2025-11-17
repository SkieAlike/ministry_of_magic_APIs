from fastapi import FastAPI, HTTPException, Query
import pandas as pd


app = FastAPI(title = "Ministry of Magic – Central Registry",
              description = "Official registry of all witches, wizards, and magical creatures.",
              version = "1.0.0")

# Read Harry Potter Character CSV
df = pd.read_csv("Database of Ministry of Magic/magic_beings_registry.csv", sep=";")

# Remove Muggles
df = df[df['Blood status'] != 'Muggle']


# Replace NaN with None so JSON can handle it
df = df.where(pd.notnull(df), None)

# Available fields for dropdown selection
available_fields = df.columns.tolist()

@app.get("/", summary="Welcome Message")
def home():
    return {
        "Message": "Welcome to the Ministry of Magic Central Registry of Magical Beings."
    }

@app.get(
    "/registry",
    summary="Query the Ministry of Magic registry",
    description="Search for witches, wizards, or magical creatures by full name. Optional fields available."
)
def query_registry(
    name: str = Query(
        ...,
        description="Full registered name (e.g. 'Albus Percival Wulfric Brian Dumbledore')"
    ),
    field: str | None = Query(
        default=None,
        description="Choose one Ministry record field to retrieve",
        enum=available_fields
    )
):
    # Search by name
    record = df[df["Name"].str.lower() == name.lower()]

    if record.empty:
        raise HTTPException(
            status_code=404,
            detail="No record found for this individual in the Ministry archives."
        )

    record = record.iloc[0]

    # If no fields selected, return complete Ministry file
    if not field:
        return record.to_dict()

    return {"Name": record["Name"], field: record[field]}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)