from fastapi import FastAPI, Request, HTTPException, Response, Depends
from datetime import datetime, timezone
from typing import Any, Annotated, TypeVar, Generic
import random
from sqlmodel import create_engine, SQLModel, Session, Field, select
from contextlib import asynccontextmanager
from pydantic import BaseModel

#for initial database
class Campaign(SQLModel, table=True):
    campaign_id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    due_date: datetime | None = Field(default=None, index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

#for creating/adding to database
class CampaignCreate(SQLModel):
    name : str
    due_date: datetime | None




# data : Any = [
#     {
#         "campaign_id" : 1,
#         "name" : "Summer Launch",
#         "due_date" : datetime.now(),
#         "created_at": datetime.now()
#     },
#     {
#         "campaign_id" : 2,
#         "name" : "Black Friday",
#         "due_date" : datetime.now(),
#         "created_at": datetime.now()
#     }
# ]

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


#Sql connection
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread" : False}
engine = create_engine(sqlite_url, connect_args = connect_args)

def get_session():
    with Session(engine) as session:
        yield session

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

SessionDep = Annotated[Session, Depends(get_session)] 

@asynccontextmanager
async def lifespan(app:FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Campaign)).first():
            session.add_all([
                Campaign(name = "Summer Launch", due_date = datetime.now()), 
                Campaign(name = "Cyber Monday", due_date = datetime.now())
            ])
            session.commit()
    yield


app = FastAPI(root_path = "/api/v1", lifespan=lifespan)

class CampaignResponse(BaseModel):
    campaigns : list[Campaign]

#Generic Type for reusability
T = TypeVar("T")
class Response(BaseModel, Generic[T]):
    data : T

#Routes using the database
#_____________#
@app.get("/campaigns", response_model=Response[list[Campaign]])
async def read_campaigns(session: SessionDep):
    data = session.exec(select(Campaign)).all()
    return {"campaigns" : data}

@app.get("/campaigns/{id}", response_model = Response[Campaign], description="Retrieves a specific campaign from the database using its campaign_id.")
async def read_campaign(id : int, session: SessionDep):
    #from the sql session, we want to take the id from the Campaign table
    # """""
    # session.get(ModelClass, primary_key_value) means:
    # Fetch the row from the table that corresponds to this model,
    # where the primary key equals this value.
    # """
    data = session.get(Campaign, id)
    if not data:
        raise HTTPException(status_code = 404)
    return {"campaign" : data}

@app.post("/campaigns", status_code=201, response_model=Response[Campaign])
async def create_campaign(campaign: CampaignCreate, session: SessionDep):
    #need to validate against database structure
    db_campaign = Campaign.model_validate(campaign)
    session.add(db_campaign)
    session.commit()
    session.refresh(db_campaign)
    return {"data" : db_campaign}


    

