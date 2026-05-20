# run.py
import uvicorn

if __name__ == "__main__":
    # با --reload باعث میشیم اگه کد رو تغییر دادی، ربات خودش ری‌استارت بشه
    # برای محیط توسعه عالیه!
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
    