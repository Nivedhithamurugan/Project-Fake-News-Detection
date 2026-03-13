# Fake News Project — Notes

This project is a small Flask app that classifies news text as REAL or FAKE using a trained sklearn model.

The web interface and API accept **only pasted text**; URL fetching and image uploads have been removed, simplifying the codebase.

Quick setup (Windows PowerShell):
```powershell
python -m pip install -r requirements.txt
```

Run the app:
```powershell
python app.py
```

Notes and next steps
- The focus is on text-only news; all URL scraping and image/OCR code has been removed.
