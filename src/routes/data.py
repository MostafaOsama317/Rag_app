import os
import aiofiles
import logging

from fastapi import APIRouter, Depends , UploadFile , status
from fastapi.responses import JSONResponse
from helpers.config import get_settings , Settings
from Controllers import DataContoller,ProjectController
from models import ResponseSignal

logger = logging.getLogger("uvicorn.error")
data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","data"]
)

@data_router.post("/upload/{project_id}")
async def upload_file(project_id: str ,
                      file : UploadFile,
                      app_settings : Settings = Depends(get_settings)):
    data_controller = DataContoller()
    is_valid, result_signal = data_controller.validate_uploaded_file(file)
    
    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"signal": result_signal}
        )
    project_dir_path = ProjectController().get_project_path(project_id)
    file_path , file_id= data_controller.generate_unique_filepath(
    orig_file_name=file.filename,
     project_id=project_id)

    try:
        async with aiofiles.open(file_path,'wb') as f: # wb -> write binary
            while chunk := await file.read(app_settings.FILE_DEFUALT_CHUNK_SIZE):
                # := -> walrus operator -> بيخلي المتغير ده يتساوي chunk و في نفس الوقت بيستخدمه في ال while loop condition
                await f.write(chunk)
    except Exception as e:
        logger.error(f"Error Uploading File: {e}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "signal":ResponseSignal.FILE_UPLOAD_FAILED.value,
            }
        )

    return JSONResponse(
        content={
            "signal":ResponseSignal.FILE_UPLOADED_SUCCESS.value,
            "file_id": file_id
        }
    )

