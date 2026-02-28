import json
import shutil
import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.file_parser import extract_text
from app.services.ai_parser import parse_cv_with_ai
from app.utils.validators import validate_file

router = APIRouter()

@router.post("/parse-cv")
async def parse_cv(file: UploadFile = File(...)):
    try:
      
        file_ext = validate_file(file.filename)
        temp_file = f"/tmp/{uuid.uuid4()}.{file_ext}"
        # ipdb.set_trace()
        with open(temp_file, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = extract_text(temp_file, file_ext)
        ai_response = parse_cv_with_ai(text)
      
        if isinstance(ai_response, str):
            parsed_data = json.loads(ai_response)
        elif isinstance(ai_response, dict):
            parsed_data = ai_response
        else:
            raise ValueError("Invalid AI response format")

        return {
            "status": "success",
            "data": parsed_data
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
