# YOLO Detection API

FastAPI wrapper para inferencia local con YOLOv12.

## Estructura

```
local_deploy/
├── app.py              # Servidor FastAPI
├── Dockerfile
├── models/
│   └── yolov12n.pt     # Modelo YOLO
├── requirements.txt
├── Tests/
│   ├── test_visual.py  # Visualización de detecciones
│   └── output.json
└── README.md
```

## Setup local con uv

```bash
# Crear entorno virtual con Python 3.11
uv venv --python 3.11 .venv

# Activar entorno
source .venv/bin/activate

# Instalar dependencias
uv pip install -r requirements.txt
```

## Correr el servidor

```bash
source .venv/bin/activate
python app.py
```

El servidor queda disponible en `http://localhost:8000`.

## Endpoints

### GET /health

```bash
curl http://localhost:8000/health
# {"status":"ok"}
```

### POST /detect

Envía una imagen en base64 y recibe las detecciones.

**Request body:**
```json
{
  "image": "<base64_encoded_image>",
  "conf_thres": 0.3,
  "iou_thres": 0.5
}
```

**Ejemplo con curl:**
```bash
IMAGE_B64=$(base64 -w 0 /ruta/a/imagen.jpg)
curl -X POST http://localhost:8000/detect \
  -H "Content-Type: application/json" \
  -d "{\"image\": \"$IMAGE_B64\", \"conf_thres\": 0.3}"
```

**Response:**
```json
{
  "detections": [
    {
      "bbox": [640, 49, 787, 221],
      "score": 0.97,
      "class_id": 0
    }
  ]
}
```

## Docker

```bash
# Construir imagen
docker build -t yolo-api .

# Correr contenedor
docker run -p 8000:8000 yolo-api
```

El servidor queda disponible en `http://localhost:8000`.


# link de connection phone - pc.
http://localhost:8000/detect

http://0.0.0.0:8000/detect
