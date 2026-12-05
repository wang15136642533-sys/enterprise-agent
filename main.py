from app.core.config import (
    LLM_API_KEY,
    LLM_BASE_URL,
    LLM_MODEL
)

print("API Key 已配置：", bool(LLM_API_KEY))
print("服务地址：", LLM_BASE_URL)
print("模型名称：", LLM_MODEL)