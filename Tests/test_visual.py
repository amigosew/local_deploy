import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

IMAGE_PATH = Path(__file__).parent / "test_fruits_yolo.jpg"
JSON_PATH  = Path(__file__).parent / "output.json"
OUTPUT_PATH = Path(__file__).parent / "output_visual.jpg"

CLASS_NAMES = {
    0: "lenteja", 1: "higado_res", 2: "higado_pollo", 3: "haba",
    4: "espinaca", 5: "carne_res", 6: "carne_pollo", 7: "acelga",
    8: "frijol", 9: "pescado", 10: "vainita", 11: "capuli",
    12: "quinua", 13: "manzana", 14: "fresa", 15: "huevo_gallina",
    16: "uva_negra", 17: "maiz_blanco", 18: "olluco", 19: "garbanzo",
}

# One distinct color per class_id (cycles if > 20 classes)
PALETTE = [
    "#e6194b", "#3cb44b", "#ffe119", "#4363d8", "#f58231",
    "#911eb4", "#42d4f4", "#f032e6", "#bfef45", "#fabed4",
    "#469990", "#dcbeff", "#9a6324", "#fffac8", "#800000",
    "#aaffc3", "#808000", "#ffd8b1", "#000075", "#a9a9a9",
]


def color_for(class_id: int) -> str:
    return PALETTE[class_id % len(PALETTE)]


def draw_detections(image: Image.Image, detections: list) -> Image.Image:
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size=14)
    except OSError:
        font = ImageFont.load_default()

    for det in detections:
        x1, y1, x2, y2 = det["bbox"]
        class_id = det["class_id"]
        score = det["score"]
        color = color_for(class_id)
        name = CLASS_NAMES.get(class_id, str(class_id))
        label = f"{name} ({class_id})  {score:.2f}"

        # Bounding box
        draw.rectangle([x1, y1, x2, y2], outline=color, width=2)

        # Label background
        text_bbox = draw.textbbox((x1, y1), label, font=font)
        text_h = text_bbox[3] - text_bbox[1]
        draw.rectangle([x1, y1 - text_h - 4, x1 + (text_bbox[2] - text_bbox[0]) + 4, y1], fill=color)

        # Label text
        draw.text((x1 + 2, y1 - text_h - 2), label, fill="white", font=font)

    return image


def main():
    with open(JSON_PATH) as f:
        data = json.load(f)

    img = Image.open(IMAGE_PATH).convert("RGB")
    img = draw_detections(img, data["detections"])
    img.save(OUTPUT_PATH)
    print(f"Guardado: {OUTPUT_PATH}")
    img.show()


if __name__ == "__main__":
    main()
