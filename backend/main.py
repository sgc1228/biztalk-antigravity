import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BACKEND_DIR.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from routers import convert

try:
    load_dotenv(PROJECT_ROOT / ".env")
except PermissionError:
    pass

app = FastAPI(
    title="업무 말투 변환기 API",
    description="수신 대상에 맞는 비즈니스 한국어 말투로 변환하는 API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 배포 시 실제 도메인으로 변경
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(convert.router, prefix="/api")

app.mount(
    "/css",
    StaticFiles(directory=FRONTEND_DIR / "css", check_dir=False),
    name="css",
)
app.mount(
    "/js",
    StaticFiles(directory=FRONTEND_DIR / "js", check_dir=False),
    name="js",
)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", include_in_schema=False)
def serve_index():
    index_file = FRONTEND_DIR / "index.html"
    if index_file.is_file():
        return FileResponse(index_file)
    return JSONResponse(
        {
            "status": "ok",
            "message": "프론트엔드(index.html)가 아직 생성되지 않았습니다. /docs에서 API 문서를 확인하세요.",
        }
    )
