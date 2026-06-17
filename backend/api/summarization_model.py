from transformers import BartTokenizer, BartForConditionalGeneration

def call_summarization_model(lecture_transcript):
    print("Loading BART model...", flush=True)
    model = BartForConditionalGeneration.from_pretrained('facebook/bart-large-cnn')
    tokenizer = BartTokenizer.from_pretrained('facebook/bart-large-cnn')
    inputs = tokenizer(lecture_transcript, return_tensors="pt", max_length=1024, truncation=True)
    summary_ids = model.generate(
        inputs['input_ids'],
        max_length=650,
        num_beams=4,
        length_penalty=2.0,
        early_stopping=True
    )
    generated_summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    return generated_summary
