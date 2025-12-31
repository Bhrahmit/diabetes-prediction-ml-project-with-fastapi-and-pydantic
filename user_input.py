from pydantic import BaseModel, Field, validator
from typing import Literal, Annotated, Optional

class UserInput(BaseModel):
    gender: Annotated[
        Literal["male", "female", "other"],
        Field(..., title="enter your gender", examples=["male", "female", "other"]),
    ]
    age: Annotated[int, Field(..., title="enter your age", gt=0, lt=150)]  # Fixed: Lt -> lt
    hypertension: Optional[
        Annotated[
            Literal[0, 1],
            Field(title="hypertension", description="0 for no, 1 for yes"),
        ]
    ] = 0  # Changed from None to 0 as default
    heart_disease: Optional[
        Annotated[
            Literal[0, 1],
            Field(title="heart disease", description="0 for no, 1 for yes"),
        ]
    ] = 0  # Changed from None to 0 as default
    smoking_history: Annotated[
        Literal["never", "current", "former", "no info"],  # Added "no info" as valid option
        Field(
            ...,
            title="about your smoking history",
            examples=["never", "current", "former", "no info"],
        ),
    ] = "no info"  # Changed default value
    height: Annotated[float, Field(..., title="enter your height in m", gt=0)]
    weight: Annotated[float, Field(..., title="enter your weight in kg", gt=0)]
    HbA1c_level: Optional[Annotated[float, Field(title="enter your HbA1c_level", gt=0)]] = None
    blood_glucose_level: Optional[
        Annotated[float, Field(title="enter your blood_glucose_level", gt=0)]
    ] = None

    @validator("gender")
    def normalized_gender(cls, g: str) -> str:
        g = g.strip().lower()
        if g not in ["male", "female", "other"]:
            raise ValueError("Gender must be 'male', 'female', or 'other'")
        return g

    @validator("smoking_history")
    def normalized_smoking_history(cls, s: str) -> str:
        s = s.strip().lower()
        if s not in ["never", "current", "former", "no info"]:
            raise ValueError("Smoking history must be 'never', 'current', 'former', or 'no info'")
        return s

    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    class Config:
        # Allow the use of properties
        arbitrary_types_allowed = True
        validate_assignment = True