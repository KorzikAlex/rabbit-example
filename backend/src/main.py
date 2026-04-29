from fastapi import FastAPI
import json

app = FastAPI()
"""
Это объект приложения FastAPI, который будет использоваться для определения маршрутов и обработки запросов.
"""


@app.get("/")
async def hello_world() -> dict[str, str]:
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    openapi_schema = app.openapi()
    with open(file="openapi.json", mode="wt", encoding="utf-8") as file:
        json.dump(openapi_schema, file, indent=2)

