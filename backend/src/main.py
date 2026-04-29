from fastapi import FastAPI
import json

app = FastAPI()
"""
Это объект приложения FastAPI, который будет использоваться для определения маршрутов и обработки запросов.
"""


@app.get("/")
async def hello_world() -> dict[str, str]:
    return {"message": "Hello, World!"}

