"""
Script to download and prepare sales conversation datasets from HuggingFace.
These are EXISTING public datasets - no LLM generation required!

Uses streaming mode to avoid disk space issues.
"""

from datasets import load_dataset
import pandas as pd
import os

# Create data directory if it doesn't exist
os.makedirs("data/raw", exist_ok=True)

def load_goendalf_sales_conversations():
    """
    goendalf666/sales-conversations-2
    - Dialogues between sales reps and customers
    - Mix of B2B and B2C scenarios
    - SMALLER dataset, should work fine
    """
    print("\nLoading goendalf666/sales-conversations-2...")
    try:
        ds = load_dataset("goendalf666/sales-conversations-2")
        df = ds['train'].to_pandas()
        df.to_csv("data/raw/sales_conversations_2.csv", index=False)
        print(f"[OK] Saved {len(df)} conversations to data/raw/sales_conversations_2.csv")
        return df
    except Exception as e:
        print(f"[FAIL] Error loading sales-conversations-2: {e}")
        return None

def load_goendalf_instruction_base():
    """
    goendalf666/sales-conversations-instruction-base
    - Instruction-tuned format conversations
    - Good for fine-tuning
    """
    print("\nLoading goendalf666/sales-conversations-instruction-base...")
    try:
        ds = load_dataset("goendalf666/sales-conversations-instruction-base")
        df = ds['train'].to_pandas()
        df.to_csv("data/raw/sales_conversations_instruction.csv", index=False)
        print(f"[OK] Saved {len(df)} conversations to data/raw/sales_conversations_instruction.csv")
        return df
    except Exception as e:
        print(f"[FAIL] Error loading sales-conversations-instruction-base: {e}")
        return None

def load_saas_sales_streaming():
    """
    DeepMostInnovations/saas-sales-conversations
    - Use STREAMING mode to avoid disk space issues
    - Will only download what we need (first 1000 samples)
    """
    print("\nLoading DeepMostInnovations/saas-sales-conversations (streaming - first 1000)...")
    try:
        ds = load_dataset("DeepMostInnovations/saas-sales-conversations", split="train", streaming=True)
        # Take only first 1000 samples to save disk space
        rows = []
        for i, row in enumerate(ds):
            if i >= 1000:
                break
            rows.append(row)
            if (i + 1) % 100 == 0:
                print(f"  ... loaded {i + 1} samples")
        
        df = pd.DataFrame(rows)
        df.to_csv("data/raw/saas_sales_sample.csv", index=False)
        print(f"[OK] Saved {len(df)} conversations to data/raw/saas_sales_sample.csv")
        return df
    except Exception as e:
        print(f"[FAIL] Error loading saas-sales-conversations: {e}")
        return None

def load_gwenshap_sales_transcripts():
    """
    gwenshap/sales-transcripts
    - The dataset you were trying to load
    - We'll load using streaming to avoid schema conflicts
    """
    print("\nLoading gwenshap/sales-transcripts (streaming - first 500)...")
    try:
        # Use streaming mode and only take samples
        ds = load_dataset("gwenshap/sales-transcripts", split="train", streaming=True)
        rows = []
        for i, row in enumerate(ds):
            if i >= 500:
                break
            rows.append(row)
            if (i + 1) % 100 == 0:
                print(f"  ... loaded {i + 1} samples")
        
        df = pd.DataFrame(rows)
        df.to_csv("data/raw/gwenshap_transcripts.csv", index=False)
        print(f"[OK] Saved {len(df)} transcripts to data/raw/gwenshap_transcripts.csv")
        return df
    except Exception as e:
        print(f"[FAIL] Error: {e}")
        return None

def main():
    """Download all available sales conversation datasets."""
    print("="*60)
    print("SALES CONVERSATION DATA DOWNLOADER")
    print("="*60)
    print("\nThis will download FREE public datasets from HuggingFace.")
    print("No LLM generation required - these are ready-to-use!\n")
    print("Using streaming mode to minimize disk usage.\n")
    
    datasets_loaded = []
    
    # Try loading each dataset (smallest first to ensure we get some data)
    df2 = load_goendalf_sales_conversations()
    if df2 is not None:
        datasets_loaded.append(("sales-conversations-2", len(df2)))
    
    df3 = load_goendalf_instruction_base()
    if df3 is not None:
        datasets_loaded.append(("sales-conversations-instruction", len(df3)))
    
    df4 = load_gwenshap_sales_transcripts()
    if df4 is not None:
        datasets_loaded.append(("gwenshap-transcripts", len(df4)))
    
    # Load large dataset with streaming (only 1000 samples)
    df1 = load_saas_sales_streaming()
    if df1 is not None:
        datasets_loaded.append(("saas-sales (sample)", len(df1)))
    
    # Summary
    print("\n" + "="*60)
    print("DOWNLOAD SUMMARY")
    print("="*60)
    
    if datasets_loaded:
        total = sum([count for _, count in datasets_loaded])
        print(f"\n[OK] Successfully downloaded {len(datasets_loaded)} datasets:")
        for name, count in datasets_loaded:
            print(f"  - {name}: {count} conversations")
        print(f"\nTotal: {total} conversation samples")
        print(f"\nFiles saved to: data/raw/")
        print("\nNext step: Run 'python prepare_training_data.py' to format for fine-tuning")
    else:
        print("\n[FAIL] No datasets were successfully downloaded.")
        print("Check your internet connection and try again.")

if __name__ == "__main__":
    main()
