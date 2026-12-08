# TalentLens — Easy User Guide & Competition Explanation

## 1. What is TalentLens?

TalentLens is a resume-screening helper for recruiters. A recruiter gives it:
- one job description (what the company needs), and
- resumes from people who applied.

The app compares the job-related skills mentioned in the job description with the words and information it can read in each resume. It then shows useful information for a human recruiter to review.

**One-line explanation for judges:**  
"TalentLens helps recruiters compare resumes with a job description, see relevant skill evidence, and organise candidates for fair human review."

## 2. How to use the website — beginner steps

### First: Open the website
- Open `index.html` in Chrome or Edge.
- Keep an internet connection available for PDF and DOCX reading libraries.
- The sample demo and TXT resume reading work locally in the browser.

### Easiest first run: try the demo
1. Open **Screening studio**.
2. Click **Try sample demo** (or **Load demo**).
3. The app fills in an example job description and three fictional sample resumes.
4. Candidate result cards appear.
5. Click **Inspect evidence** on a candidate to see why a skill was detected.
6. Try changing **Best alignment** to **Candidate name**.
7. Click **Export CSV** to download a spreadsheet-friendly summary.

The demo candidates are fictional examples. Do not present them as real applicants.

### To screen your own resumes
1. In **Job description**, paste the complete job description. Include the important skills, responsibilities and experience requirements.
2. Under **Add candidate resumes**, click the upload area.
3. Select one or more PDF, DOCX, TXT or Markdown resume files.
4. Check that the filenames appear below the upload area.
5. Click **Analyse candidates**.
6. Read the result cards. Check matching skills and skills not detected.
7. Click **Inspect evidence** and verify the text against the original resume.
8. Click **Export CSV** if you need a report.

If a PDF is scanned like a photograph, the text may not be extractable. Use a text-based PDF or a DOCX/TXT version for this prototype.

## 3. What each part of the screen means

- **Resumes analysed:** number of uploaded resumes that were compared.
- **Strong alignment:** number of resumes with an estimated score of 70% or higher. This is only a display grouping, not a pass mark.
- **Average alignment:** average of the estimated scores for this batch.
- **Skills detected:** number of distinct job-related skill terms extracted from the job description.
- **Matching skills:** role skills the system found in the resume text.
- **Not yet found:** role skills the system did not find. This does not prove the person lacks the skill.
- **Estimated alignment:** a rough matching indicator based on the terms found and a simple experience signal. It is not a probability, an objective measure of candidate quality, or a hiring recommendation.
- **Inspect evidence:** shows resume text lines where matching terms were found.
- **Export CSV:** downloads the current results as a CSV file that can be opened in Excel or Google Sheets.

## 4. How the matching works (plain English)

This current prototype:
1. Reads the job description.
2. Looks for skill terms it recognises (including a small synonym list such as JavaScript/JS and REST/API).
3. Reads the resume text.
4. Checks which role skills appear in each resume.
5. Looks for a simple "X years experience" phrase.
6. Calculates a rough alignment score and displays evidence.

The displayed score uses matching skills as the main part (85%) and the simple experience signal as the remaining part (15%). When no experience requirement is written in the job description, the experience part uses a neutral placeholder value. This is a basic demonstration formula, not a validated hiring metric.

**Be honest:** this version is an explainable keyword/synonym-matching prototype. It does not yet call an LLM or use a trained AI model. Do not tell judges that it uses ChatGPT, deep learning or a trained NLP model unless your team adds and tests that integration.

## 5. What makes the project responsible?

- The prototype processes resume text in the user's browser; it does not save a candidate database.
- It is designed to show information for human review, not make hiring decisions.
- Use job-related requirements only.
- Never use age, gender, religion, caste, disability, ethnicity, a photograph or other protected/sensitive traits to score people.
- A missing keyword can be a wording or file-reading issue. Review the original resume.
- Use fictional resumes for public demos unless you have permission to use real candidate data.

## 6. What to say during the live demonstration

**Opening (15 seconds):**  
"Recruiters often receive many resumes for one role. It takes time to compare each resume with the job requirements. TalentLens organises this first review by highlighting role-related skills and evidence."

**Demo (60–90 seconds):**  
"First, I add the job description. Next, I upload resumes. I click Analyse candidates. The dashboard shows the estimated alignment, skills found and skills not yet detected. I can inspect evidence to see where the skill appears in the resume, and export a CSV summary."

**Responsible AI (15 seconds):**  
"TalentLens does not reject candidates. It supports a human reviewer. A missing keyword is not proof that someone lacks a skill, and every result must be checked against the original resume."

**Honest technical explanation:**  
"Our current prototype uses local keyword and synonym matching with a simple experience signal. Our next development step is semantic matching with a properly secured AI service and evidence-grounded outputs."

## 7. Likely judge questions and simple answers

**Q: Is it fully AI-powered right now?**  
A: "This working prototype currently uses local keyword and synonym matching. It is a foundation for a future semantic AI integration; we do not claim an LLM is connected yet."

**Q: Why is the score not a final hiring decision?**  
A: "A resume may use different words for the same skill, and text extraction can miss information. A human must check the context and original document."

**Q: What happens if a candidate has a skill but the system doesn't detect it?**  
A: "It appears under 'Not yet found'. That label means the phrase was not detected, not that the person lacks the skill."

**Q: Is candidate data uploaded?**  
A: "The prototype processes files in the browser and does not send them to a TalentLens server. The PDF and DOCX reading libraries are loaded from CDNs."

**Q: What would you build next?**  
A: "Semantic skill matching, stronger resume parsing, OCR for scanned PDFs, secure AI integration, test coverage and a reviewer audit trail."

## 8. Team checklist before presenting

- [ ] Test the website on the actual presentation laptop.
- [ ] Keep the demo resumes ready or use the built-in demo.
- [ ] Check that PDF/DOCX parsing libraries load if you plan to show those formats.
- [ ] Test one TXT resume as a fallback.
- [ ] Test Inspect evidence.
- [ ] Test CSV export.
- [ ] Prepare a short explanation of the matching formula and limitations.
- [ ] Use only fictional or permission-approved candidate data.
- [ ] Do not claim features that are not implemented.

## 9. Project folder

- `index.html` — the website.
- `app.py` — optional tiny Flask server to serve the website locally.
- `requirements.txt` — Flask dependency.
- `README.md` — technical setup and project notes.
- `EASY_USER_GUIDE.md` — this beginner guide.
