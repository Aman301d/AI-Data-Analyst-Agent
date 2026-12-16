
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from langchain_core.messages import HumanMessage
from backend.agent.graph import agent_graph
from io import BytesIO
from backend.analysis.dataset_manager import (
    set_active_dataset,
    get_active_dataset,
    get_active_dataset_name
)

import pandas as pd
from pathlib import Path
from fastapi import UploadFile, File



UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# Create FastAPI application
app = FastAPI(
    title="AI Data Analyst Agent",
    description="An AI-powered data analysis application",
    version="1.0.0"
)

# Define the structure of incoming questions
class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=1000,
        description="Enter a question between 1 and 1000 characters."
    )

class QuestionResponse(BaseModel):
    question: str
    answer: str
    success: bool


@app.get("/")
def home():
    return {
        "message": "AI Data Analyst Agent API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.get("/dataset")
def get_dataset_info():

    df = get_active_dataset()

    return {
        "filename": get_active_dataset_name(),
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "missing_values": int(df.isnull().sum().sum())
    }

@app.post("/ask",response_model=QuestionResponse)
def ask_question(request: QuestionRequest):

    try:
        # Send question to LangGraph
        result = agent_graph.invoke({
            "messages": [
                HumanMessage(content=request.question)
            ]
        })

        # Extract final AI response
        answer = result["messages"][-1].content

        # Handle Gemini's structured response
        if isinstance(answer, list):
            answer = "\n".join(
                item["text"]
                for item in answer
                if isinstance(item, dict)
                and item.get("type") == "text"
            )

        return {
            "question": request.question,
            "answer": answer,
            "success":True
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your question."
        )


@app.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):

    # Validate filename
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided."
        )

    # Check file extension
    safe_filename = Path(file.filename).name
    file_extension = Path(safe_filename).suffix.lower()

    if file_extension not in [".csv", ".xlsx"]:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and Excel (.xlsx) files are supported."
        )

    file_path = UPLOAD_DIR / safe_filename

    try:
        # Read uploaded file
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="The uploaded file is empty."
            )

        # Read dataset before saving
        if file_extension == ".csv":
            df = pd.read_csv(BytesIO(contents))
        else:
            df = pd.read_excel(BytesIO(contents))

        if len(df.columns) == 0:
            raise HTTPException(
                status_code=400,
                detail="The uploaded dataset has no columns."
            )

        # Save validated file
        file_path.write_bytes(contents)

        # Activate uploaded dataset
        set_active_dataset(df, safe_filename)

        return {
            "message": "Dataset uploaded successfully!",
            "filename": safe_filename,
            "rows": len(df),
            "columns": len(df.columns),
            "column_names": df.columns.tolist()
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read the uploaded dataset."
        )

    finally:
        await file.close()
