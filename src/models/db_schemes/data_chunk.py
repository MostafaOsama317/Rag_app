from pydantic import BaseModel, Field , field_validator
from typing import Optional
from bson.objectid import ObjectId

# Scheme of the Chunk
class DataChunk(BaseModel):
    _id: Optional[ObjectId]
    chunk_text: str = Field(...,min_length=1)
    chunk_metadata:dict
    chunk_order: int=Field(..., gt=0)
    
    class Config:
        arbitrary_types_allowed=True