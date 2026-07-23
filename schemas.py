from pydantic import BaseModel
from typing import Optional

# --- Speaker Schemas ---
class SpeakerBase(BaseModel):
    name: str
    bio: Optional[str] = None

class SpeakerCreate(SpeakerBase):
    pass

class SpeakerResponse(SpeakerBase):
    id: int
    class Config:
        from_attributes = True


# --- Talk Schemas ---
class TalkBase(BaseModel):
    title: str
    description: Optional[str] = None
    speaker_id: int

class TalkCreate(TalkBase):
    pass

class TalkResponse(TalkBase):
    id: int
    class Config:
        from_attributes = True


# --- Venue Schemas (Challenge Extension) ---
class VenueBase(BaseModel):
    name: str
    owner: str
    booking_phone: str

class VenueCreate(VenueBase):
    pass

class VenueResponse(VenueBase):
    id: int
    class Config:
        from_attributes = True