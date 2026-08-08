from fastapi import FastAPI


app = FastAPI(
    title="爻镜 API",
    version="1.0"
)


@app.get("/")
def health():
    return {
        "service":"YaoMirror",
        "status":"running"
    }
