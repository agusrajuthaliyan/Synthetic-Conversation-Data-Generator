import google.generativeai as genai # Or your preferred LLM library
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_transcript(skeleton):
    """
    Takes a conversation skeleton and uses an LLM to generate 
    a realistic B2B sales transcript.
    """
    
    # System Prompt defines the "Rules of the World" for the LLM
    system_instruction = f"""
    You are a sophisticated synthetic data generator. 
    Your goal is to create a realistic B2B SaaS sales transcript for Lexeek Spark.
    
    CONTEXT:
    - Industry: {skeleton['industry']}
    - Company Size: {skeleton['company_size']}
    - Prospect Role: {skeleton['participant_role']}
    - Prospect Personality: {skeleton['personality']}
    - Primary Intent: {skeleton['primary_intent']}
    - Target Outcome: {skeleton['target_outcome']}
    
    LEXEEK SPARK FEATURES:
    - Embedded calendar booking, Intent detection AI, Persona-based routing.
    
    GUIDELINES:
    1. Contextual Coherence: Every message must follow logically.
    2. Realism: Include human elements like typos or casual phrasing.
    3. Distinct Voices: The Prospect must sound like a {skeleton['participant_role']}.
    4. Outcome Justification: If the outcome is {skeleton['target_outcome']}, ensure the dialogue leads there.
    """

    # For now, we simulate the LLM call structure
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # In a real implementation, you would loop through a message-by-message 
    # generation or use a single structured prompt.
    prompt = "Generate a full transcript based on the instructions above. Format as: TIMESTAMP | SENDER | MESSAGE"
    
    response = model.generate_content([system_instruction, prompt])
    
    return response.text