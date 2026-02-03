import pandas as pd
from datetime import datetime
import os

def format_transcript(transcript_text, format_type="plain"):
    """
    Formats the raw transcript based on user selection from Section 12.
    Default: TIMESTAMP | SPEAKER (ROLE) | MESSAGE
    """
    # Placeholder for logic to clean or reformat transcript text
    return transcript_text

def save_to_csv(conversation_data_list, filename="generated_data.csv"):
    """
    Converts a list of conversation dictionaries into a structured CSV.
    Each dictionary contains both metadata (skeleton) and the transcript (skin).
    """
    # Define the core column structure as per PRD Section 11 & 12
    # Categories: Identification, Company, Metadata, Intent, Outcome, Sentiment
    df = pd.DataFrame(conversation_data_list)
    
    # Ensure all required columns exist, even if empty
    required_columns = [
        "conversation_id", "generation_timestamp", "prospect_company_name",
        "prospect_industry", "participant_role", "participant_personality_type",
        "primary_intent_label", "conversation_outcome", "deal_value_dollars",
        "technical_depth_score", "sentiment_trajectory", "conversation_full_text"
    ]
    
    for col in required_columns:
        if col not in df.columns:
            df[col] = None

    # Reorder columns for easy viewing (Section 12: Column ordering)
    df = df[required_columns + [c for c in df.columns if c not in required_columns]]
    
    # Save with UTF-8 encoding as recommended (Section 12)
    output_path = os.path.join("data", filename)
    df.to_csv(output_path, index=False, encoding='utf-8')
    return output_path