# CAI Connect – AI Innovation & Engagement Hub

A Streamlit dashboard created for the MCA411-2 Python Programming CIA 3 assignment.

## Features
- Multi-section sidebar navigation, including a dedicated Upcoming Events page
- CAI overview, vision, mission, strategic pillars and functions
- Searchable and filterable event/workshop catalogue
- Add events through a form and save them permanently in SQLite
- Upload an optional event poster and event photograph (PNG, JPG, JPEG or WEBP; max 8 MB each); files are saved in `event_uploads/` and their paths are stored in SQLite
- Display uploaded event media in the Events page, recent-event area on Home and Upcoming Events page
- Upcoming Events page combines future event records saved in SQLite with future programme entries from the supplied IBM / CAI training plan, with clear source/verification notes
- View and delete event records from the SQLite database
- Import an events CSV into SQLite and download filtered event data
- IBM Watson AI Academic Training Plan view (dates are reproduced from supplied material)
- Featured CAI projects and innovation initiatives
- Collaborator / industry-connect directory
- CAI team listing and separate media galleries for posters/brochures and human activity photographs
- Interactive Plotly analytics
- Responsive Streamlit layout, custom CSS transitions, animated hero glow and metric-card hover effects

## Project structure
```text
CAI_Connect_Dashboard/
├── app.py
├── cai_connect.db          # SQLite database, preloaded with the starter event catalogue
├── event_uploads/          # Event posters and photographs uploaded through the app
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
├── assets/
│   └── supplied CAI / CHRIST logos, posters, brochures and photographs
└── data/
    ├── events.csv          # Starter data used to initialise a fresh database
    ├── projects.csv
    ├── collaborators.csv
    └── training_plan.csv
```

## Run locally (Windows / VS Code)
1. Extract the ZIP file.
2. Open the `CAI_Connect_Dashboard` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:
   ```powershell
   py -m venv .venv
   ```
5. Activate it:
   ```powershell
   .venv\\Scripts\\Activate.ps1
   ```
   If PowerShell blocks activation, run this once in the current terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .venv\\Scripts\\Activate.ps1
   ```
6. Install libraries:
   ```powershell
   pip install -r requirements.txt
   ```
7. Start Streamlit:
   ```powershell
   streamlit run app.py
   ```
8. Streamlit opens the dashboard in your browser, usually at `http://localhost:8501`.

## How event storage works
- The app uses Python's built-in `sqlite3` module and the `cai_connect.db` SQLite database.
- Each event can have an optional poster and event photograph. The image files are saved under `event_uploads/`; the relative file paths are stored in the event row in SQLite. Allowed formats are PNG, JPG, JPEG and WEBP, with an 8 MB limit per image.
- When an event is deleted, its uploaded media files are also removed from `event_uploads/`.
- The database is included and preloaded with the starter event records.
- When you add an event in **Events & Workshops**, the app inserts it into SQLite. The page reloads and reads the updated database, so the new event appears in the event catalogue, Home recent records and Analytics.
- You can also delete an event from the database using **Manage / delete an event**.
- The CSV import feature replaces the event catalogue in SQLite after you explicitly press the import button.
- If the database file is missing or has no event rows, the app creates the table and seeds it from `data/events.csv`.

**Important deployment note:** SQLite and the `event_uploads/` folder are suitable for this CIA project and local VS Code demonstration. Streamlit Community Cloud's local file storage is not a managed persistent database or file store; database writes and uploaded images may not be reliable across app restarts, redeployments or multiple instances. For dependable online persistence, use a hosted database (such as PostgreSQL) plus object storage for images. Keep backups of `cai_connect.db` and `event_uploads/`.

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository (for example, `CAI-Connect-Dashboard`).
2. Upload the complete contents of this folder; do not upload only `app.py`.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app**, select your repository, branch and `app.py` as the main file.
5. Deploy. Keep `requirements.txt`, `cai_connect.db`, `data/`, `assets/` and `.streamlit/config.toml` in the repository.
6. Test the public URL in an incognito window before submitting it.

## Other data files
- `projects.csv`: name, area, summary, stage, source
- `collaborators.csv`: name, type, note
- `training_plan.csv`: start, end, title, audience, level, fee_inr, capacity, source

Keep source information with every record. For current programmes, confirm dates, registration status, fees and availability with CAI before publishing.

## Data provenance and limitations
This dashboard combines official CAI website content and the CAI internship materials supplied for this project, including activity reports, meeting minutes, work diary, IBM Watson AI Academic Training Plan, brochures, posters and photographs. The dashboard is not connected to a live CAI registration system or official university database. Its charts describe the records available in this project, not official university totals, attendance figures, impact indicators or real-time registrations. Confirm current programme details with CAI before publishing. Images were included from materials supplied for this project; confirm permission before public redistribution.

## Viva quick explanation
**Problem:** CAI information such as events, research projects, partners and learning activities is spread across different web pages and media materials.

**Solution:** CAI Connect organises those details in one interactive Streamlit application with separate navigation sections, filters, search, visual analytics and downloadable data.

**Python concepts used:** Streamlit page configuration and widgets, file uploaders, Pandas data loading/filtering/grouping, Plotly charts, pathlib file handling, SQLite database operations (create, insert, select, delete and schema migration), image file handling, date filtering for upcoming programmes, CSV import/export and custom CSS animations.

**Innovation:** The dashboard transforms a collection of CAI information into an explorable engagement hub. It also supports adding and managing event records through a persistent local SQLite database rather than keeping new entries only in a temporary browser session.

**Real-time clarification:** The application updates immediately when a user adds a record, but it does not automatically fetch live events from CAI systems. Its data is locally managed.

## Official references
- https://christuniversity.in/center/C/Centre-for-Artificial-Intelligence
- https://christuniversity.in/center/C/CFAIL/projects-and-research
- https://christuniversity.in/center/C/CFAIL/contact-us


## CAI logo treatment
The sidebar uses the original supplied `assets/cai_logo.png` artwork without redesign, recoloring, cropping or changing its proportions. A white background is composited behind the original transparent logo pixels in `assets/cai_logo_white_background.png` for legibility on the navy sidebar.

## Latest presentation refinements
- The CAI workshop brochure is shown in Events & Workshops rather than on the Home page.
- Upcoming programme cards show the matching Watson HackLabs poster only for Watson HackLabs. Other programmes have no poster image unless a matching poster is uploaded; no generic poster is reused.
- The Mathematical Foundations of AI & ML Workshop dated 28 November 2026 is marked Completed based on the project owner's confirmation, so it is not shown as upcoming.
- The collaborator display photograph is tightly cropped around the partner-logo panels and lightly enhanced for contrast, colour and sharpness. The original image remains in the assets folder.

## Collaborator list scope
The Collaborators page is restricted to the ten names/logos visible in the collaborator display photograph supplied by the project owner: Hewlett Packard Enterprise, IBM, watsonx, AWS, Google for Education, Gemini, NVIDIA, Salesforce, Oracle Academy and Infosys Springboard. No additional organisations are inferred or added from other materials.

## Workshop and branding refinements (28 November 2026)
- The supplied `cai_brochure.png` is correctly identified as the **AI for Educators: Teaching in the Age of Agentic AI** workshop brochure, held on **23–24 September 2026**. It was organised by the Centre for Artificial Intelligence and the Centre for Education Beyond Curriculum (CEDBEC), CHRIST University. It is shown as a past workshop archive, not an upcoming event.
- The workshop is also recorded in SQLite and `data/events.csv` with status `Completed` and start date `2026-09-23`.
- The Home page displays the supplied CHRIST University logo and the supplied CUCS (CHRIST University Computer Science) logo.
- The Home page includes an interactive Streamlit photo slider to browse supplied CAI hands-on workshop and bootcamp photographs.
- Activity photograph captions identify the visible sessions as hands-on workshop activity, facilitators and participants rather than generic classroom activity.
- Collaborator descriptions are short neutral explanations of the organisations/platforms shown in the supplied partner-wall photograph. They do not claim an independently verified formal CAI partnership.

## Final Home branding and brochure placement update
- Removed the AI for Educators workshop brochure and its featured-workshop block from Events & Workshops to avoid duplication.
- Kept the original brochure in People & Gallery → Posters, brochures & event moments.
- Reordered the Home page branding strip to CAI on the left, CUCS in the middle, and CHRIST University on the right.

## CAI premises slider and leadership update
- Removed the CAI logo from the Home-page branding strip; the sidebar CAI logo remains unchanged.
- Moved the supplied CUCS logo to the leftmost position in the Home-page branding strip.
- Kept the CHRIST University logo at the top-right of the Home-page branding strip.
- Replaced the Home-page photo slider with five photographs supplied by the user: CAI entrance, reception, meeting room, discussion room and computer laboratory.
- Added Dr Naived George Eapen below Dr Helan K Joy in the CAI leadership list with the role "Core Member – Bangalore Central Campus".

## Date, slider-size and logo-alignment refinement
- Corrected the Mathematical Foundations of AI & ML Workshop to 19–20 November 2026 (start date stored as 2026-11-19) and retained Completed status in both SQLite and the starter CSV.
- Reduced the Home-page CAI photo slider image to a centered 480px display rather than expanding across the page.
- Created matching-size white logo canvases for CUCS and CHRIST so they align consistently in the Home-page header. The sidebar CAI logo remains unchanged.
