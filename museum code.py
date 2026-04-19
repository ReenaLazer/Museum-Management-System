"""
Museum Management System — Streamlit Dashboard
Run with:  streamlit run museum_app.py
Install:   pip install streamlit pyodbc pandas
"""

import streamlit as st
import pyodbc
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Museum Management System",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=Jost:wght@300;400;500&display=swap');

  /* ── Global ── */
  html, body, [class*="css"] {
      font-family: 'Jost', sans-serif;
      background-color: #12100e;
      color: #e8dcc8;
  }

  /* ── Sidebar ── */
  section[data-testid="stSidebar"] {
      background: #1a1612 !important;
      border-right: 1px solid #4a3728;
  }
  section[data-testid="stSidebar"] .stRadio label {
      font-size: 15px;
      color: #a08060;
      padding: 5px 0;
      font-family: 'Jost', sans-serif;
      letter-spacing: 0.5px;
  }
  section[data-testid="stSidebar"] .stRadio label:hover { color: #c9a84c; }

  /* ── Metric cards ── */
  [data-testid="metric-container"] {
      background: linear-gradient(135deg, #1e1a14, #2a2218);
      border: 1px solid #4a3728;
      border-top: 3px solid #c9a84c;
      border-radius: 4px;
      padding: 18px 22px;
  }
  [data-testid="metric-container"] label {
      color: #a08060 !important;
      font-size: 12px;
      letter-spacing: 2px;
      text-transform: uppercase;
      font-family: 'Jost', sans-serif;
  }
  [data-testid="metric-container"] [data-testid="stMetricValue"] {
      font-family: 'Cormorant Garamond', serif;
      font-size: 2.4rem !important;
      color: #c9a84c !important;
      font-weight: 700;
  }

  /* ── Section headings ── */
  h1 {
      font-family: 'Cormorant Garamond', serif;
      color: #c9a84c;
      font-size: 2.6rem !important;
      letter-spacing: 1px;
      border-bottom: 1px solid #4a3728;
      padding-bottom: 8px;
  }
  h2 {
      font-family: 'Cormorant Garamond', serif;
      color: #e8dcc8;
      font-size: 1.6rem !important;
  }
  h3 {
      font-family: 'Jost', sans-serif;
      color: #a08060;
      font-size: 11px !important;
      text-transform: uppercase;
      letter-spacing: 3px;
  }

  /* ── Buttons ── */
  .stButton > button {
      background: transparent;
      color: #c9a84c;
      font-weight: 500;
      border: 1px solid #c9a84c;
      border-radius: 2px;
      padding: 8px 28px;
      font-family: 'Jost', sans-serif;
      letter-spacing: 2px;
      text-transform: uppercase;
      font-size: 12px;
      transition: all 0.25s;
  }
  .stButton > button:hover {
      background: #c9a84c;
      color: #12100e;
  }

  /* ── Input fields ── */
  .stTextInput input, .stSelectbox div[data-baseweb="select"],
  .stNumberInput input, .stTextArea textarea, .stDateInput input {
      background: #1e1a14 !important;
      border: 1px solid #4a3728 !important;
      color: #e8dcc8 !important;
      border-radius: 2px !important;
      font-family: 'Jost', sans-serif !important;
  }
  .stTextInput input:focus, .stTextArea textarea:focus {
      border-color: #c9a84c !important;
      box-shadow: 0 0 0 1px #c9a84c !important;
  }

  /* ── Tabs ── */
  .stTabs [data-baseweb="tab-list"] {
      background: #1a1612;
      border-bottom: 1px solid #4a3728;
      gap: 4px;
  }
  .stTabs [data-baseweb="tab"] {
      background: transparent;
      color: #a08060;
      font-family: 'Jost', sans-serif;
      letter-spacing: 1px;
      font-size: 13px;
      padding: 8px 20px;
      border-radius: 0;
  }
  .stTabs [aria-selected="true"] {
      color: #c9a84c !important;
      border-bottom: 2px solid #c9a84c !important;
      background: transparent !important;
  }

  /* ── Dataframe ── */
  .stDataFrame {
      border: 1px solid #4a3728;
      border-radius: 4px;
  }

  /* ── Alerts ── */
  .stAlert { border-radius: 2px; font-family: 'Jost', sans-serif; }

  /* ── Divider ── */
  hr { border-color: #4a3728; }

  /* ── Sidebar logo text ── */
  .museum-brand {
      font-family: 'Cormorant Garamond', serif;
      font-size: 22px;
      color: #c9a84c;
      font-weight: 700;
      letter-spacing: 1px;
      line-height: 1.2;
  }
  .museum-sub {
      font-family: 'Jost', sans-serif;
      font-size: 10px;
      color: #a08060;
      letter-spacing: 4px;
      text-transform: uppercase;
  }

  /* ── Artifact card ── */
  .artifact-card {
      background: linear-gradient(135deg, #1e1a14, #251e16);
      border: 1px solid #4a3728;
      border-left: 3px solid #c9a84c;
      border-radius: 4px;
      padding: 14px 18px;
      margin-bottom: 10px;
  }
  .artifact-card .art-title {
      font-family: 'Cormorant Garamond', serif;
      font-size: 18px;
      color: #e8dcc8;
      font-weight: 600;
  }
  .artifact-card .art-meta {
      font-size: 12px;
      color: #a08060;
      letter-spacing: 1px;
  }
  .badge {
      display: inline-block;
      background: #2a2218;
      border: 1px solid #c9a84c;
      color: #c9a84c;
      font-size: 10px;
      letter-spacing: 2px;
      text-transform: uppercase;
      padding: 2px 8px;
      border-radius: 2px;
      margin-right: 6px;
  }
</style>
""", unsafe_allow_html=True)

#  DB CONNECTION
@st.cache_resource
def get_conn():
    return pyodbc.connect('DSN=museum database')   # ← change DSN to yours

conn = get_conn()

def run_query(sql, params=()):
    return pd.read_sql(sql, conn, params=params)

def run_write(sql, params=()):
    cur = conn.cursor()
    cur.execute(sql, params)
    conn.commit()

with st.sidebar:
    st.markdown("""
    <div style='padding:10px 0 20px 0;'>
        <div class='museum-brand'>🏛️ MUSEUM<br>MANAGEMENT</div>
        <div class='museum-sub' style='margin-top:4px;'>SYSTEM</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    page = st.radio(
        "Navigation",
        ["📊 Dashboard", "🏺 Artifacts", "🖼️ Galleries",
         "🎟️ Visitors", "👤 Staff", "🎭 Events", "🔧 Maintenance", "🔑 Login"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("<div class='museum-sub'>Est. 2026 · Heritage System</div>", unsafe_allow_html=True)

def page_header(icon, title, subtitle=""):
    st.markdown(f"# {icon} {title}")
    if subtitle:
        st.markdown(f"### {subtitle}")
    st.markdown("---")

def condition_color(val):
    colors = {
        "Excellent": "color:#4caf50",
        "Good":      "color:#8bc34a",
        "Fair":      "color:#ff9800",
        "Poor":      "color:#f44336",
        "Under Restoration": "color:#9c27b0"
    }
    return colors.get(val, "")

if page == "📊 Dashboard":
    page_header("📊", "Dashboard", "Collection · Visitors · Events at a glance")

    c1, c2, c3, c4, c5 = st.columns(5)

    total_artifacts = run_query("SELECT COUNT(*) AS n FROM Artifact").iloc[0, 0]
    total_galleries = run_query("SELECT COUNT(*) AS n FROM Gallery WHERE Status='Open'").iloc[0, 0]
    today_visitors  = run_query("SELECT COUNT(*) AS n FROM Visitor WHERE VisitDate=CURDATE()").iloc[0, 0]
    upcoming_events = run_query("SELECT COUNT(*) AS n FROM Event WHERE Status='Upcoming'").iloc[0, 0]
    maintenance_due = run_query("SELECT COUNT(*) AS n FROM Maintenance WHERE Status='Scheduled'").iloc[0, 0]

    c1.metric("🏺 Artifacts",         total_artifacts)
    c2.metric("🖼️ Open Galleries",    total_galleries)
    c3.metric("🎟️ Today's Visitors",  today_visitors)
    c4.metric("🎭 Upcoming Events",   upcoming_events)
    c5.metric("🔧 Maintenance Due",   maintenance_due)

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("### 🏺 Latest Acquisitions")
        df = run_query("""
            SELECT a.Title, a.Category, a.Era, a.Origin, g.Name AS Gallery
            FROM Artifact a
            LEFT JOIN Gallery g ON g.GalleryID = a.GalleryID
            ORDER BY a.AcquiredOn DESC LIMIT 6
        """)
        st.dataframe(df, use_container_width=True, hide_index=True)

    with col_b:
        st.markdown("### 🎭 Active Events")
        df2 = run_query("""
            SELECT Title, EventType, StartDate, EndDate, Status
            FROM Event
            WHERE Status IN ('Upcoming','Ongoing')
            ORDER BY StartDate LIMIT 6
        """)
        st.dataframe(df2, use_container_width=True, hide_index=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_c, col_d = st.columns(2)

    with col_c:
        st.markdown("### 🏺 Artifacts by Category")
        cat_df = run_query("SELECT Category, COUNT(*) AS Count FROM Artifact GROUP BY Category")
        st.bar_chart(cat_df.set_index("Category"))

    with col_d:
        st.markdown("### 🎟️ Visitors by Ticket Type")
        tick_df = run_query("SELECT TicketType, COUNT(*) AS Count FROM Visitor GROUP BY TicketType")
        st.bar_chart(tick_df.set_index("TicketType"))

elif page == "🏺 Artifacts":
    page_header("🏺", "Artifacts", "Catalogue · Condition · Gallery Assignment")

    tab1, tab2, tab3 = st.tabs(["📋 Collection", "➕ Add Artifact", "✏️ Update Condition"])

    with tab1:
        col1, col2 = st.columns(2)
        search = col1.text_input("🔍 Search title, origin, or era", "")
        cat_filter = col2.selectbox("Filter by Category",
            ["All","Painting","Sculpture","Fossil","Manuscript","Jewellery","Weapon","Textile","Pottery","Other"])

        sql = """
            SELECT a.ArtifactID, a.Title, a.Category, a.Origin, a.Era,
                   a.`Condition`, a.AcquiredOn, g.Name AS Gallery
            FROM Artifact a
            LEFT JOIN Gallery g ON g.GalleryID = a.GalleryID
            WHERE 1=1
        """
        params = []
        if search:
            sql += " AND (a.Title LIKE ? OR a.Origin LIKE ? OR a.Era LIKE ?)"
            params += [f"%{search}%", f"%{search}%", f"%{search}%"]
        if cat_filter != "All":
            sql += " AND a.Category = ?"
            params.append(cat_filter)
        sql += " ORDER BY a.ArtifactID ASC"

        df = run_query(sql, params)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.caption(f"🏺 {len(df)} artifact(s) in collection")

    with tab2:
        galleries = run_query("SELECT GalleryID, Name FROM Gallery WHERE Status='Open'")
        gal_opts  = {r.Name: r.GalleryID for r in galleries.itertuples()}

        with st.form("artifact_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            title  = c1.text_input("Artifact Title")
            cat    = c2.selectbox("Category", ["Painting","Sculpture","Fossil","Manuscript",
                                               "Jewellery","Weapon","Textile","Pottery","Other"])
            origin = c1.text_input("Origin / Provenance")
            era    = c2.text_input("Era (e.g. 12th Century, 3000 BCE)")
            cond   = c1.selectbox("Condition", ["Excellent","Good","Fair","Poor","Under Restoration"])
            gal    = c2.selectbox("Assign to Gallery", list(gal_opts.keys()))
            acq    = c1.date_input("Acquisition Date", value=date.today())
            desc   = st.text_area("Description / Notes")

            submitted = st.form_submit_button("Add to Collection")
            if submitted:
                try:
                    run_write(
                        """INSERT INTO Artifact (Title, Category, Origin, Era, `Condition`,
                           GalleryID, AcquiredOn, Description) VALUES (?,?,?,?,?,?,?,?)""",
                        (title, cat, origin, era, cond, gal_opts[gal], str(acq), desc)
                    )
                    st.success(f"✅ **{title}** added to the collection!")
                except Exception as e:
                    st.error(f"❌ {e}")

    with tab3:
        artifacts = run_query("SELECT ArtifactID, Title, `Condition` FROM Artifact")
        art_opts  = {f"#{r.ArtifactID} — {r.Title}": r.ArtifactID for r in artifacts.itertuples()}

        with st.form("cond_form"):
            sel_art  = st.selectbox("Select Artifact", list(art_opts.keys()))
            new_cond = st.selectbox("New Condition", ["Excellent","Good","Fair","Poor","Under Restoration"])
            submitted = st.form_submit_button("Update Condition")
            if submitted:
                run_write("UPDATE Artifact SET `Condition`=? WHERE ArtifactID=?",
                          (new_cond, art_opts[sel_art]))
                st.success(f"✅ Condition updated to **{new_cond}**")

elif page == "🖼️ Galleries":
    page_header("🖼️", "Galleries", "Wings · Themes · Status")

    tab1, tab2 = st.tabs(["📋 All Galleries", "➕ Add Gallery"])

    with tab1:
        status_filter = st.selectbox("Filter by Status", ["All","Open","Closed","Under Renovation"])
        if status_filter == "All":
            df = run_query("SELECT * FROM Gallery")
        else:
            df = run_query("SELECT * FROM Gallery WHERE Status=?", (status_filter,))
        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("### 🏺 Artifact Count per Gallery")
        count_df = run_query("""
            SELECT g.Name AS Gallery, COUNT(a.ArtifactID) AS Artifacts
            FROM Gallery g
            LEFT JOIN Artifact a ON a.GalleryID = g.GalleryID
            GROUP BY g.Name
        """)
        st.bar_chart(count_df.set_index("Gallery"))

    with tab2:
        with st.form("gal_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            gname   = c1.text_input("Gallery Name")
            wing    = c2.text_input("Wing (e.g. East Wing)")
            floor   = c1.number_input("Floor", min_value=1, step=1)
            theme   = c2.text_input("Theme / Focus Area")
            cap     = c1.number_input("Capacity", min_value=10, step=10)
            status  = c2.selectbox("Status", ["Open","Closed","Under Renovation"])

            submitted = st.form_submit_button("Add Gallery")
            if submitted:
                try:
                    run_write(
                        "INSERT INTO Gallery (Name, Wing, Floor, Theme, Capacity, Status) VALUES (?,?,?,?,?,?)",
                        (gname, wing, int(floor), theme, int(cap), status)
                    )
                    st.success(f"✅ Gallery **{gname}** added!")
                except Exception as e:
                    st.error(f"❌ {e}")

elif page == "🎟️ Visitors":
    page_header("🎟️", "Visitors", "Ticketing · Entry Records")

    TICKET_FEES = {"General": 150, "Student": 80, "Senior": 60, "VIP": 500, "Group": 60}

    tab1, tab2 = st.tabs(["📋 Visitor Log", "➕ New Entry"])

    with tab1:
        date_filter = st.date_input("Filter by visit date", value=date.today())
        df = run_query("""
            SELECT v.VisitorID, v.Name, v.Phone, v.VisitDate,
                   v.TicketType, v.TicketFee, g.Name AS Gallery
            FROM Visitor v
            LEFT JOIN Gallery g ON g.GalleryID = v.GalleryID
            WHERE v.VisitDate = ?
            ORDER BY v.VisitorID DESC
        """, (str(date_filter),))
        st.dataframe(df, use_container_width=True, hide_index=True)

        total_rev = df["TicketFee"].sum() if not df.empty else 0
        st.metric("💰 Today's Revenue", f"₹ {total_rev:,.2f}")

    with tab2:
        galleries = run_query("SELECT GalleryID, Name FROM Gallery WHERE Status='Open'")
        gal_opts  = {r.Name: r.GalleryID for r in galleries.itertuples()}

        with st.form("visitor_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            vname   = c1.text_input("Visitor Name")
            phone   = c2.text_input("Phone Number")
            email   = c1.text_input("Email (optional)")
            ttype   = c2.selectbox("Ticket Type", list(TICKET_FEES.keys()))
            gal     = c1.selectbox("Primary Gallery", list(gal_opts.keys()))
            vdate   = c2.date_input("Visit Date", value=date.today())
            fee     = TICKET_FEES[ttype]

            st.info(f"🎟️ Ticket Fee for **{ttype}**: ₹ {fee}")

            submitted = st.form_submit_button("Register Entry")
            if submitted:
                try:
                    run_write(
                        """INSERT INTO Visitor (Name, Phone, Email, VisitDate, TicketType, TicketFee, GalleryID)
                           VALUES (?,?,?,?,?,?,?)""",
                        (vname, phone, email, str(vdate), ttype, fee, gal_opts[gal])
                    )
                    st.success(f"✅ Entry registered for **{vname}** — ₹ {fee} collected!")
                except Exception as e:
                    st.error(f"❌ {e}")

elif page == "👤 Staff":
    page_header("👤", "Staff", "Curators · Guides · Security · Conservators")

    tab1, tab2 = st.tabs(["📋 Staff Directory", "➕ Add Staff"])

    with tab1:
        role_filter = st.selectbox("Filter by Role",
            ["All","Curator","Guide","Security","Conservator","Admin","Ticketing"])
        if role_filter == "All":
            df = run_query("SELECT StaffID, Name, Role, Phone, Email, JoinDate, Salary FROM Staff")
        else:
            df = run_query("SELECT StaffID, Name, Role, Phone, Email, JoinDate, Salary FROM Staff WHERE Role=?",
                           (role_filter,))
        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("### 👤 Staff Count by Role")
        role_df = run_query("SELECT Role, COUNT(*) AS Count FROM Staff GROUP BY Role")
        st.bar_chart(role_df.set_index("Role"))

    with tab2:
        with st.form("staff_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            sname   = c1.text_input("Full Name")
            role    = c2.selectbox("Role", ["Curator","Guide","Security","Conservator","Admin","Ticketing"])
            phone   = c1.text_input("Phone")
            email   = c2.text_input("Email")
            salary  = c1.number_input("Monthly Salary (₹)", min_value=10000.0, step=500.0)
            pwd     = c2.text_input("Password", type="password")
            jdate   = c1.date_input("Join Date", value=date.today())

            submitted = st.form_submit_button("Add Staff Member")
            if submitted:
                try:
                    run_write(
                        """INSERT INTO Staff (Name, Role, Phone, Email, Salary, Password, JoinDate)
                           VALUES (?,?,?,?,?,?,?)""",
                        (sname, role, phone, email, salary, pwd, str(jdate))
                    )
                    st.success(f"✅ **{sname}** added as {role}!")
                except Exception as e:
                    st.error(f"❌ {e}")

elif page == "🎭 Events":
    page_header("🎭", "Events", "Exhibitions · Workshops · Tours · Lectures")

    tab1, tab2, tab3 = st.tabs(["📋 All Events", "➕ Add Event", "✅ Update Status"])

    with tab1:
        status_f = st.selectbox("Filter by Status", ["All","Upcoming","Ongoing","Completed","Cancelled"])
        if status_f == "All":
            df = run_query("""
                SELECT e.EventID, e.Title, e.EventType, g.Name AS Gallery,
                       e.StartDate, e.EndDate, e.Organizer, e.MaxSeats, e.Status
                FROM Event e LEFT JOIN Gallery g ON g.GalleryID = e.GalleryID
                ORDER BY e.StartDate DESC
            """)
        else:
            df = run_query("""
                SELECT e.EventID, e.Title, e.EventType, g.Name AS Gallery,
                       e.StartDate, e.EndDate, e.Organizer, e.MaxSeats, e.Status
                FROM Event e LEFT JOIN Gallery g ON g.GalleryID = e.GalleryID
                WHERE e.Status=? ORDER BY e.StartDate DESC
            """, (status_f,))
        st.dataframe(df, use_container_width=True, hide_index=True)

    with tab2:
        galleries = run_query("SELECT GalleryID, Name FROM Gallery")
        gal_opts  = {r.Name: r.GalleryID for r in galleries.itertuples()}

        with st.form("event_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            etitle  = c1.text_input("Event Title")
            etype   = c2.selectbox("Event Type", ["Exhibition","Workshop","Tour","Auction","Lecture","Concert"])
            gal     = c1.selectbox("Gallery / Venue", list(gal_opts.keys()))
            org     = c2.text_input("Organizer / Host")
            sdate   = c1.date_input("Start Date")
            edate   = c2.date_input("End Date")
            seats   = c1.number_input("Max Seats", min_value=10, step=10)

            submitted = st.form_submit_button("Create Event")
            if submitted:
                try:
                    run_write(
                        """INSERT INTO Event (Title, EventType, GalleryID, StartDate, EndDate, Organizer, MaxSeats)
                           VALUES (?,?,?,?,?,?,?)""",
                        (etitle, etype, gal_opts[gal], str(sdate), str(edate), org, int(seats))
                    )
                    st.success(f"✅ Event **{etitle}** scheduled!")
                except Exception as e:
                    st.error(f"❌ {e}")

    with tab3:
        ev_df    = run_query("SELECT EventID, Title, Status FROM Event WHERE Status != 'Completed'")
        ev_opts  = {f"#{r.EventID} — {r.Title}": r.EventID for r in ev_df.itertuples()}

        if ev_opts:
            with st.form("ev_status_form"):
                sel_ev    = st.selectbox("Select Event", list(ev_opts.keys()))
                new_stat  = st.selectbox("New Status", ["Ongoing","Completed","Cancelled"])
                submitted = st.form_submit_button("Update")
                if submitted:
                    run_write("UPDATE Event SET Status=? WHERE EventID=?",
                              (new_stat, ev_opts[sel_ev]))
                    st.success(f"✅ Event status updated to **{new_stat}**")
        else:
            st.info("No active events to update.")

elif page == "🔧 Maintenance":
    page_header("🔧", "Maintenance", "Restoration · Cleaning · Inspection Schedule")

    tab1, tab2, tab3 = st.tabs(["📋 All Records", "➕ Schedule Work", "✅ Mark Complete"])

    with tab1:
        df = run_query("""
            SELECT m.MaintenanceID, a.Title AS Artifact, s.Name AS Staff,
                   m.Type, m.Description, m.ScheduledOn, m.CompletedOn, m.Status
            FROM Maintenance m
            LEFT JOIN Artifact a ON a.ArtifactID = m.ArtifactID
            LEFT JOIN Staff    s ON s.StaffID    = m.StaffID
            ORDER BY m.ScheduledOn DESC
        """)
        st.dataframe(df, use_container_width=True, hide_index=True)

    with tab2:
        artifacts  = run_query("SELECT ArtifactID, Title FROM Artifact")
        conserv    = run_query("SELECT StaffID, Name FROM Staff WHERE Role='Conservator'")
        art_opts   = {r.Title: r.ArtifactID for r in artifacts.itertuples()}
        staff_opts = {r.Name: r.StaffID for r in conserv.itertuples()}

        with st.form("maint_form", clear_on_submit=True):
            c1, c2  = st.columns(2)
            sel_art = c1.selectbox("Artifact", list(art_opts.keys()))
            sel_stf = c2.selectbox("Assigned Conservator", list(staff_opts.keys()) or ["No Conservators"])
            mtype   = c1.selectbox("Work Type", ["Cleaning","Restoration","Inspection","Reframing","Other"])
            sched   = c2.date_input("Scheduled Date")
            desc    = st.text_area("Description / Notes")

            submitted = st.form_submit_button("Schedule Maintenance")
            if submitted:
                try:
                    run_write(
                        """INSERT INTO Maintenance (ArtifactID, StaffID, Type, Description, ScheduledOn)
                           VALUES (?,?,?,?,?)""",
                        (art_opts[sel_art],
                         staff_opts.get(sel_stf, None),
                         mtype, desc, str(sched))
                    )
                    st.success("✅ Maintenance scheduled!")
                except Exception as e:
                    st.error(f"❌ {e}")

    with tab3:
        pending = run_query("""
            SELECT m.MaintenanceID, a.Title, m.Type, m.Status
            FROM Maintenance m
            JOIN Artifact a ON a.ArtifactID = m.ArtifactID
            WHERE m.Status != 'Completed'
        """)
        pend_opts = {f"#{r.MaintenanceID} — {r.Title} ({r.Type})": r.MaintenanceID
                     for r in pending.itertuples()}

        if pend_opts:
            with st.form("maint_status"):
                sel_m    = st.selectbox("Select Work Order", list(pend_opts.keys()))
                new_stat = st.selectbox("Update Status", ["In Progress","Completed"])
                submitted = st.form_submit_button("Update")
                if submitted:
                    if new_stat == "Completed":
                        run_write("UPDATE Maintenance SET Status=?, CompletedOn=CURDATE() WHERE MaintenanceID=?",
                                  (new_stat, pend_opts[sel_m]))
                    else:
                        run_write("UPDATE Maintenance SET Status=? WHERE MaintenanceID=?",
                                  (new_stat, pend_opts[sel_m]))
                    st.success(f"✅ Work order marked as **{new_stat}**")
        else:
            st.success("🎉 No pending maintenance work!")

elif page == "🔑 Login":
    page_header("🔑", "Staff Login", "Authorised Personnel Only")

    col, _ = st.columns([1.2, 1])
    with col:
        with st.form("login_form"):
            sid = st.number_input("Staff ID", min_value=1, step=1)
            pwd = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")

            if submitted:
                result = run_query(
                    "SELECT Name, Role FROM Staff WHERE StaffID=? AND Password=?",
                    (int(sid), pwd)
                )
                if not result.empty:
                    name = result.iloc[0]["Name"]
                    role = result.iloc[0]["Role"]
                    st.success(f"✅ Welcome, **{name}** · {role}")
                else:
                    st.error("❌ Invalid credentials. Access denied.")

            