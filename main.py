from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import httpx
from controllers.init import *
from controllers.contentGatewayController import router as ContentRouter
from controllers.draftsGatewayController import router as DraftRouter

app = FastAPI()

@app.exception_handler(httpx.RequestError)
async def httpx_request_error_handler(request: Request, exc: httpx.RequestError):
    return JSONResponse(
        status_code=502,
        content={"code": 502, "message": f"Backend service is unreachable: {exc.request.url}"}
    )


#Enable Cors
origins = ["*"] #if you want to allow request from all then use "*"

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],   
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

#Register all routes
app.include_router(AuthenticationRouter)
app.include_router(TasksRouter)
app.include_router(ContentRouter)
app.include_router(DraftRouter)

@app.get("/")
def home():
    return "Started...."