from typing import Literal

from pydantic import BaseModel, Field, field_validator

TargetAudience = Literal["boss", "colleague", "client", "team"]


class ConvertRequest(BaseModel):
    text: str = Field(..., min_length=1, description="변환할 원문 텍스트 (1자 이상)")
    target_audience: TargetAudience = Field(
        ..., description="수신 대상 (boss / colleague / client / team)"
    )

    @field_validator("text")
    @classmethod
    def validate_text_not_blank(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("text 필드는 공백만 입력할 수 없습니다.")
        return stripped


class ConvertResponse(BaseModel):
    converted_text: str
    target_audience: TargetAudience
    original_text: str
