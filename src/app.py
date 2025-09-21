from sport_assessments import assess_weightlifting, assess_sprinting, assess_highjump
from fastapi import FastAPI, File, UploadFile, Form
import shutil

from fastapi import FastAPI

app = FastAPI(
    title="Sports Talent Assessment API",
    description="AI-powered sports assessment platform",
    version="1.0.0",
    swagger_ui_parameters={"docExpansion": "none", "defaultModelsExpandDepth": -1},
)


@app.post("/assess_sport")
async def assess_sport(
    sport: str = Form(...),  
    front: UploadFile = File(None),
    side: UploadFile = File(None),
    video: UploadFile = File(None)
):
    try:
        if sport.lower() == "weightlifting":
            video_path = f"raw_videos/weightlifting.mp4"
            with open(video_path, "wb") as f:
                shutil.copyfileobj(video.file, f)
            result = assess_weightlifting(video_path)
            return result

        elif sport.lower() == "sprinting":
            video_path = f"raw_videos/sprinting.mp4"
            with open(video_path, "wb") as f:
                shutil.copyfileobj(video.file, f)
            result = assess_sprinting(video_path)
            return result

        elif sport.lower() == "highjump":
            video_path = f"raw_videos/highjump.mp4"
            with open(video_path, "wb") as f:
                shutil.copyfileobj(video.file, f)
            result = assess_highjump(video_path)
            return result

        else:
            return {"error": "Sport not supported"}

    except Exception as e:
        return {"error": str(e)}
