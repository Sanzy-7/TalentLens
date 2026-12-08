# TalentLens — Resume Screening Assistant

A responsive resume-screening prototype for the VIBE CODE 1.0 web development challenge.

TalentLens compares a job description with candidate resume text, highlights matching and not-yet-detected skills, shows supporting evidence, and exports a CSV summary for human review.

## Quick start

1. Download or clone this repository.
2. Open `index.html` in Chrome or Edge.
3. Click **Try sample demo** to explore the application.

For PDF and DOCX extraction, an internet connection is needed because the browser libraries are loaded from CDNs. TXT files can be tested directly.

### Optional Flask local server

Requires Python 3.10+.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000.

## Test with sample files

The `sample-data/` folder contains a fictional Python Developer job description and a fictional sample resume.

1. Paste the job description into the Job description field.
2. Upload the sample resume TXT file.
3. Click **Analyse candidates**.
4. Click **Inspect evidence** to see detected text evidence.
5. Try **Export CSV**.

All sample names, contact details, organisations and experience are fictional placeholders.

## Current implementation

- Responsive recruiter dashboard
- Job description input
- TXT, PDF and DOCX resume text extraction
- Skill matching using keywords and a small synonym map
- Basic experience phrase detection
- Candidate comparison and sorting
- Evidence inspection
- CSV export
- Fairness, privacy and limitations information

## Technical transparency

The current matching engine is a local keyword/synonym matching prototype with basic experience-signal extraction. It is **not yet connected to an LLM or a trained machine-learning model**. Scores are approximate text-alignment indicators, not probabilities of job performance or hiring recommendations.

PDF and DOCX parsing libraries are loaded from CDNs. The optional Flask app only serves the static frontend; it is not an AI backend.

## Responsible use

- Use job-related criteria only.
- Do not score or filter candidates using protected or sensitive personal traits.
- A missing keyword does not prove a candidate lacks a skill.
- Review the original resume and verify evidence manually.
- Do not make hiring or rejection decisions based solely on the score.
- Use fictional or permission-approved data in public demonstrations.

## Suggested team contributions

- Frontend and UI/UX
- Resume parsing
- Matching logic and skill taxonomy
- Testing and responsible-AI review
- Documentation and presentation

## Project structure

```text
TalentLens/
├── index.html
├── app.py
├── requirements.txt
├── README.md
├── EASY_USER_GUIDE.md
├── .gitignore
└── sample-data/
    ├── Sample_Job_Description_Python_Developer.txt
    ├── Sample_Resume_Riya_Sharma.txt
    └── HOW_TO_TEST.txt
```
