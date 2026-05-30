from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import markdown
import traceback

from app.ai_service import analyze_error

app = FastAPI(title="AI Debugging Assistant")

templates = Jinja2Templates(directory="app/template")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


@app.post("/debug", response_class=HTMLResponse)
async def debug(
    request: Request,
    language: str = Form(...),
    error: str = Form(...),
    code: str = Form("")
):

    result = ""

    try:
        raw_result = analyze_error(language, error, code)

        result = markdown.markdown(raw_result)

    except Exception as e:

        traceback.print_exc()

        result = f"""
        Internal Error Occurred

        Details:
        {str(e)}
        """

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result": result,
            "language": language,
            "error": error,
            "code": code
        }
    )