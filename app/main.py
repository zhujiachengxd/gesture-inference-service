from fastapi import FastAPI, File, UploadFile, HTTPException
from PIL import Image
import io

app = FastAPI(title="Gesture Inference Service")

# 允许的图片格式
ALLOWED_TYPES = {"image/jpeg", "image/png"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # 1. 校验文件类型
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="只支持 JPG 或 PNG 格式的图片")

    # 2. 读取文件内容
    data = await file.read()

    # 3. 尝试打开图片（防止用户传个假图片导致崩溃）
    try:
        image = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="图片无法解析，请检查文件是否损坏")

    # 4. 目前先返回假结果，把流程打通
    return {
        "filename": file.filename,
        "format": image.format,
        "width": image.width,
        "height": image.height,
        "label": "placeholder_gesture",
        "confidence": 0.0,
        "message": "接口接收图片成功！"
    }