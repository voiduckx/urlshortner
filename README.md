# 🔗 URL Shortener

A lightweight URL shortening service built with **FastAPI**. It allows users to convert long URLs into short, shareable links and automatically redirects visitors to their original destinations.

**🌐 Live Demo:** [Try it here](https://urlshortner-8vzw.onrender.com)

**📦 Repository:** [GitHub](https://github.com/voiduckx/urlshortner)

---

## Features

- **URL Shortening:** Generate short, unique identifiers for long URLs.
- **URL Validation:** Validate submitted URLs before processing them.
- **Automatic Redirection:** Redirect visitors to the original URL using HTTP redirects.
- **Persistent Storage:** Store URL mappings in a local JSON file.
- **Collision Handling:** Check generated identifiers against existing records to avoid duplicates.
- **Configurable Short Codes:** Customize the generated short URL length through environment variables.
- **Logging:** Record URL creation, successful redirects, invalid submissions, and missing URLs.
- **Health Check:** Dedicated endpoint for application health monitoring.
- **Error Handling:** Handle invalid URLs and unknown short codes with appropriate HTTP status codes.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend framework |
| Uvicorn | ASGI server |
| Jinja2 | HTML templating |
| JSON | Data persistence |
| Pytest | Testing |

## Getting Started

Follow these steps to run the project locally.

### Prerequisites

- Python 3.10+
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/voiduckx/urlshortner.git
cd urlshortner
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables (Optional)

Create a `.env` file in the project root:

```env
SHORT_URL_CHAR_COUNT=4
FILE=short_urls.json
```

| Variable | Description | Default |
|---|---|---|
| `SHORT_URL_CHAR_COUNT` | Number of characters in generated short codes | `4` |
| `FILE` | JSON file used to store URL mappings | `short_urls.json` |

### 5. Run the application

```bash
uvicorn main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Display the URL shortening interface |
| `POST` | `/shortner` | Validate and shorten a submitted URL |
| `GET` | `/{short_url}` | Redirect to the original URL |
| `GET` | `/health` | Check application health |

### Health Check

Send a GET request to `/health`:

```http
GET /health
```

Response:

```json
{
  "status": "ok"
}
```

## How It Works

1. A user submits a URL through the web interface.
2. The application validates the submitted URL.
3. A random identifier is generated using Python's `secrets` module.
4. The identifier is checked against existing records to prevent collisions.
5. The identifier and original URL are stored in a JSON file.
6. The generated short URL is displayed to the user.
7. When someone visits the short URL, the application retrieves the original URL and redirects them.

## Project Structure

```text
urlshortner/
│
├── main.py              # FastAPI application and routes
├── helpers.py           # URL validation, generation and storage logic
├── requirements.txt     # Project dependencies
│
├── templates/
│   └── index.html       # URL shortening interface
│
├── tests/               # Automated tests
│
├── .gitignore
└── README.md
```

## Configuration & Storage

URL mappings are stored locally in a JSON file. The storage location can be customized through the `FILE` environment variable.

The application creates the storage file automatically when needed.

**Note:** This project uses file-based storage rather than a database. For production deployments, persistent disk storage is required to retain URL mappings across application restarts and redeployments.

---

## License

This project is open-source and available under the [MIT License](LICENSE).
