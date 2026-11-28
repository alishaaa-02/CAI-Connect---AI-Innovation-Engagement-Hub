# CAI Connect – AI Innovation & Engagement Hub

An interactive Streamlit-based dashboard developed for the **MCA Python Programming CIA 3** assignment at CHRIST (Deemed to be University).

CAI Connect is designed to bring the Centre for Artificial Intelligence (CAI) ecosystem into one digital platform, providing an organised view of its activities, workshops, events, research initiatives, collaborators and learning opportunities.

---

## Project Overview

The Centre for Artificial Intelligence at CHRIST University promotes AI education, interdisciplinary research, responsible AI practices and industry collaboration.

CAI Connect provides an interactive interface to explore this ecosystem through multiple sections, visual analytics, event management and a local database.

## Key Features

### 1. Interactive Dashboard
- Home page with an overview of CAI and its initiatives.
- Interactive image slider featuring photographs of CAI facilities.
- CHRIST University and CUCS branding.
- Dashboard metrics and activity summaries.
- Customised interface with CSS animations and hover effects.

### 2. About CAI
- Overview of the Centre for Artificial Intelligence.
- Vision, mission, objectives and strategic focus areas.
- CAI leadership information.
- Details about its academic and research initiatives.

### 3. Upcoming Events
- Dedicated section for upcoming programmes and workshops.
- Event dates, descriptions and available posters.
- Separate handling of completed and upcoming events.
- Programme information from the supplied CAI and IBM training materials.

### 4. Events & Workshops
- Searchable and filterable event catalogue.
- Add new events and workshops through an interactive form.
- Upload event posters and photographs.
- View and manage saved event records.
- Delete existing events.
- Import event information through CSV files.
- Download filtered event records.

### 5. Projects & Research
- Explore CAI projects and innovation initiatives.
- View project descriptions, research areas and development stages.

### 6. Collaborators
- Dedicated collaborator and industry-connect section.
- Displays the organisations and platforms visible in the supplied CAI collaborator photograph.
- Includes Hewlett Packard Enterprise, IBM, watsonx, AWS, Google for Education, Gemini, NVIDIA, Salesforce, Oracle Academy and Infosys Springboard.

### 7. People & Gallery
- CAI team and leadership information.
- Posters, brochures and event moments.
- Photographs of workshops, bootcamps and hands-on activities.
- Separate presentation of event posters and human activity photographs.

### 8. Analytics
- Interactive charts using Plotly.
- Event and workshop statistics.
- Visual representation of activity records.
- Data filtering and exploration.

### 9. Explore & Resources
- Additional CAI-related information and useful resources.
- Links to official university and CAI pages.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Dashboard development and UI |
| SQLite | Database management |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualisation |
| Matplotlib | Data visualisation |
| Pillow (PIL) | Image processing |
| CSS | Custom styling and animations |
| CSV | Structured data storage and exchange |

---

## Project Structure

```text
CAI_Connect_Dashboard/
│
├── app.py
├── cai_connect.db
├── requirements.txt
├── README.md
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   ├── CAI logo
│   ├── CHRIST and CUCS logos
│   ├── Event posters and brochures
│   └── CAI photographs
│
├── data/
│   ├── events.csv
│   ├── projects.csv
│   ├── collaborators.csv
│   └── training_plan.csv
│
└── event_uploads/
    └── Uploaded event posters and photographs
```

---

## Database Management

CAI Connect uses **SQLite** for persistent local event management.

The database file is named `cai_connect.db`.

### Database functionality

- Create and store event records.
- Retrieve saved events and display them on the dashboard.
- Update the dashboard when new events are added.
- Delete existing event records.
- Store uploaded poster and photograph paths.
- Import event records from CSV files.

### Event management workflow

1. Navigate to Events & Workshops.
2. Enter the event details through the form.
3. Upload an optional poster or photograph.
4. Submit the form.
5. The event details are stored in the SQLite database.
6. The updated event information becomes available across the relevant dashboard sections.

Uploaded images are stored separately in the `event_uploads/` directory, while their relative paths are maintained in SQLite.

Supported image formats: PNG, JPG, JPEG and WEBP.

Maximum upload size: 8 MB per image.

**Note:** SQLite is used for this academic project's local demonstration. Streamlit Community Cloud does not guarantee persistent local file storage across restarts or redeployments. A hosted database and object storage would be preferable for a production deployment.

---

## Installation & Execution

Follow these steps to run CAI Connect locally using VS Code.

### Prerequisites

- Python 3.10 or later
- Visual Studio Code
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### Step 2: Navigate to the project folder

```bash
cd CAI_Connect_Dashboard
```

### Step 3: Create a virtual environment

```bash
py -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the application

```bash
streamlit run app.py
```

The dashboard will open in your default browser, usually at:

```text
http://localhost:8501
```

---

## Data Sources & Accuracy

The dashboard has been developed using:
- Official CHRIST University Centre for Artificial Intelligence website.
- CAI brochures, posters and programme materials.
- CAI activity photographs and supplied documents.
- IBM Watson AI Academic Training Plan.
- Supplied project, collaborator and event information.

The dashboard is an academic information platform and is not directly connected to CAI's internal systems or a live university database.

The event catalogue, analytics and dashboard statistics represent the records included in this project. They should not be interpreted as official institutional totals.

Programme dates, registration details and availability should be confirmed with CAI before publication.

---

## Academic Concepts Demonstrated

This project demonstrates practical implementation of the following Python programming concepts:

- Functions and modular programming.
- Conditional statements and loops.
- Lists, dictionaries and data structures.
- Streamlit widgets and user interactions.
- File handling and image uploads.
- Exception handling and input validation.
- CSV file reading and writing.
- Pandas data manipulation.
- SQLite database operations.
- Data visualisation using Plotly.
- Date handling and filtering.
- Custom CSS integration.

---

## Future Enhancements

Potential improvements include:

- Integration with a hosted database.
- Live event updates from official CAI sources.
- User authentication and role-based access.
- Automated event notifications.
- Advanced research and project analytics.
- Event registration and participant management.

---

## Official References

- [CHRIST University – Centre for Artificial Intelligence](https://christuniversity.in/center/C/Centre-for-Artificial-Intelligence)
- [CHRIST University – Centre for Artificial Intelligence Projects & Research](https://christuniversity.in/center/C/CFAIL/projects-and-research)
- [CHRIST University – CAI Contact Information](https://christuniversity.in/center/C/CFAIL/contact-us)

---

## Project Information

**Project Name:** CAI Connect – AI Innovation & Engagement Hub

**Developed Using:** Python, Streamlit and SQLite

**Academic Programme:** Master of Computer Applications (MCA)

**Institution:** CHRIST (Deemed to be University), Bangalore Central Campus

**Purpose:** Python Programming CIA 3 Assignment

---

*CAI Connect – Connecting AI Innovation, Research, Learning and Engagement.*