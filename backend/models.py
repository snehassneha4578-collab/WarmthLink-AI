from pydantic import BaseModel, Field
from typing import Literal

ItemType = Literal["blanket", "jacket", "sweater", "socks", "other"]

class DonationIn(BaseModel):
    donor_name: str = Field(min_length=2, max_length=80)
    item_type: ItemType
    quantity: int = Field(ge=1, le=10000)
    location: str = Field(min_length=2, max_length=120)
    contact: str = Field(default="", max_length=80)

class RequestIn(BaseModel):
    shelter_name: str = Field(min_length=2, max_length=100)
    item_type: ItemType
    quantity: int = Field(ge=1, le=10000)
    location: str = Field(min_length=2, max_length=120)
    urgency: Literal["normal", "high", "critical"] = "normal"
    notes: str = Field(default="", max_length=300)

class ClaimIn(BaseModel):
    donation_id: str
    request_id: str
    volunteer_name: str = Field(min_length=2, max_length=80)
