from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from datetime import datetime
import zoneinfo

app = FastAPI()

@app.get("/current-datetime", response_class=HTMLResponse)
def get_current_datetime():
    moscow_tz = zoneinfo.ZoneInfo("Europe/Moscow")
    now = datetime.now(moscow_tz).strftime("%Y-%m-%d %H:%M:%S")
    
    # Прямо здесь "рисуем" нашу сову и время в формате HTML
    content = f"""
    <html>
        <head>
            <title>Моя Сова на Python</title>
            <style>
                body {{ font-family: sans-serif; text-align: center; background-color: #f0f8ff; padding-top: 50px; }}
                .owl {{ font-size: 100px; margin-bottom: 20px; }}
                .time {{ font-size: 24px; color: #333; font-weight: bold; background: white; display: inline-block; padding: 10px 20px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }}
                h1 {{ color: #2c3e50; }}
            </style>
        </head>
        <body>
            <h1>Инструкция: Как нарисовать сову</h1>
            <div class="owl">🦉</div>
            <p>1. Рисуем два круга...<br>2. Дорисовываем остальную сову!</p>
            <div class="time">Текущее время в Питере: {now}</div>
        </body>
    </html>
    """
    return content
