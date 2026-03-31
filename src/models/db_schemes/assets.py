from pydantic import BaseModel , Field , field_validator,ConfigDict
from typing import Optional
from bson.objectid import ObjectId
from datetime import datetime 

class Asset(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    id : Optional[ObjectId] = Field(None , alias="_id" )
    asset_project_id : ObjectId
    asset_type : str = Field(... , min_length=1)
    asset_name : str = Field(... , min_length=1)
    asset_size : int = Field(ge=0 ,default=None)
    asset_config : int = Field(default=None)
    asset_push_at : datetime = Field(default_factory=datetime.utcnow) 

    
    @classmethod
    def get_indexes(cls):
        return[
            { # this index by project id
                "key":[
                    ("asset_project_id",1)
                ],
                "name":"asset_project_id_index_1",
                "unique":False
            },
            { # search by project id and name
                "key":[
                    ("asset_project_id",1),
                    ("asset_name",1)
                ],
                "name":"asset_project_id_name_index_1",
                "unique":True
            }
        ]

