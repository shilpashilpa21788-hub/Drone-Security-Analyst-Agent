
import torch
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

MODEL_NAME = "Salesforce/blip-image-captioning-base"

print("Loading BLIP vision-language model...")

device = "cuda" if torch.cuda.is_available() else "cpu"

processor = BlipProcessor.from_pretrained(MODEL_NAME)
model = BlipForConditionalGeneration.from_pretrained(MODEL_NAME)

model.to(device)
model.eval()

print("BLIP model loaded successfully!")


def generate_caption(image):
    rgb_image = image[:, :, ::-1].copy()
    pil_image = Image.fromarray(rgb_image)

    inputs = processor(
        images=pil_image,
        return_tensors="pt"
    ).to(device)

    with torch.no_grad():
        output = model.generate(
            **inputs,
            max_new_tokens=40
        )

    caption = processor.decode(
        output[0],
        skip_special_tokens=True
    )

    return caption
