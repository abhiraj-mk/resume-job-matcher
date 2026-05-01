# Resume → Job Matcher 🚀

A Python + Flask web app that reads your PDF resume (even image-based/designed ones) using OCR, extracts your skills automatically, and matches you to the best-fit job roles with a match score and skill gap analysis.

---

## Live Demo

> Run locally — see setup below

---

## Features

- 📄 **PDF Upload** — Drag & drop or browse to upload your resume
- 🔍 **Auto OCR** — Reads even image-based / visually designed PDFs using Tesseract
- 🧠 **Smart Skill Extraction** — Detects 50+ technical and soft skills automatically
- 📊 **Job Match Score** — Ranks job roles by % match with your resume
- ❌ **Skill Gap Analysis** — Shows exactly what skills you have and what's missing per role
- 🌑 **Clean Dark UI** — Built with vanilla HTML, CSS, and JavaScript

---

## Screenshots

![App Screenshot](screenshot.png)
---

## Tech Stack

| Layer    | Technology              |
|----------|-------------------------|
| Backend  | Python, Flask           |
| PDF Reading | PyPDF2 (text PDFs) |
| OCR      | Tesseract + pytesseract |
| PDF→Image | pdf2image + Poppler   |
| Frontend | HTML, CSS, JavaScript   |
| Data     | JSON                    |

---

## Project Structure

```
resume-job-matcher/
├── app.py              # Flask routes and API
├── resume_parser.py    # PDF text extraction + OCR fallback
├── matcher.py          # Skill extraction and job matching logic
├── jobs.json           # Job roles and required skills database
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Frontend UI
└── static/
    ├── style.css        # Dark theme styling
    └── main.js          # Frontend logic
```

---

## How to Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/resume-job-matcher.git
cd resume-job-matcher
```

### 2. Install Tesseract OCR
Download and install from:
👉 https://github.com/UB-Mannheim/tesseract/wiki

Default install path: `C:\Program Files\Tesseract-OCR\tesseract.exe`

### 3. Install Poppler
Download from:
👉 https://github.com/oschwartz10612/poppler-windows/releases

Extract it and note the `bin` folder path, e.g. `C:\poppler\Library\bin`

Add the `bin` folder to your system **PATH** environment variable.

### 4. Update paths in `resume_parser.py`
```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
POPPLER_PATH = r'C:\poppler\Library\bin'
```

### 5. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 6. Run the app
```bash
python app.py
```

### 7. Open in browser
```
http://127.0.0.1:5000
```

---

## How It Works

1. You upload a PDF resume
2. PyPDF2 tries to extract text normally (fast)
3. If less than 50 characters are found (image-based PDF), it automatically switches to **OCR** using Tesseract
4. Extracted text is scanned for 50+ known skills and their aliases
5. Each job in `jobs.json` is scored by skill overlap percentage
6. Results show matched skills ✓ and missing skills ✗ per role, ranked by score

---

## Adding More Jobs

Edit `jobs.json` to add custom job roles:

```json
{
  "role": "Your Role Name",
  "company_type": "Company Type",
  "skills": ["skill1", "skill2", "skill3"]
}
```

---

## Known Limitations

- OCR accuracy depends on resume design and font clarity
- Skills must match the predefined list in `matcher.py`
- Tesseract and Poppler must be installed separately (not pip installable)

---

## Future Improvements

- [ ] NLP-based skill extraction using spaCy
- [ ] Live job listings via LinkedIn / Indeed API
- [ ] AI-powered resume improvement suggestions
- [ ] User accounts to save match history
- [ ] Export results as a PDF report
- [ ] Deploy online (Render / Railway / Heroku)

---

## Author

Built by Abhiraj Sinha
- GitHub: [abhiraj-mk](https://github.com/abhiraj-mk)

---

## License

MIT License — free to fork, modify, and use.
