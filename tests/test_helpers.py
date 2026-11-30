import json
import string

import pytest

import helpers

# is_url
@pytest.mark.parametrize("text", [
    "https://google.com",
    "http://google.com",
    "google.com",                                    # scheme optional
    "https://sub.domain.co.uk/path?q=1#frag",
    "example.com:8080/x",
    "  https://google.com  ",
])
def test_is_url_accepts(text):
  assert helpers.is_url(text) is True

  
@pytest.mark.parametrize("text", [
    "", "   ",
    "not a url",
    "javascript:alert(1)",                           # XSS-ish scheme
    "ftp://files.example.com",                       # wrong scheme
    "https://",                                      # no host
    "http://.com",                                   # empty label
    None, 123,  
])
def test_is_url_rejects(text):
  assert helpers.is_url(text) is False
  
  
# Add http scheme

@pytest.mark.parametrize("url, expected", [
    ("https://google.com", "https://google.com"),
    ("http://google.com",  "http://google.com"),
    ("HTTPS://google.com", "HTTPS://google.com"),    # case-insensitive check
    ("google.com",         "https://google.com"),
    ("sub.example.co.uk/path", "https://sub.example.co.uk/path"), 
])
def test_add_http_scheme(url, expected):
  assert helpers.add_http_scheme(url) == expected
  
# create short url
def test_create_short_code_avoids_existing(url_file):
  helpers.save_url("aaaa", "https://a.com")
  code = helpers.create_short_url(7)
  assert code not in helpers.load_urls()
  assert len(code) == 7