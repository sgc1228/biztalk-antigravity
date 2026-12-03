import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_upstage import ChatUpstage

from prompts.templates import PROMPTS

PROJECT_ROOT = Path(__file__).resolve().parents[2]
try:
    load_dotenv(PROJECT_ROOT / ".env")
except PermissionError:
    pass

MODEL_NAME = "solar-pro4"


def convert_tone(text: str, target_audience: str) -> str:
    system_prompt = PROMPTS.get(target_audience)
    if not system_prompt:
        raise ValueError(f"지원하지 않는 수신 대상입니다: {target_audience}")

    api_key = os.getenv("UPSTAGE_API_KEY")
    if not api_key:
        raise ValueError("UPSTAGE_API_KEY 환경 변수가 설정되지 않았습니다.")

    llm = ChatUpstage(model=MODEL_NAME, api_key=api_key)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{text}"),
        ]
    )
    chain = prompt | llm
    response = chain.invoke({"text": text})
    content = response.content

    if isinstance(content, str):
        return content.strip()
    return str(content).strip()
