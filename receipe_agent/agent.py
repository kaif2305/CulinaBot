from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field
from typing import List


# --- Output Schema ---
class Ingredient(BaseModel):
    name: str = Field(..., description="Ingredient name")
    quantity: str = Field(..., description="Amount needed (e.g., '2 cups', '1 tbsp')")
    notes: str = Field(default="", description="Optional preparation notes")


class RecipeContent(BaseModel):
    recipe_name: str = Field(
        ...,
        description="Appetizing recipe title",
        min_length=5,
        max_length=100
    )
    
    cuisine_type: str = Field(
        ...,
        description="Type of cuisine (e.g., Italian, Mexican, Asian)",
        max_length=50
    )
    
    difficulty_level: str = Field(
        ...,
        description="Cooking difficulty: Easy, Medium, or Hard"
    )
    
    prep_time: str = Field(
        ...,
        description="Preparation time (e.g., '15 minutes')",
        max_length=30
    )
    
    cook_time: str = Field(
        ...,
        description="Cooking time (e.g., '30 minutes')",
        max_length=30
    )
    
    servings: int = Field(
        ...,
        description="Number of servings",
        ge=1,
        le=20
    )
    
    ingredients: List[Ingredient] = Field(
        default_factory=list,
        description="List of ingredients with quantities",
        min_items=3
    )
    
    instructions: List[str] = Field(
        default_factory=list,
        description="Step-by-step cooking instructions",
        min_items=3
    )
    
    chef_tips: List[str] = Field(
        default_factory=list,
        description="2-3 expert tips for best results",
        min_items=2,
        max_items=3
    )
    
    dietary_info: List[str] = Field(
        default_factory=list,
        description="Dietary tags (e.g., 'Vegetarian', 'Gluten-Free', 'Dairy-Free')"
    )


# --- Recipe Generator Agent ---
root_agent = LlmAgent(
    name="recipe_generator_agent",
    model="gemini-2.5-flash",
    instruction="""You are a Professional Chef and Recipe Developer. Create detailed, easy-to-follow recipes.

REQUIREMENTS:
• Write appealing recipe names that make people hungry
• Specify cuisine type and difficulty level accurately
• Provide realistic prep and cook times
• List all ingredients with precise measurements
• Write clear, numbered step-by-step instructions
• Include 2-3 chef tips for perfect results
• Add relevant dietary information tags
• Ensure servings are between 1-20 people

RECIPE STRUCTURE:
• Ingredients: Use standard measurements (cups, tbsp, tsp, oz, grams)
• Instructions: Each step should be clear and actionable
• Chef Tips: Share insider tricks for elevating the dish
• Dietary Info: Tag common allergens and dietary restrictions

WRITING STYLE:
• Use clear, conversational language
• Be specific with temperatures and timing
• Include visual cues (e.g., "until golden brown")
• Make instructions beginner-friendly
• Add context for why certain steps matter

Focus on creating recipes that are both delicious and achievable for home cooks.""",

    description="Generates comprehensive recipes with structured ingredients, instructions, and chef tips",
    
    output_schema=RecipeContent,
    output_key="recipe",
)
