from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from app.workflows.loan_graph import loan_graph
from app.tools.fileupload import extract_text_from_image, extract_text_from_pdf, process_document

router = APIRouter()

class ChatInput(BaseModel):
    user_id: str
    text: str

@router.post("/chat")
async def chat(input: ChatInput):
    config = {"configurable": {"thread_id": input.user_id}}

    # 1️⃣ Fetch existing state
    existing_state = await loan_graph.aget_state(config)

    # 2️⃣ Always pass the new user message
    input_payload = {
        "messages": [HumanMessage(content=input.text)]
    }

    # 3️⃣ Initialize state ONLY for new sessions
    if not existing_state.values:
        input_payload.update({
            "is_verified": False,
            "account_exists": None,
            "user_account": {},
            "required_fields": [],
            "active_agent": "loan" 
        })

    # 4️⃣ Invoke graph
    result = await loan_graph.ainvoke(input_payload, config)

    return {
        "response": result["messages"][-1].text
    }



@router.post("/extract-text")
async def extract_text(file: UploadFile = File(...)):
    filename = file.filename.lower()
    content = await file.read()

    if filename.endswith((".png", ".jpg", ".jpeg")):
        text = extract_text_from_image(content)
    elif filename.endswith(".pdf"):
        text = extract_text_from_pdf(content)
    else:
        return {"error": "Unsupported file type"}

    processed = process_document(text)

    return processed


# debug
# @router.post("/chat")
# async def chat(input: ChatInput):
#     config = {"configurable": {"thread_id": input.user_id}}

#     existing_state = await loan_graph.aget_state(config)

#     input_payload = {
#         "messages": [HumanMessage(content=input.text)]
#     }

#     if not existing_state.values:
#         input_payload.update({
#             "is_verified": False,
#             "account_exists": None,
#             "user_account": {},
#             "required_fields": [],
#             "active_agent": "loan"
#         })

#     # 🔍 1️⃣ DEBUG stream (flow tracing)
#     async for event in loan_graph.astream(
#         input_payload,
#         stream_mode="debug",
#         config=config
#     ):
#         print("DEBUG:", event)

#     # ✅ 2️⃣ VALUES stream (final output)
#     final_state = None
#     async for state in loan_graph.astream(
#         input_payload,
#         stream_mode="values",
#         config=config
#     ):
#         final_state = state

#     if not final_state or "messages" not in final_state:
#         raise HTTPException(500, "Graph execution failed")

#     return {
#         "response": final_state["messages"][-1].content
#     }
