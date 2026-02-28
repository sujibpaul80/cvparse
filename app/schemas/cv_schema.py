from pydantic import BaseModel
from typing import List, Optional

class Education(BaseModel):
    degree: Optional[str]
    institution: Optional[str]
    year: Optional[str]

class CVResponse(BaseModel):
    full_name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    skills: List[str] = []
    total_experience_years: Optional[str]
    education: List[Education] = []
