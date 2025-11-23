from fastapi import FastAPI, Request, HTTPException, Response
from datetime import datetime
from typing import Any
import random

data : Any = [
    {
        "campaign_id" : 1,
        "name" : "Summer Launch",
        "due_date" : datetime.now(),
        "created_at": datetime.now()
    },
    {
        "campaign_id" : 2,
        "name" : "Black Friday",
        "due_date" : datetime.now(),
        "created_at": datetime.now()
    }
]

""""
Campaigns:
- campaign_id
- name
- due_date
- create_at

Pieces:
- peice_id
- campaign_id
- content
- content_type
- created_at
"""

app = FastAPI(root_path = "/api/v1")

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/campaigns") #full path is api/v1/campaigns
async def read_campaigns():
    return {"campaigns" : data}

@app.get("/campaigns/{id}")
async def read_campaign(id : int):
    for campaign in data:
        if campaign.get("campaign_id") == id:
            return {"campaign" : campaign}
    return {"message": "not found"}


#not using basemodel/pyndantic so we in the swagger
#it doesnt say what to input
@app.post("/campaigns", status_code=201)
async def create_campaign(body: dict[str, Any]):

    new : Any = {
        "campaign_id" : random.randint(100, 1000),
        "name" : body.get("name"),
        "due_date" : body.get("due_date"),
        "created_at": datetime.now()
    }

    data.append(new)
    return {"campaign" : new}


#In the other tutorial, we created a new base model
#here we pass in a request body of type dict where the keys are type str and value is Any
#incoming:
# PUT /campaigns/123
# {
#   "name": "Updated Name",
#   "due_date": "2024-03-01"
# }
#convert to --> body:
# body = {
#   "name": "Updated Name",
#   "due_date": "2024-03-01"
# }
@app.put("/campaigns/{id}")
async def update_campaign(id : int, body : dict[str, Any]):
    for index, campaign in enumerate(data):
        if campaign.get("campaign_id") == id:
            updated : Any = {
                "campaign_id" : id,
                "name" : body.get("name"),
                "due_date" : body.get("due_date"),
                "created_at": campaign.get("created_at")
            }

            data[index] = updated
            return {"campaign": updated}
    raise HTTPException(status_code = 404)

@app.delete("/campaigns/{id}")
async def update_campaign(id : int):
    for index, campaign in enumerate(data):
        if campaign.get("campaign_id") == id:
            data.pop(index)
            return Response(status_code=204)
    raise HTTPException(status_code = 404)





