from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.routes.devices import router


app = FastAPI(title="NetPulse", description="An in-memory device monitoring API")
app.include_router(router)


@app.get("/", include_in_schema=False)
async def root():
	return RedirectResponse(url="/docs")