# FastAPI バックエンド - 挨拶アプリ
from fastapi import FastAPI

# FastAPIアプリを作成
app = FastAPI()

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