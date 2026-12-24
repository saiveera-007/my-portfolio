# Sai Veeraballe's Portfolio

A student portfolio and résumé featuring my competitive programming interests, education, and projects.

## Live site

[Visit the portfolio](https://sai-veeraballe-cp-portfolio.vercel.app) · [View résumé](https://sai-veeraballe-cp-portfolio.vercel.app/resume.html)

## Projects

- [OceanSteel AI](https://github.com/saiveera-007/oceansteel-ai) — Smart India Hackathon team project
- [Digital Detective](https://github.com/saiveera-007/digital_detective_8045) — Diwali independent learning assignment

## Run locally

From the repository root, run:

```bash
python3 -m http.server 8000
```

Open http://localhost:8000 in your browser.

## Edit the content

Update `profile.js` to change the education, skills, summary, and project descriptions. The portfolio and résumé page read from this file.

To regenerate the downloadable PDF after editing the profile, install ReportLab and run the included script.

```bash
python3 -m pip install reportlab
python3 scripts/generate_resume.py
```

The site uses plain HTML, CSS, and JavaScript and can be hosted as a static site on Vercel.
