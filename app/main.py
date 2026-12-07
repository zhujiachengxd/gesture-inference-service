from fastapi import FastAPI

app = FastAPI(title="Gesture Inference Service")


@app.get("/health")
def health():
    return {"status": "ok"}