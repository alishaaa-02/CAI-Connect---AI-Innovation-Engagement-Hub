import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import date
from PIL import Image
import sqlite3
import uuid

# ----------------------------- Configuration -----------------------------
st.set_page_config(
    page_title="CAI Connect | AI Innovation & Engagement Hub",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
DATA = ROOT / "data"
DB_PATH = ROOT / "cai_connect.db"
UPLOADS = ROOT / "event_uploads"
UPLOADS.mkdir(exist_ok=True)

# SQLite database: the CSV is used only to seed the database on first launch.
def get_connection():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                title TEXT NOT NULL,
                type TEXT NOT NULL,
                campus TEXT,
                collaboration TEXT,
                description TEXT,
                status TEXT,
                source TEXT,
                poster_path TEXT DEFAULT '',
                photo_path TEXT DEFAULT ''
            )
        """)
        # Migrate databases created by the earlier SQLite edition.
        existing_columns = {row[1] for row in conn.execute("PRAGMA table_info(events)").fetchall()}
        if "poster_path" not in existing_columns:
            conn.execute("ALTER TABLE events ADD COLUMN poster_path TEXT DEFAULT ''")
        if "photo_path" not in existing_columns:
            conn.execute("ALTER TABLE events ADD COLUMN photo_path TEXT DEFAULT ''")
        count = conn.execute("SELECT COUNT(*) FROM events").fetchone()[0]
        if count == 0:
            seed_path = DATA / "events.csv"
            if seed_path.exists():
                seed = pd.read_csv(seed_path).fillna("")
                rows = [tuple(str(row.get(c, "")) for c in
                        ["date","title","type","campus","collaboration","description","status","source"])
                        for _, row in seed.iterrows()]
                conn.executemany("""
                    INSERT INTO events
                    (date,title,type,campus,collaboration,description,status,source)
                    VALUES (?,?,?,?,?,?,?,?)
                """, rows)
        conn.commit()

def read_events_db():
    with get_connection() as conn:
        return pd.read_sql_query("SELECT * FROM events ORDER BY date DESC, id DESC", conn)

def add_event_db(record):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO events
            (date,title,type,campus,collaboration,description,status,source,poster_path,photo_path)
            VALUES (?,?,?,?,?,?,?,?,?,?)
        """, tuple(record.get(c, "") for c in
                   ["date","title","type","campus","collaboration","description","status","source","poster_path","photo_path"]))
        conn.commit()

def delete_event_db(event_id):
    with get_connection() as conn:
        row = conn.execute("SELECT poster_path, photo_path FROM events WHERE id = ?", (int(event_id),)).fetchone()
        conn.execute("DELETE FROM events WHERE id = ?", (int(event_id),))
        conn.commit()
    if row:
        for stored_path in row:
            if stored_path:
                candidate = ROOT / stored_path
                if candidate.exists() and UPLOADS in candidate.parents:
                    candidate.unlink()

def replace_events_db(frame):
    cols = ["date","title","type","campus","collaboration","description","status","source","poster_path","photo_path"]
    clean = frame.copy()
    for col in cols:
        if col not in clean.columns:
            clean[col] = ""
    clean = clean[cols].fillna("")
    with get_connection() as conn:
        conn.execute("DELETE FROM events")
        conn.executemany("""
            INSERT INTO events
            (date,title,type,campus,collaboration,description,status,source,poster_path,photo_path)
            VALUES (?,?,?,?,?,?,?,?,?,?)
        """, [tuple(str(row[c]) for c in cols) for _, row in clean.iterrows()])
        conn.commit()

def resolve_event_media(stored_path):
    if not stored_path:
        return None
    try:
        candidate = (ROOT / str(stored_path)).resolve()
        upload_root = UPLOADS.resolve()
        if candidate.is_relative_to(upload_root) and candidate.is_file():
            return candidate
    except (OSError, ValueError):
        return None
    return None

def save_event_image(uploaded_file, prefix):
    if uploaded_file is None:
        return ""
    suffix = Path(uploaded_file.name).suffix.lower()
    allowed = {".png", ".jpg", ".jpeg", ".webp"}
    if suffix not in allowed:
        raise ValueError("Only PNG, JPG, JPEG and WEBP images are allowed.")
    if uploaded_file.size > 8 * 1024 * 1024:
        raise ValueError("Each image must be 8 MB or smaller.")
    safe_name = f"{prefix}_{uuid.uuid4().hex}{suffix}"
    destination = UPLOADS / safe_name
    destination.write_bytes(uploaded_file.getvalue())
    return str(destination.relative_to(ROOT))

initialize_database()

# ----------------------------- Styling ------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #f5f7fb; }
[data-testid="stSidebar"] { background: linear-gradient(180deg,#071b3a 0%,#102c55 100%); }
[data-testid="stSidebar"] * { color: #f4f7ff !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding: 7px 10px; border-radius: 9px; }
h1,h2,h3 { font-family: 'Manrope', sans-serif; color: #10284b; }
@keyframes riseIn { from {opacity:0; transform:translateY(12px);} to {opacity:1; transform:translateY(0);} }
@keyframes softGlow { 0%,100% { box-shadow:0 12px 30px rgba(8,35,72,.14); } 50% { box-shadow:0 16px 38px rgba(8,120,145,.24); } }
.hero { animation: riseIn .65s ease-out both, softGlow 7s ease-in-out infinite;
 background: linear-gradient(115deg,#071b3a 0%,#123d70 58%,#0d7891 100%);
 padding: 30px 34px; border-radius: 20px; color: white; margin-bottom: 20px;
 box-shadow: 0 12px 30px rgba(8,35,72,.14);
}
.hero h1 { color: white !important; font-size: 2.35rem; margin: 0 0 8px 0; }
.hero p { color: #d9e8f7; font-size: 1.03rem; margin: 0; max-width: 900px; }
.eyebrow { text-transform: uppercase; letter-spacing: .16em; font-size: .72rem; font-weight: 700; color: #65d5e4; margin-bottom: 9px; }
.metric-card { transition: transform .22s ease, box-shadow .22s ease; animation: riseIn .55s ease-out both; background: white; border: 1px solid #e6ebf3; border-radius: 15px; padding: 17px 18px; box-shadow: 0 5px 16px rgba(15,39,75,.04); }
.metric-card:hover { transform: translateY(-4px); box-shadow:0 12px 24px rgba(15,39,75,.10); }\n.metric-label { color: #64748b; font-size: .82rem; font-weight: 600; }
.metric-value { color: #10284b; font-size: 1.85rem; font-weight: 800; font-family: 'Manrope'; }
.metric-note { color: #8a98aa; font-size: .72rem; margin-top: 3px; }
.panel { background: white; border: 1px solid #e6ebf3; border-radius: 16px; padding: 20px; margin-bottom: 14px; }
.pill { display:inline-block; background:#e8f5fa; color:#0b647c; border-radius:20px; padding:4px 10px; font-size:.75rem; font-weight:700; margin:2px 4px 2px 0; }
.small-muted { color:#718096; font-size:.82rem; }
div[data-testid="stMetric"] { background:white; padding:15px 18px; border:1px solid #e6ebf3; border-radius:14px; }
.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] { background: white; border-radius: 8px 8px 0 0; padding: 8px 16px; }
a { color:#087b9b !important; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ----------------------------- Data helpers -------------------------------
@st.cache_data
def load_csv(filename):
    return pd.read_csv(DATA / filename)

def image_path(filename):
    p = ASSETS / filename
    return p if p.exists() else None

def show_image(filename, caption=None, width=None):
    p = image_path(filename)
    if p:
        if width is None:
            st.image(str(p), caption=caption, use_container_width=True)
        else:
            st.image(str(p), caption=caption, width=width)

def hero(kicker, title, subtitle):
    st.markdown(f"""<div class="hero"><div class="eyebrow">{kicker}</div>
    <h1>{title}</h1><p>{subtitle}</p></div>""", unsafe_allow_html=True)

def metric(label, value, note="Curated dashboard records"):
    st.markdown(f"""<div class="metric-card"><div class="metric-label">{label}</div>
    <div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>""", unsafe_allow_html=True)

events = read_events_db()
projects = load_csv("projects.csv")
collaborators = load_csv("collaborators.csv")
training = load_csv("training_plan.csv")
events["date"] = pd.to_datetime(events["date"], errors="coerce")
training["start"] = pd.to_datetime(training["start"], errors="coerce")
training["end"] = pd.to_datetime(training["end"], errors="coerce")

# Show the success animation after Streamlit reruns with the new record loaded.
if st.session_state.pop("show_event_saved_effect", False):
    st.success("Your event, poster and photograph have been saved successfully!")
    st.toast("New CAI event published to the dashboard 🎉", icon="🎉")
    st.balloons()

# ----------------------------- Sidebar ------------------------------------
with st.sidebar:
    logo = image_path("cai_logo_white_background.png")
    if logo:
        st.image(str(logo), use_container_width=True)
    st.markdown("### CAI CONNECT")
    st.caption("AI Innovation & Engagement Hub")
    page = st.radio(
        "NAVIGATION",
        ["Home", "About CAI", "Upcoming Events", "Events & Workshops", "Projects & Research",
         "Collaborators", "People & Gallery", "Analytics", "Explore & Resources"],
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown("**CHRIST (Deemed to be University)**")
    st.caption("Bangalore Central Campus")
    st.markdown("[Official CAI website ↗](https://christuniversity.in/center/C/Centre-for-Artificial-Intelligence)")
    st.caption("Academic project • Data compiled from supplied materials and official CAI pages")

# ----------------------------- Home ---------------------------------------
if page == "Home":
    # Matching logo canvases keep CUCS and CHRIST aligned at equal displayed dimensions.
    logo_left, logo_middle, logo_right = st.columns([1, 1, 1], vertical_alignment="center")
    with logo_left:
        cucs_logo = image_path("cucs_logo_home_balanced.png")
        if cucs_logo:
            st.image(str(cucs_logo), width=260)
    with logo_right:
        christ_logo = image_path("christ_logo_home_balanced.png")
        if christ_logo:
            st.image(str(christ_logo), width=260)

    hero("CHRIST UNIVERSITY • CENTRE FOR ARTIFICIAL INTELLIGENCE",
         "CAI Connect",
         "A central digital hub to discover AI initiatives, research, events, industry engagement and learning opportunities.")
    c1,c2,c3,c4 = st.columns(4)
    with c1: metric("Events catalogued", len(events), "Website + supplied activity records")
    with c2: metric("Featured initiatives", len(projects), "Projects listed by CAI")
    with c3: metric("Industry / ecosystem links", len(collaborators), "Compiled from supplied sources")
    with c4: metric("Training plan entries", len(training), "IBM academic plan supplied")
    st.write("")
    left,right = st.columns([1.35,1])
    with left:
        st.markdown("### Discover the CAI ecosystem")
        st.markdown("""<div class="panel">
        <span class="pill">AI Research</span><span class="pill">AI Education</span><span class="pill">Global Partnerships</span>
        <p>The Centre for Artificial Intelligence at CHRIST promotes responsible AI in university education, interdisciplinary research and collaboration with industry and global institutions.</p>
        <p><b>Vision:</b> Excellence and Service<br><b>Mission:</b> Transforming University Education through responsible use of AI.</p>
        </div>""", unsafe_allow_html=True)
        st.markdown("### What you can explore")
        a,b = st.columns(2)
        with a:
            st.markdown("**Learning & engagement**")
            st.write("Workshops, bootcamps, faculty development, training tracks and event archives.")
            st.markdown("**Innovation & research**")
            st.write("Student projects, RAG applications, AI research themes and innovation programmes.")
        with b:
            st.markdown("**Industry connect**")
            st.write("Collaborations, partner ecosystem and industry-oriented learning.")
            st.markdown("**Insights**")
            st.write("Interactive charts and filters built from the curated records in this project.")
    with right:
        show_image("collaborators_wall_enhanced.jpg", "Industry and technology partners displayed at the CAI centre")

    st.markdown("### CAI moments • Interactive photo slider")
    slider_photos = [
        ("cai_slider_entrance.webp", "Centre for Artificial Intelligence – entrance"),
        ("cai_slider_reception.webp", "CAI reception and visitor area"),
        ("cai_slider_meeting_room.webp", "CAI meeting and discussion room"),
        ("cai_slider_discussion_room.webp", "CAI collaborative meeting space"),
        ("cai_slider_computer_lab.webp", "CAI computer laboratory"),
    ]
    slider_index = st.slider("Browse CAI photographs", min_value=1, max_value=len(slider_photos),
                             value=1, step=1, format="Photo %d", key="home_cai_photo_slider") - 1
    selected_photo, selected_caption = slider_photos[slider_index]
    selected_photo_path = image_path(selected_photo)
    if selected_photo_path:
        photo_left, photo_center, photo_right = st.columns([1, 2, 1])
        with photo_center:
            st.image(str(selected_photo_path), caption=selected_caption, width=480)
    upcoming_count = int(((events["date"].notna()) &
                          (events["date"] >= pd.Timestamp(date.today())) &
                          (events["status"].fillna("").str.lower() != "completed")).sum())
    training_upcoming_count = int((training["end"] >= pd.Timestamp(date.today())).sum())
    st.markdown("### Upcoming at CAI")
    u1, u2 = st.columns([1, 2])
    with u1:
        st.metric("Upcoming event records", upcoming_count)
    with u2:
        st.metric("Upcoming programme-plan entries", training_upcoming_count)
        st.caption("Open **Upcoming Events** from the sidebar to view dates, short descriptions and available posters.")
    st.markdown("### Latest records in the activity catalogue")
    recent = events.sort_values("date", ascending=False).head(4).copy()
    recent["date"] = recent["date"].dt.strftime("%d %b %Y")
    st.dataframe(recent[["date","title","type","collaboration","status"]], use_container_width=True, hide_index=True)
    recent_media = recent[(recent["poster_path"].fillna("") != "") | (recent["photo_path"].fillna("") != "")]
    if not recent_media.empty:
        st.markdown("#### Recent event media")
        media_cols = st.columns(min(3, len(recent_media)))
        for idx, (_, event_row) in enumerate(recent_media.head(3).iterrows()):
            with media_cols[idx]:
                st.markdown(f"**{event_row['title']}**")
                for media_col, media_label in [("poster_path","Poster"),("photo_path","Event photograph")]:
                    media_value = event_row.get(media_col, "")
                    media_file = resolve_event_media(media_value)
                    if media_file:
                        st.image(str(media_file), caption=media_label, use_container_width=True)
    st.info("Data note: This is a curated academic dashboard, not a live feed from CAI systems. Counts describe records included in this project and should not be interpreted as official institutional totals.")

# ----------------------------- Upcoming Events ----------------------------
elif page == "Upcoming Events":
    hero("SAVE THE DATE • JOIN THE COMMUNITY", "Upcoming Events & Programmes",
         "Discover upcoming CAI activities, training programmes and workshops. Event posters appear here when uploaded.")

    today = pd.Timestamp(date.today())
    upcoming_db = events[
        (events["date"].notna()) &
        (events["date"] >= today) &
        (events["status"].fillna("").str.lower() != "completed")
    ].copy().sort_values("date")

    upcoming_training = training[
        (training["end"].notna()) & (training["end"] >= today)
    ].copy().sort_values("start")

    total_upcoming = len(upcoming_db) + len(upcoming_training)
    c1, c2, c3 = st.columns(3)
    with c1: metric("Upcoming event records", len(upcoming_db), "Saved in the CAI Connect SQLite database")
    with c2: metric("Upcoming training plans", len(upcoming_training), "From the supplied IBM / CAI training plan")
    with c3: metric("Total upcoming listings", total_upcoming, "Events and programme-plan entries")

    st.markdown("### Events added to CAI Connect")
    if upcoming_db.empty:
        st.info("There are no future event records in the database yet. Add an event in Events & Workshops and upload its poster to display it here.")
    else:
        cols = st.columns(3)
        for i, (_, row) in enumerate(upcoming_db.iterrows()):
            with cols[i % 3]:
                with st.container(border=True):
                    poster_file = resolve_event_media(row.get("poster_path", ""))
                    if poster_file:
                        st.image(str(poster_file), use_container_width=True)
                    st.markdown(f"#### {row['title']}")
                    event_date = row["date"].strftime("%d %b %Y") if pd.notna(row["date"]) else "Date to be confirmed"
                    st.markdown(f"**{event_date}** · {row.get('type', 'Event')}")
                    st.write(str(row.get("description", "") or "Details will be updated by the event organiser."))
                    st.caption(f"Venue: {row.get('campus', 'To be announced') or 'To be announced'}")
                    st.caption(f"Collaboration: {row.get('collaboration', 'Not specified') or 'Not specified'}")
                    photo_file = resolve_event_media(row.get("photo_path", ""))
                    if photo_file:
                        with st.expander("View event photograph"):
                            st.image(str(photo_file), use_container_width=True)

    st.markdown("### Upcoming programmes from the supplied IBM / CAI training plan")
    if upcoming_training.empty:
        st.info("No future programme dates are currently listed in the supplied training plan.")
    else:
        st.caption("These dates and details are reproduced from the training-plan document you supplied. They are planned programme entries, not confirmation that registration is open or that the programme has not changed. Please verify with CAI before attending or sharing.")
        cols = st.columns(3)
        for i, (_, row) in enumerate(upcoming_training.iterrows()):
            with cols[i % 3]:
                with st.container(border=True):
                    title_text = str(row["title"]).lower()
                    if "watson hacklabs" in title_text:
                        matching_poster = image_path("watson_hacklabs.png")
                        if matching_poster:
                            st.image(str(matching_poster), use_container_width=True)
                    st.markdown(f"#### {row['title']}")
                    start_label = row["start"].strftime("%d %b %Y") if pd.notna(row["start"]) else "Date TBC"
                    end_label = row["end"].strftime("%d %b %Y") if pd.notna(row["end"]) else ""
                    st.markdown(f"**{start_label} – {end_label}**")
                    st.write(f"**Audience:** {row['audience']}")
                    st.write(f"**Level:** {row['level']}")
                    st.write(f"**Plan fee:** ₹{int(row['fee_inr']):,} · **Listed capacity:** {int(row['capacity'])}")
    st.markdown("---")
    st.caption("To publish a new upcoming event with its own poster, use Events & Workshops → Add a new event / workshop. Select a future date and upload the poster.")

# ----------------------------- About --------------------------------------
elif page == "About CAI":
    hero("THE CENTRE", "About the Centre for Artificial Intelligence",
         "Shaping the future responsibly through education, research, innovation and collaboration.")
    st.markdown("### Overview")
    st.write("The Centre for Artificial Intelligence at CHRIST (Deemed to be University) works to advance the adoption, development and responsible use of AI in university education. It brings together students, faculty, researchers and external partners for interdisciplinary exploration and practical learning.")
    cols = st.columns(3)
    pillars = [
        ("01","AI Research","Foster impactful research and real-world AI projects through interdisciplinary work and socially relevant solutions."),
        ("02","AI Education","Build AI skills through hands-on training, workshops, seminars and experiential learning."),
        ("03","Global Partnerships","Strengthen collaboration with academia, industry and global institutions.")
    ]
    for col,(num,title,desc) in zip(cols,pillars):
        with col:
            st.markdown(f"""<div class="panel"><div class="eyebrow">{num} / PILLAR</div>
            <h3>{title}</h3><p>{desc}</p></div>""",unsafe_allow_html=True)
    st.markdown("### Key functions")
    functions = {
      "Interdisciplinary collaboration":"Connects computer science, engineering, mathematics, cognitive science, humanities and social sciences.",
      "Policy and ethics guidelines":"Promotes data privacy, algorithmic transparency and accountability in AI use.",
      "Education and training":"Courses, workshops and seminars for students, teachers, researchers and professionals.",
      "Student engagement":"Opportunities for research projects, internships and hands-on experiences.",
      "Research":"Supports responsible AI research, research fellowship and entrepreneurship."
    }
    for title,desc in functions.items():
        with st.expander(title):
            st.write(desc)
    st.markdown("### Location")
    st.write("Block 4, First Floor, Innovation Centre, CHRIST (Deemed to be University), Bangalore Central Campus.")
    st.markdown("[Read the official CAI overview ↗](https://christuniversity.in/center/C/Centre-for-Artificial-Intelligence)")

# ----------------------------- Events -------------------------------------
elif page == "Events & Workshops":
    hero("LEARN • PARTICIPATE • CONNECT", "Events & Workshops",
         "Explore CAI programmes, workshops, bootcamps, faculty sessions and innovation events.")
    with st.expander("＋ Add a new event / workshop", expanded=False):
        st.caption("New records are saved permanently in the local SQLite database (cai_connect.db) and appear in the dashboard immediately.")
        with st.form("add_event_form", clear_on_submit=True):
            a1,a2 = st.columns(2)
            with a1:
                new_title = st.text_input("Event / activity title *")
                new_date = st.date_input("Event date", value=date.today())
                new_type = st.selectbox("Activity type", ["Workshop","Bootcamp","Training","Panel Discussion","Industry Session","Conference","Innovation","Other"])
                new_campus = st.text_input("Campus / venue", "Bangalore Central Campus")
            with a2:
                new_partner = st.text_input("Collaboration / partner", "CAI / CHRIST University")
                new_status = st.selectbox("Status", ["Planned","Completed","Date to verify"])
                new_source = st.text_input("Source / reference", "User-added record")
            new_description = st.text_area("Short description")
            st.markdown("**Event media (optional)**")
            poster_upload = st.file_uploader(
                "Upload event poster", type=["png","jpg","jpeg","webp"],
                help="PNG, JPG or WEBP; maximum 8 MB."
            )
            photo_upload = st.file_uploader(
                "Upload event photograph", type=["png","jpg","jpeg","webp"],
                help="Upload a photograph from the event; maximum 8 MB."
            )
            submitted = st.form_submit_button("Save event and media to SQLite", type="primary")
            if submitted:
                if not new_title.strip():
                    st.error("Please enter an event title.")
                else:
                    try:
                        poster_path = save_event_image(poster_upload, "poster")
                        photo_path = save_event_image(photo_upload, "photo")
                    except (ValueError, OSError) as exc:
                        st.error(f"Could not save event media: {exc}")
                        st.stop()
                    new_row = {"date":str(new_date),"title":new_title.strip(),"type":new_type,
                               "campus":new_campus.strip(),"collaboration":new_partner.strip(),
                               "description":new_description.strip(),"status":new_status,"source":new_source.strip(),
                               "poster_path":poster_path,"photo_path":photo_path}
                    add_event_db(new_row)
                    st.session_state["show_event_saved_effect"] = True
                    st.rerun()

    with st.expander("⇧ Import events from CSV"):
        uploaded_events = st.file_uploader("Upload a CSV with the event columns", type=["csv"], key="events_csv_upload")
        if uploaded_events is not None and st.button("Import CSV and replace event catalogue"):
            try:
                imported = pd.read_csv(uploaded_events)
                required = ["date","title","type","campus","collaboration","description","status","source"]
                missing = [c for c in required if c not in imported.columns]
                if missing:
                    st.error("CSV is missing required columns: " + ", ".join(missing))
                else:
                    replace_events_db(imported)
                    st.success(f"Imported {len(imported)} events into SQLite.")
                    st.rerun()
            except Exception as exc:
                st.error(f"Could not import the CSV: {exc}")

    with st.expander("Manage / delete an event"):
        if not events.empty:
            event_options = {f"#{int(r.id)} — {r.title} ({r.date})": int(r.id) for r in events.itertuples()}
            selected_label = st.selectbox("Choose an event record", list(event_options))
            confirm_delete = st.checkbox("I understand this permanently deletes the selected event from the database.")
            if st.button("Delete selected event", disabled=not confirm_delete):
                delete_event_db(event_options[selected_label])
                st.success("Event deleted from SQLite.")
                st.rerun()
        else:
            st.info("There are no event records to manage.")

    types = ["All"] + sorted(events["type"].dropna().unique().tolist())
    f1,f2,f3 = st.columns([1,1,1.4])
    with f1: typ = st.selectbox("Activity type",types)
    with f2: status = st.selectbox("Record status",["All"]+sorted(events["status"].dropna().unique().tolist()))
    with f3: search = st.text_input("Search events",placeholder="Try RAG, IBM, workshop…")
    filtered = events.copy()
    if typ != "All": filtered = filtered[filtered["type"]==typ]
    if status != "All": filtered = filtered[filtered["status"]==status]
    if search: filtered = filtered[filtered.astype(str).apply(lambda x: x.str.contains(search,case=False,na=False)).any(axis=1)]
    st.caption(f"Showing {len(filtered)} of {len(events)} curated activity records")
    view = filtered.sort_values("date",ascending=False).copy()
    view["date"] = view["date"].dt.strftime("%d %b %Y")
    st.dataframe(view[["date","title","type","campus","collaboration","status","description","source"]],
                 use_container_width=True, hide_index=True, height=440)
    media_records = filtered[(filtered.get("poster_path", pd.Series("", index=filtered.index)).fillna("") != "") |
                             (filtered.get("photo_path", pd.Series("", index=filtered.index)).fillna("") != "")]
    if not media_records.empty:
        st.markdown("### Event posters & photographs")
        for _, event_row in media_records.iterrows():
            with st.container(border=True):
                st.markdown(f"**{event_row['title']}** · {event_row['date'].strftime('%d %b %Y') if pd.notna(event_row['date']) else 'Date not set'}")
                media_cols = st.columns(2)
                for col, media_col, label in [(media_cols[0],"poster_path","Event poster"),(media_cols[1],"photo_path","Event photograph")]:
                    media_value = event_row.get(media_col, "")
                    with col:
                        media_file = resolve_event_media(media_value)
                        if media_file:
                            st.image(str(media_file), caption=label, use_container_width=True)
                        else:
                            st.caption(f"No {label.lower()} uploaded.")
    st.download_button("⬇ Download filtered events (CSV)",filtered.to_csv(index=False).encode("utf-8"),
                       "cai_filtered_events.csv","text/csv")
    st.markdown("### Training plan – upcoming entries in the supplied IBM plan")
    today = pd.Timestamp(date.today())
    upcoming = training[training["end"] >= today].copy()
    if upcoming.empty:
        st.info("No future training dates remain in the supplied plan. Check the original CAI/IBM communication for updated schedules.")
    else:
        for _,r in upcoming.sort_values("start").iterrows():
            with st.expander(f"{r['start'].strftime('%d %b %Y')} – {r['end'].strftime('%d %b %Y')} | {r['title']}"):
                st.write(f"**Audience:** {r['audience']}  •  **Level:** {r['level']}")
                st.write(f"**Plan fee:** ₹{int(r['fee_inr']):,}  •  **Listed capacity:** {int(r['capacity'])}")
                st.caption("These are details from the supplied plan, not confirmation that registration is currently open.")
    st.caption("Sources: Official CAI website, supplied CAI activity report, work diary, posters and IBM Watson AI Academic Training Plan. Some event dates and descriptions are source-derived; verify current schedules with CAI.")

# ----------------------------- Projects -----------------------------------
elif page == "Projects & Research":
    hero("BUILD • EXPLORE • INNOVATE", "Projects & Research",
         "A window into CAI's featured projects, student-led innovation and research directions.")
    st.write("The projects below are listed on the official CAI Projects & Research page. The dashboard does not claim ownership, completion status or technical specifications beyond what that source states.")
    area = st.multiselect("Filter by area",sorted(projects["area"].unique()),default=sorted(projects["area"].unique()))
    q = st.text_input("Search projects",placeholder="Project name or keyword")
    pf = projects[projects["area"].isin(area)].copy()
    if q: pf = pf[pf.astype(str).apply(lambda x:x.str.contains(q,case=False,na=False)).any(axis=1)]
    for _,r in pf.iterrows():
        with st.container(border=True):
            st.markdown(f"#### {r['name']}")
            st.markdown(f"<span class='pill'>{r['area']}</span><span class='pill'>{r['stage']}</span>",unsafe_allow_html=True)
            st.write(r["summary"])
            st.caption(r["source"])
    st.markdown("### Innovation catalysts")
    cats = [
      ("Pitch Your Ideas","An initiative inviting students across disciplines to propose AI applications, with mentorship and incubation support for selected ideas."),
      ("AI+X Hackathon","A platform for interdisciplinary teams to build AI applications."),
      ("AI Incubator Programme","Mentorship and seed-support pathways for promising ideas; the CAI page mentions collaboration with SingleStore."),
      ("AI Ethics Theater","Uses creative storytelling and performance to explore ethical questions in AI."),
      ("AI Museum","Explores the intersection of artificial intelligence and museum experiences."),
      ("AI Hardware Lab","The official CAI page describes advanced infrastructure powered by NVIDIA.")
    ]
    cols=st.columns(2)
    for i,(title,desc) in enumerate(cats):
        with cols[i%2]:
            with st.expander(title): st.write(desc)
    st.markdown("[Explore CAI Projects & Research ↗](https://christuniversity.in/center/C/CFAIL/projects-and-research)")

# ----------------------------- Collaborators ------------------------------
elif page == "Collaborators":
    hero("CONNECTING ECOSYSTEMS", "Collaborators & Industry Connect",
         "Industry and institutional connections that support learning, research and AI innovation.")
    show_image("collaborators_wall_enhanced.jpg","Enhanced, closely cropped photograph of the collaborator display at the CAI centre")
    st.write("The organisations and technology platforms below are the ones shown in the supplied CAI collaborator display. Each description briefly explains the organisation or platform; it does not claim a separate formal CAI partnership or project unless stated by CAI.")
    for _,r in collaborators.iterrows():
        with st.container(border=True):
            st.markdown(f"#### {r['name']}  <span class='pill'>{r['type']}</span>",unsafe_allow_html=True)
            st.write(r["note"])

# ----------------------------- People & Gallery ---------------------------
elif page == "People & Gallery":
    hero("PEOPLE • MOMENTS • COMMUNITY", "People & Media Gallery",
         "A visual archive of CAI learning sessions, workshops, training activities and community moments.")
    st.markdown("### CAI leadership")
    team = [
      ("Dr Fr Joseph C C","Vice Chancellor"),
      ("Dr Fr Jossy P George","Director"),
      ("Dr Helan K Joy","Coordinator"),
      ("Dr Naived George Eapen","Core Member – Bangalore Central Campus"),
      ("Sophia Shalini G B","SPOC – Bangalore Central Campus"),
      ("Lakshmi Shanar Iyer","SPOC – Bangalore Central Campus"),
      ("Rajesh Khanna R","SPOC – Bangalore Central Campus"),
      ("Dalvin Vinoth Kumar A","SPOC – Bangalore Central Campus"),
      ("Aishwarya N","SPOC – Bangalore Bannerghatta Road Campus"),
      ("Bijeesh TV","SPOC – Bangalore Kengeri Campus"),
      ("Shilpa Srivastava","SPOC – Delhi NCR Campus"),
      ("Arokia Paul Rajan R","SPOC – Pune Lavasa Campus"),
      ("Deepa B G","SPOC – Bangalore Yeshwanthpur Campus"),
    ]
    st.caption("Names and roles reproduced from the official CAI website. Please check the website for updates.")
    st.dataframe(pd.DataFrame(team,columns=["Name","Role"]),use_container_width=True,hide_index=True)
    st.markdown("### Posters, brochures & event moments")
    poster_gallery = [
      ("cai_brochure.png","AI for Educators workshop brochure – 23–24 September 2026"),
      ("cai_activity_photo_1.jpeg","IBM Watsonx Student Bootcamp poster"),
      ("cai_activity_photo_2.jpeg","Workflow Automation with Watson Orchestrate poster"),
      ("cai_activity_photo_4.jpeg","Chai with AI – Securing AI in Production poster"),
      ("cai_activity_photo_5.jpeg","The Imitation Game event poster"),
      ("cai_activity_photo_6.jpeg","Mathematics & AI event poster"),
      ("teaching_ai_workshop.png","Teaching in the Age of Agentic AI – Workshop 1 poster"),
      ("teaching_ai_workshop_alt.png","AI-assisted curriculum workshop poster"),
      ("cai_workshop_registration.jpg","CAI workshop registration poster"),
      ("watson_hacklabs.png","IBM Watson HackLabs poster"),
      ("ibm_brochure.jpg","IBM / CAI programme brochure"),
      ("workshop_session_1.png","AI-assisted curriculum workshop – poster"),
      ("workshop_session_2.png","AI-assisted curriculum workshop – alternate poster"),
    ]
    available=[(f,c) for f,c in poster_gallery if image_path(f)]
    cols=st.columns(3)
    for i,(f,c) in enumerate(available):
        with cols[i%3]:
            st.image(str(image_path(f)),caption=c,use_container_width=True)

    st.markdown("### Recent activity photographs supplied")
    st.caption("This section contains photographs showing people, workshop participation, speakers and event moments. Posters are displayed separately above.")
    activity_photos = [
      ("ibm_bootcamp_wrapup.png","IBM Watsonx Student Bootcamp – group and wrap-up moments"),
      ("cai_activity_photo_3.jpeg","CAI workshop participants and event moments"),
      ("cai_activity_photo_7.jpeg","Workshop speaker / session"),
      ("cai_activity_photo_8.jpeg","Hands-on AI workshop in the computer lab"),
      ("cai_activity_photo_9.jpeg","Facilitators and participants during a hands-on workshop"),
      ("cai_activity_photo_10.jpeg","Participants taking part in hands-on AI activities"),
      ("cai_activity_photo_11.jpeg","Hands-on workshop with facilitators guiding participants"),
    ]
    cols=st.columns(3)
    for i,(f,c) in enumerate(activity_photos):
        if image_path(f):
            with cols[i%3]:
                st.image(str(image_path(f)),caption=c,use_container_width=True)
    st.caption("Media in this gallery was supplied with the project materials. Use institutional media in accordance with university permissions.")

# ----------------------------- Analytics ----------------------------------
elif page == "Analytics":
    hero("DATA • TRENDS • INSIGHTS", "CAI Activity Analytics",
         "Explore patterns in the curated event, project and training records included with this dashboard.")
    c1,c2,c3=st.columns(3)
    with c1: st.metric("Activity records",len(events))
    with c2: st.metric("Activity categories",events["type"].nunique())
    with c3: st.metric("Featured projects",len(projects))
    left,right=st.columns(2)
    with left:
        counts=events.groupby("type").size().reset_index(name="records").sort_values("records",ascending=False)
        fig=px.bar(counts,x="type",y="records",color="type",title="Activity records by category",text="records")
        fig.update_layout(showlegend=False,xaxis_title="",yaxis_title="Number of records")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        yearly=events.dropna(subset=["date"]).assign(year=lambda x:x["date"].dt.year).groupby("year").size().reset_index(name="records")
        fig=px.line(yearly,x="year",y="records",markers=True,title="Catalogue records by year")
        fig.update_layout(xaxis_title="Year",yaxis_title="Number of records")
        st.plotly_chart(fig,use_container_width=True)
    left,right=st.columns(2)
    with left:
        partner=events["collaboration"].fillna("Not specified").value_counts().head(8).reset_index()
        partner.columns=["collaboration","records"]
        fig=px.bar(partner,x="records",y="collaboration",orientation="h",title="Collaboration labels in event records")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        area=projects["area"].value_counts().reset_index()
        area.columns=["area","projects"]
        fig=px.pie(area,names="area",values="projects",hole=.48,title="Featured projects by area")
        st.plotly_chart(fig,use_container_width=True)
    st.warning("Interpretation: These visualisations describe only the curated sample in the dashboard. They are not official CAI performance indicators, attendance counts, impact measures or a complete event history. The event catalogue combines official website entries and supplied CAI materials.")
    with st.expander("View underlying event data"):
        st.dataframe(events,use_container_width=True,hide_index=True)

# ----------------------------- Explore ------------------------------------
elif page == "Explore & Resources":
    hero("FIND • FILTER • DOWNLOAD", "Explore & Resources",
         "Search the CAI catalogue and access selected official resources and project datasets.")
    q=st.text_input("Search across events, projects and collaborators",placeholder="Try IBM, RAG, workshop, NVIDIA…")
    tabs=st.tabs(["Events","Projects","Collaborators","Training plan","Resources"])
    with tabs[0]:
        df=events.copy()
        if q: df=df[df.astype(str).apply(lambda x:x.str.contains(q,case=False,na=False)).any(axis=1)]
        df["date"]=df["date"].dt.strftime("%d %b %Y")
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Download events CSV",df.to_csv(index=False).encode(), "cai_events.csv","text/csv")
    with tabs[1]:
        df=projects.copy()
        if q: df=df[df.astype(str).apply(lambda x:x.str.contains(q,case=False,na=False)).any(axis=1)]
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Download projects CSV",df.to_csv(index=False).encode(), "cai_projects.csv","text/csv")
    with tabs[2]:
        df=collaborators.copy()
        if q: df=df[df.astype(str).apply(lambda x:x.str.contains(q,case=False,na=False)).any(axis=1)]
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Download collaborators CSV",df.to_csv(index=False).encode(), "cai_collaborators.csv","text/csv")
    with tabs[3]:
        st.dataframe(training,use_container_width=True,hide_index=True)
        st.download_button("Download training plan CSV",training.to_csv(index=False).encode(), "cai_training_plan.csv","text/csv")
    with tabs[4]:
        resources=[
          ("Official CAI overview","https://christuniversity.in/center/C/Centre-for-Artificial-Intelligence"),
          ("CAI Projects & Research","https://christuniversity.in/center/C/CFAIL/projects-and-research"),
          ("CAI Contact page","https://christuniversity.in/center/C/CFAIL/contact-us"),
          ("CHRIST & IBM Innovation Center announcement","https://christuniversity.in/news/Q0hSSVNUIFVuaXZlcnNpdHkgYW5kIElCTSBoYXZlIGxhdW5jaGVkIHRoZSBJQk0gSW5ub3ZhdGlvbiBDZW50ZXIgZm9yIEFydGlmaWNpYWwgSW50ZWxsaWdlbmNl")
        ]
        for title,url in resources: st.markdown(f"- [{title}]({url})")
        st.markdown("#### Data files")
        st.write("CSV datasets are stored in the project's `data/` folder. You can edit them to update the dashboard. Keep the `source` column so that records remain traceable.")

# ----------------------------- Footer -------------------------------------
st.markdown("---")
st.markdown("<div class='small-muted'>CAI Connect • Python CIA 3 Project • Built with Streamlit, Pandas and Plotly<br>Content is an educational compilation. Refer to official CHRIST / CAI communication for authoritative and updated information.</div>",unsafe_allow_html=True)
