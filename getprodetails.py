from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rapidfuzz import process, fuzz
import pandas as pd
import os

#init fastapi app
app = FastAPI(title="Product Search API")

#config
DATA_DIR = r"C:\Users\visl2441\workspace\fastapi_assignment\master"
MASTER_FILE = os.path.join(DATA_DIR, "master_items.xlsx")

print(f"Master data directory: {DATA_DIR}")
print(f"Master file path: {MASTER_FILE}")

#load excel file
if not os.path.exists(MASTER_FILE):
    print("Master Excel file not found!")
    raise FileNotFoundError("Master Excel file not found")

master_df = pd.read_excel(MASTER_FILE)
print(f"Total records loaded: {len(master_df)}")
print("Sample data:")
print(master_df.head(3))

#lowercasing for easy/fast retrieval
master_df["desc_norm"] = master_df["description"].str.lower()

#request model
class SearchRequest(BaseModel):
    query: str

#search api endpoint
@app.post("/search")

#takes valid request body
def search_product(request: SearchRequest):
    print("\nNew search request received")
    print(f"Original query: {request.query}")

    query = request.query.lower()
    print(f"Normalized query: {query}")

    #compares query against all descriptions(desc_norm)
    match = process.extractOne(
        query,
        master_df["desc_norm"].tolist(),
        scorer=fuzz.ratio
    )
    print(f"match result: {match}")

    #error handling
    if not match:
        raise HTTPException(status_code=404, detail="No match found")

    matched_text, score, index = match
    print(f"Best matched text: {matched_text}")
    print(f"Match score: {score}")
    print(f"Matched index: {index}")

    if score < 50:
        raise HTTPException(status_code=404, detail="No close match found")

    row = master_df.iloc[index]
    print("Index",index)
    print("Final matched item:")
    print(f"Item Code: {row['item_code']}")
    print(f"Description: {row['description']}")

    #final response
    return {
        "item_code": row["item_code"],
        "matched_description": row["description"],
        "score": score
    }

# The API loads master data once into memory,
#  normalizes descriptions, 
# and uses fuzzy matching to find the closest product match. 
# FastAPI handles validation, documentation,
#  and error handling automatically.
#  RapidFuzz provides fast and accurate string similarity scoring,
#  and a confidence threshold ensures reliable results.