import gradio as gr
import time
from engine.simulator import generate_conversation_skeleton
from engine.generator import generate_transcript
from utils.export import save_to_csv

def run_pipeline(num_convs, seed, filename, progress=gr.Progress()):
    all_data = []
    
    # Section 14: Progress Tracking
    progress(0, desc="Starting Generation...")
    
    for i in range(int(num_convs)):
        # Phase 2: Skeleton
        skeleton = generate_conversation_skeleton(i)
        
        # Phase 3: Transcript
        transcript = generate_transcript(skeleton)
        
        # Combine into one record
        record = {**skeleton, "conversation_full_text": transcript}
        all_data.append(record)
        
        # Update progress bar and status
        progress((i + 1) / num_convs, desc=f"Generating conversation {i+1} of {num_convs}")
        
    # Phase 4: Export
    file_path = save_to_csv(all_data, filename)
    
    # Return logs and the file for download
    stats = f"Generation Complete!\nTotal: {len(all_data)} conversations.\nSaved to: {file_path}"
    return stats, file_path

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# Lexeek Synthetic Conversation Generator")
    
    with gr.Row():
        num_input = gr.Number(label="Number of Conversations", value=5)
        seed_input = gr.Number(label="Seed", value=42)
        file_input = gr.Textbox(label="Output Filename", value="lexeek_export.csv")
    
    # The Action Zone
    generate_btn = gr.Button("Generate Synthetic Conversations", variant="primary")
    
    with gr.Row():
        log_output = gr.Textbox(label="Status Log")
        file_output = gr.File(label="Download Generated CSV")

    # Linking the UI to the Python Backend
    generate_btn.click(
        fn=run_pipeline,
        inputs=[num_input, seed_input, file_input],
        outputs=[log_output, file_output]
    )

if __name__ == "__main__":
    demo.launch()