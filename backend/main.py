from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
import models
from routes import auth, mbti, hosts, matching, chat

# データベーステーブルを作成
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Homestay Matching API",
    description="留学生とホストファミリーをマッチングするAPI",
    version="1.0.0"
)

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Viteのデフォルトポート
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ルーターを登録
app.include_router(auth.router)
app.include_router(mbti.router)
app.include_router(hosts.router)
app.include_router(matching.router)
app.include_router(chat.router)


@app.get("/")
def read_root():
    return {
        "message": "Homestay Matching API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
