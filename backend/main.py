from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, validator
import uvicorn

app = FastAPI()

# CORS configuration
origins = ["*"]  # For development, allow all. In production, be specific.

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserInput(BaseModel):
    user_input: str

    @validator("user_input")
    def not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Invalid input")
        return v

@app.post("/process_text")
async def process_text(data: UserInput):
    # Although validator handles empty check, user requirement says
    # "check if input is empty return error response" which might mean logic level too.
    # But Pydantic validator is the standard way. 
    # Let's ensure strict behavior as per prompt: "如果输入为空，需返回错误响应".
    
    text = data.user_input.strip()
    if not text:
         return {
            "status": "fail",
            "result": "",
            "message": "请输入文本"
        }

    length = len(text)
    return {
        "status": "success",
        "result": f"处理完成：长度为 {length} 字符",
        "message": "处理成功"
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
