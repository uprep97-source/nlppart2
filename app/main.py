from fastapi import FastAPI
from app.recipe_engine import RecipeEngine


app = FastAPI(title="Smart Recipe Generator AI")

engine = RecipeEngine("dataset/IndianFoodDatasetCSV.csv")



@app.post("/generate_recipes")
def generate_recipes(vegetables: list[str]):
    return {
        "detected_vegetables": vegetables,
        "top_3_recipes": engine.get_best_recipes(vegetables)
    }
