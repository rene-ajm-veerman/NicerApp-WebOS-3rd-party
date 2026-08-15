# app.py
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from PIL import Image
import torch
from transformers import AutoProcessor, AutoModelForCausalLM
import io

app = FastAPI()

# Load model directly
from transformers import AutoProcessor, AutoModelForVision2Seq

processor = AutoProcessor.from_pretrained("unsloth/Llama-3.2-11B-Vision-Instruct")
model = AutoModelForVision2Seq.from_pretrained("unsloth/Llama-3.2-11B-Vision-Instruct")

@app.post("/caption")
async def caption_image(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("RGB")

        inputs = processor(text="Describe this image in detail.", images=image, return_tensors="pt").to(device)
        generated_ids = model.generate(**inputs, max_new_tokens=100)
        caption = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]

        return JSONResponse({"caption": caption.strip()})
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

# Run with: uvicorn app:app --host 0.0.0.0 --port 8000
