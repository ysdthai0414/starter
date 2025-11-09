# FastAPI バックエンド - 挨拶アプリ
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# FastAPIアプリを作成
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
        ],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# ルートエンドポイント - サーバーが動いているか確認用
@app.get("/")
def read_root():
    return {"message": "こんにちは！FastAPIサーバーが動いています！"}

# 挨拶エンドポイント - 名前を受け取って挨拶を返す
@app.get("/greeting/{name}")
def get_greeting(name: str):
    return {"greeting": f"こんにちは、{name}さん！元気ですか？"}

# 全員への挨拶エンドポイント
@app.get("/hello")
def say_hello():
    return {"message": "みなさん、こんにちは！今日も一緒に勉強しましょう！"}