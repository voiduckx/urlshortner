import os
import logging
import re
import json
import secrets
import string

from fastapi import HTTPException

# Logger - child of shortner
logger = logging.getLogger("shortner.helpers")

# Regex code for a valid URL
URL_RE = re.compile(
    r"^(?:https?://)?"                                       # optional scheme
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"  # one or more domain labels
    r"[A-Za-z]{2,63}"                                        # TLD (2+ letters)
    r"(?::\d{1,5})?"                                         # optional port
    r"(?:[/?#]\S*)?$",                                       # optional path/query/fragment
    re.IGNORECASE,
)

HTTPS_CHECK_RE = re.compile(
  r'^https?://',
  re.IGNORECASE
)

FILE = os.environ.get("FILE") or "short_urls.json"

def is_url(text: str) -> bool:
  """Check the given text with URL Regex code. Return True if its a match."""
  
  # check if text is string
  if not isinstance(text, str):
    return False
  
  return bool(URL_RE.match(text.strip()))


def create_short_url(count: int = 4) -> str:
  """Generate random characters as short URL. Recieves characters count as argument"""
  urls = load_urls()
  # Create a character pool with all letters and digits
  char_pool = string.ascii_letters + string.digits
  
  # choose random characters
  # Try generating random code 10 times in order to prevent collisions
  for _ in range(10):
    code = "".join((secrets.choice(char_pool) for _ in range(count)))
    if code not in urls:
      return code
  
  raise HTTPException(status_code=500, detail="Could not generate a unique code")


def add_http_scheme(url: str) -> str:
  """Adds HTTPS to raw URL. Returns original URL if it has it's own scheme"""
  if bool(HTTPS_CHECK_RE.match(url)):
    return url
  else:
    return "https://" + url

def load_urls() -> dict:
  """Load all short urls in JSON file"""
  if not os.path.exists(FILE):
    return {}
  try:
    with open(FILE, 'r') as f:
      return json.load(f)
  except (json.JSONDecodeError, OSError):
    logger.exception("Failed to load %s", FILE)
    raise

def save_url(short: str, long: str) -> None:
  """Save a URL to JSON file"""
  urls = load_urls()
  urls[short] = long
  # Use temporary file for writing URLs
  tmp = FILE + ".tmp"
  try:
    with open(tmp, 'w', encoding="utf-8") as f:
      json.dump(urls, f, indent=2, ensure_ascii=False)
  except OSError:
    logger.exception("Failed to save %s", FILE)
    raise
    
  # Replace temp file with original
  os.replace(tmp, FILE)
    
def get_url(short: str) -> str | None:
  """Takes short URL and returns long URL. None if URL doesn't exist"""
  url = load_urls().get(short)
  
  if url:
    url = add_http_scheme(url=url)
    
  return url
