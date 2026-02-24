# 👨‍🍳 CulinaBot-Recipe Generator AI Agent  
*A Structured Culinary AI built using Google ADK + Gemini on Vertex AI*

---

## 📌 Project Overview

The **Recipe Generator AI Agent** is a structured, schema-driven culinary assistant built using:

- **Google Agent Development Kit (ADK)**
- **Gemini 2.5 Flash**
- **Vertex AI**
- **Pydantic Output Validation**

This agent generates **complete, professionally structured recipes** including:

- Appetizing recipe names  
- Cuisine classification  
- Difficulty level  
- Prep & cook times  
- Servings  
- Structured ingredient lists  
- Step-by-step instructions  
- Chef tips  
- Dietary information  

The output is validated using a strict **Pydantic schema**, ensuring consistent, production-ready recipe data.

---

# 🚀 Technologies Used

- Python 3.10+
- `google-adk`
- `google-cloud-aiplatform`
- `pydantic`
- Gemini 2.5 Flash (Vertex AI)

---

# 🏗️ System Architecture

| Component | Purpose |
|------------|----------|
| LlmAgent | Handles conversational and structured generation |
| Gemini 2.5 Flash | Generates recipe content |
| Vertex AI | Hosts and executes the model |
| Pydantic Schema | Enforces structured output validation |

---

# 🧠 Output Schema Design

The system uses structured validation via Pydantic models.

---

## 🥕 Ingredient Model

```python
class Ingredient(BaseModel):
    name: str
    quantity: str
    notes: str = ""

class RecipeContent(BaseModel):
    recipe_name: str
    cuisine_type: str
    difficulty_level: str
    prep_time: str
    cook_time: str
    servings: int
    ingredients: List[Ingredient]
    instructions: List[str]
    chef_tips: List[str]
    dietary_info: List[str]

# --- Output Schema ---
class Ingredient(BaseModel):
    name: str = Field(..., description="Ingredient name")
    quantity: str = Field(..., description="Amount needed")
    notes: str = Field(default="", description="Optional preparation notes")


class RecipeContent(BaseModel):
    recipe_name: str = Field(..., min_length=5, max_length=100)
    cuisine_type: str = Field(..., max_length=50)
    difficulty_level: str = Field(...)
    prep_time: str = Field(..., max_length=30)
    cook_time: str = Field(..., max_length=30)
    servings: int = Field(..., ge=1, le=20)
    ingredients: List[Ingredient] = Field(min_items=3)
    instructions: List[str] = Field(min_items=3)
    chef_tips: List[str] = Field(min_items=2, max_items=3)
    dietary_info: List[str] = Field(default_factory=list)


# --- Recipe Generator Agent ---
root_agent = LlmAgent(
    name="recipe_generator_agent",
    model="gemini-2.5-flash",
    description="Generates comprehensive recipes with structured ingredients, instructions, and chef tips",
    instruction="Professional chef instructions here...",
    output_schema=RecipeContent,
    output_key="recipe",
)