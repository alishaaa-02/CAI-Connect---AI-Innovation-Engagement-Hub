# CAI Connect – AI Innovation & Engagement Hub

<p align="center">
  <strong>A Digital Hub for AI Innovation, Research, Events & Industry Engagement</strong>
</p>

<p align="center">
  <a href="https://cai-connect-ai.streamlit.app/">🚀 View Live Dashboard</a>
</p>

---

## 🌐 Live Application

**CAI Connect:** https://cai-connect-ai.streamlit.app/

CAI Connect is an interactive dashboard developed using Python and Streamlit to showcase the activities, initiatives, workshops, research, projects and industry collaborations of the Centre for Artificial Intelligence (CAI), CHRIST (Deemed to be University).

The platform provides a centralised interface to explore CAI's academic and industry engagement activities, view event information, discover initiatives and manage event records through an SQLite database.

## 🎯 Project Objectives

- Provide a centralised digital platform for CAI activities and initiatives.
- Showcase workshops, training programmes and academic events.
- Present AI projects, research initiatives and innovation activities.
- Highlight industry collaborators and institutional partnerships.
- Maintain event information using an SQLite database.
- Provide interactive visualisations and analytics for exploring activity records.

## ✨ Key Features

### 1. Home Dashboard
- Overview of the Centre for Artificial Intelligence.
- CAI, CHRIST University and CUCS branding.
- Key activity statistics and highlights.
- Interactive image slider featuring CAI infrastructure and facilities.

### 2. About CAI
- Information about the Centre for Artificial Intelligence.
- Vision, focus areas and academic initiatives.
- CAI leadership and institutional information.

### 3. Upcoming Events
- Display of upcoming programmes and workshops.
- Event dates and short descriptions.
- Event-specific posters wherever available.

### 4. Events & Workshops
- Catalogue of CAI workshops, bootcamps and training programmes.
- Event descriptions and programme highlights.
- Information about past activities and initiatives.

### 5. Projects & Research
- Overview of AI projects and research initiatives.
- Featured innovation programmes.
- Research and academic engagement information.

### 6. Collaborators
- Industry and institutional collaborators featured in the supplied CAI materials.
- Information about the organisations and their connection with CAI.

### 7. People & Gallery
- Photographs of workshops and hands-on sessions.
- Event moments and participant photographs.
- Posters, brochures and event-related materials.

### 8. Analytics Dashboard
- Interactive charts and visualisations.
- Event category and activity analysis.
- Filters for exploring available records.
- Summary statistics based on the curated project dataset.

### 9. Explore & Resources
- Additional information and useful CAI-related resources.
- Links to relevant institutional and external resources.

### 10. Event Management with SQLite
- Add new events through an interactive form.
- Store event details in an SQLite database.
- Upload and associate event posters.
- Display newly added event records in the dashboard.
- Maintain event information for future reference.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard development |
| SQLite | Database management |
| Pandas | Data processing and manipulation |
| Plotly | Interactive data visualisations |
| Matplotlib / Seaborn | Data visualisation |
| Pillow (PIL) | Image processing |
| Git & GitHub | Version control and project hosting |
| Streamlit Community Cloud | Application deployment |

## 📂 Project Structure

```text
CAI_Connect_Dashboard/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   ├── CAI logo and institutional logos
│   ├── CAI photographs
│   ├── Event posters
│   └── Gallery images
│
├── data/
│   └── Project datasets
│
├── event_uploads/
│   └── Uploaded event posters
│
├── app.py
├── cai_connect.db
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

Follow these steps to run CAI Connect locally.

### Prerequisites

- Python 3.10 or above (subject to dependency compatibility)
- Visual Studio Code
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/alishaaa-02/CAI-Connect---AI-Innovation-Engagement-Hub.git
```

### Step 2: Navigate to the Project Directory

```bash
cd CAI_Connect_Dashboard
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The dashboard will open in your default browser, usually at:

```text
http://localhost:8501
```

## 🗄️ Database

CAI Connect uses **SQLite** for storing event information.

Database file: `cai_connect.db`

The database supports:
- Event record creation.
- Storage of event details.
- Retrieval and display of stored records.
- Integration with the Streamlit dashboard.

Uploaded event posters are maintained separately in the `event_uploads` directory.

**Note:** The deployed application uses local file-based storage. Persistence of changes across cloud restarts or redeployments is not guaranteed.

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud** and connected to the GitHub repository.

**Live Dashboard:** https://cai-connect-ai.streamlit.app/

## 🏛️ About the Institution

**Centre for Artificial Intelligence (CAI)**  
CHRIST (Deemed to be University)  
Bangalore Central Campus, Bengaluru, India.

Official Website: https://christuniversity.in/center/C/Centre-for-Artificial-Intelligence

## 👩‍💻 Developed By

**Alisha Verma**

Master of Computer Applications (MCA)  
CHRIST (Deemed to be University)

**Project:** CAI Connect – AI Innovation & Engagement Hub

**Academic Purpose:** Python Programming CIA Project

---

<p align="center">
  <strong>CAI Connect – Connecting AI Innovation, Research, Learning & Industry.</strong>
</p>
