import os
import logging

from fastapi import FastAPI, Form, Request, status, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
import dotenv
from fastapi.templating import Jinja2Templates

from helpers import get_url, is_url, create_short_url, save_url

# Load .env variables
dotenv.load_dotenv()

# Logging setup
logging.basicConfig(
  level=logging.INFO,
  format="%(asctime)s [%(levelname)s] %(name)s %(message)s",
)

# One logger per module
logger = logging.getLogger("shortner")

# App setup
app = FastAPI(title="URL Shortner")
templates = Jinja2Templates(directory="templates")

# get character count from environment file
CHARS_COUNT = int(os.environ.get("SHORT_URL_CHAR_COUNT") or 4)

# Health check
@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok"}

# Root endpoint
@app.get('/', status_code=status.HTTP_200_OK, response_class=HTMLResponse)
def root(request: Request, short_url: str | None = None):
  return templates.TemplateResponse(request=request,
                                    name="index.html",
                                    context={
                                      "short_url": short_url
                                      })

# Shortner endpoint
@app.post('/shortner')
def shortner(payload: str = Form(...)):
  # check if payload is an actual URL
  if not is_url(payload):
    logger.warning("Rejected invalid URL: %r", payload)
    raise HTTPException(status_code=400, detail="Enter a valid URL")
  
  # generate short url
  short_url = create_short_url(CHARS_COUNT)

  # add URL to file
  save_url(short=short_url, long=payload.strip())
  logger.info("Createed %s -> %s", short_url, payload)
  
  return RedirectResponse(url=f"/?short_url={short_url}",
                          status_code=status.HTTP_303_SEE_OTHER)


# Redirect short URL
@app.get('/{short_url}')
def redirect_to_long_url(short_url: str):
  # Get long URL from file
  long_url = get_url(short_url)
  
  if not long_url:
    logger.info("Miss on code %r", short_url)
    raise HTTPException(status_code=404, detail="No URL found with that ID")
  
  # Redirect to original URL
  logger.info("Hit %s -> %s", short_url, long_url)
  return RedirectResponse(url=long_url, status_code=status.HTTP_302_FOUND)
