# Image Pipeline API

A FastAPI-based microservice for image processing. Upload images, process them asynchronously in the background, and track job status via REST API.

---

## 🚀 Features

* **Upload API** – Upload images via `/images/upload`
* **Background Jobs** – Queue system to process images asynchronously
* **Image Processing** – Automatically:

  * Resize (max 800x800)
  * Generate thumbnail (150x150)
  * Add watermark text
* **Job Tracking** – Check status of jobs with `/jobs/{id}`
* **Health Check** – `/health` endpoint to verify service status

---

## 🛠 Tech Stack

* [FastAPI](https://fastapi.tiangolo.com/) – API framework
* [SQLAlchemy (async)](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html) – Database ORM
* [SQLite](https://www.sqlite.org/) – Default local database
* [Docker](https://www.docker.com/) + Docker Compose – Deployment ready
* [Pillow (PIL)](https://pillow.readthedocs.io/) – Image processing

---

## 📂 Project Structure

```
image-pipeline-api/
│── app/
│   ├── main.py          # FastAPI entry point
│   ├── models.py        # Database models (Job, Image)
│   ├── db.py            # Database session setup
│   ├── routes/
│   │   ├── images.py    # Image upload API
│   │   └── jobs.py      # Job status API
│   ├── processing.py    # Image resize, thumbnail, watermark logic
│   ├── working_loop.py  # Background worker loop
│   └── ...
│
├── storage/             # Image storage (ignored in git)
├── tests/               # Test cases
├── Dockerfile           # Container setup
├── docker-compose.yml   # Multi-service orchestration
├── pyproject.toml       # Python dependencies
└── README.md
```

---

## ⚡ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/mudassirejaz-art/image-pipeline-api.git
cd image-pipeline-api
```

### 2. Setup with Docker

```bash
docker-compose up --build
```

### 3. Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run FastAPI app
uvicorn app.main:app --reload
```

### 4. API Docs

Visit Swagger UI after running the server:

```
http://127.0.0.1:8000/docs
```

---

## 📡 Example API Usage

### Upload an Image

```bash
curl -X POST "http://127.0.0.1:8000/images/upload" \
  -F "file=@example.jpg"
```

Response:

```json
{
  "image_id": 1,
  "job_id": 1,
  "job_status": "queued"
}
```

### Check Job Status

```bash
curl http://127.0.0.1:8000/jobs/1
```

Response:

```json
{
  "id": 1,
  "image_id": 1,
  "status": "done",
  "progress": 100,
  "error": null
}
```

### Health Check

```bash
curl http://127.0.0.1:8000/health
```

Response:

```json
{"status": "ok"}
```

---

## 🧰 Notes

* `storage/` and `app.db` are ignored in Git (see `.gitignore`)
* Jobs are processed in background with an async worker loop
* Watermarked, resized, and thumbnail versions are stored under `storage/`

---

## 📜 License

MIT License © 2025 Mudassir Ejaz
