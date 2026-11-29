import json
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Finals Study Planner", page_icon="☕", layout="wide")

DATA_FILE = Path("planner_progress.json")

# Cohesive Dark Brown & Cream Beige palette: (card_bg, text_color, border_accent)
COURSE_STYLES = {
    "MGMT 3140": ("#F5EFE6", "#2B1B12", "#4A2E1B"),  # Warm Cream & Deep Espresso
    "ISOM 3400": ("#EDE2D2", "#24160E", "#6B4226"),  # Latte Beige & Roasted Umber
    "MGMT 3110": ("#F8F2E8", "#342014", "#8C583A"),  # Soft Alabaster Cream & Cinnamon Brown
    "MGMT 3120": ("#E6D6C1", "#1E120B", "#3E2718"),  # Rich Biscuit Beige & Dark Mocha
}

SPLIT_STYLES = {
    "70%": ("#4A2E1B", "#FDF8F0"),   # Dark Espresso pill with Cream text (Primary)
    "30%": ("#DFCBB0", "#2B1B12"),   # Warm Beige pill with Dark Brown text (Maintenance)
    "100%": ("#2B1B12", "#F8F2E8"),  # Deepest Roast pill with Cream text (Full Focus)
}

st.markdown(
    """
    <style>
        .stApp {
            background-color: #FAF6F0;
            color: #2B1B12;
        }
        .day-banner {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 14px;
            border-radius: 10px;
            margin-bottom: 10px;
            background: linear-gradient(90deg, #EFE4D4 0%, #F8F2E8 100%);
            border-left: 5px solid #4A2E1B;
            border: 1px solid #DECBB2;
            border-left-width: 5px;
        }
        .day-title {
            font-weight: 700;
            font-size: 1.02rem;
            color: #24160E;
        }
        .phase-pill {
            font-size: 0.78rem;
            font-weight: 600;
            padding: 3px 10px;
            border-radius: 999px;
            background: #4A2E1B;
            color: #FDF8F0;
        }
        .tag-pill {
            display: inline-block;
            font-size: 0.76rem;
            font-weight: 700;
            padding: 2px 10px;
            border-radius: 999px;
            margin-right: 6px;
            margin-bottom: 4px;
            border: 1px solid #C7B094;
        }
        .task-detail {
            margin-left: 28px;
            margin-top: -4px;
            margin-bottom: 8px;
            font-size: 0.88rem;
            color: #5C3D28;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- INITIAL SCHEDULE DATA ---
SCHEDULE = [
    {
        "date": "Sun, Nov 29",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d1_1", "course": "MGMT 3140", "split": "70%", "title": "Type notes: 08 International Negotiations.pdf & 09 Moms Video Analysis.pdf", "detail": "Focus on cross-cultural negotiation frameworks, communication styles, and video case takeaways."},
            {"id": "d1_2", "course": "ISOM 3400", "split": "30%", "title": "Build Python CLI Calculator (Functions + try/except)", "detail": "Practice professor's tip: support +, -, *, /, ZeroDivisionError, ValueError, and a while loop."},
        ],
    },
    {
        "date": "Mon, Nov 30",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d2_1", "course": "MGMT 3140", "split": "70%", "title": "Type notes: 10 AI in Negotiations.pdf & 11 Coalitions.pdf", "detail": "Extract coalition formation dynamics, blocking coalitions, and AI negotiation advantages/risks."},
            {"id": "d2_2", "course": "ISOM 3400", "split": "30%", "title": "OOP Classes & Inheritance Drill", "detail": "Write a parent & child class from scratch using __init__, __del__, member properties, and methods."},
        ],
    },
    {
        "date": "Tue, Dec 1",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d3_1", "course": "MGMT 3140", "split": "70%", "title": "Type notes: 12 Viking Pt 1.pdf & 13 Viking Pt 2: Nason v. Franklin.pdf", "detail": "Map BATNA, reservation points, ZOPA, and multi-issue trade-offs across both Viking parts."},
            {"id": "d3_2", "course": "MGMT 3110", "split": "30%", "title": "Type missing Lecture 19 notes", "detail": "Complete your final missing lecture note file so MGMT 3110 notes are 100% done."},
        ],
    },
    {
        "date": "Wed, Dec 2",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d4_1", "course": "MGMT 3140", "split": "70%", "title": "Type notes: 13 Capstone Negotiation.pdf & 13 Conclusion.pdf", "detail": "Finish all post-midterm slide decks and synthesize overarching course principles."},
            {"id": "d4_2", "course": "ISOM 3400", "split": "30%", "title": "Lists of Objects & Exception Raising", "detail": "Practice storing custom class instances in a list, filtering them, and using raise + else/finally."},
        ],
    },
    {
        "date": "Thu, Dec 3",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d5_1", "course": "MGMT 3140", "split": "70%", "title": "Review Midterm Notes (Files 01 to 06 Travelexis)", "detail": "Skim 01 Distributive, 02-1 Style, 02-2 Integrative, 03 Texoil, 04-05 Job/Brookside, 06 Travelexis."},
            {"id": "d5_2", "course": "MGMT 3120", "split": "30%", "title": "Import typed notes onto iPad & touch up Lec 11–15", "detail": "Sync your typed notes to your iPad and clean up formatting for the first half of post-midterm lectures."},
        ],
    },
    {
        "date": "Fri, Dec 4",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d6_1", "course": "MGMT 3140", "split": "70%", "title": "Complete Official 3140 Practice Question Exercise", "detail": "Do the practice set under timed conditions, then grade and annotate every missed concept."},
            {"id": "d6_2", "course": "ISOM 3400", "split": "30%", "title": "BeautifulSoup Parsing & Safety Guards", "detail": "Practice BeautifulSoup(html, 'lxml'), find/find_all, select/select_one, .get(), and if tag is not None checks."},
        ],
    },
    {
        "date": "Sat, Dec 5",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d7_1", "course": "MGMT 3140", "split": "70%", "title": "Non-stop AI Scenario Drills (Focus: Lec 08–13)", "detail": "Generate AI case scenarios testing coalitions, international nuances, disputes, and integrative trade-offs."},
            {"id": "d7_2", "course": "MGMT 3110", "split": "30%", "title": "Light Review: MGMT 3110 Lectures 10–13", "detail": "Read through your typed post-midterm notes to keep concepts warm ahead of next week."},
        ],
    },
    {
        "date": "Sun, Dec 6",
        "phase": "Phase 1: Sprint to MGMT 3140",
        "tasks": [
            {"id": "d8_1", "course": "MGMT 3140", "split": "70%", "title": "Final Cumulative Sweep & Cheat-Sheet Summary", "detail": "Review 1-page summary of Lec 01–13 frameworks and mistakes from the practice exercise. Sleep early."},
            {"id": "d8_2", "course": "ISOM 3400", "split": "30%", "title": "Quick Streamlit & Pandas Syntax Warmup", "detail": "Review st.title, st.subheader, st.write, st.slider, pd.DataFrame, and np.random.randint."},
        ],
    },
    {
        "date": "Mon, Dec 7 — EXAM: MGMT 3140 (12:30–15:30)",
        "phase": "Phase 2: Coding & Business Apps (ISOM 3400)",
        "tasks": [
            {"id": "d9_1", "course": "ISOM 3400", "split": "70%", "title": "Post-Exam Session (17:00–19:00): Official 3400 Practice Exercise", "detail": "Attempt the official ISOM 3400 practice questions to pinpoint Part A vs Part B weak spots."},
            {"id": "d9_2", "course": "MGMT 3120", "split": "30%", "title": "Finish iPad Note Touch-Ups (Lec 16–20)", "detail": "Complete all remaining formatting touch-ups on your iPad so 3120 is 100% drill-ready."},
        ],
    },
    {
        "date": "Tue, Dec 8",
        "phase": "Phase 2: Coding & Business Apps (ISOM 3400)",
        "tasks": [
            {"id": "d10_1", "course": "ISOM 3400", "split": "70%", "title": "Part A Code-Writing Drill: OOP, Inheritance & Calculator", "detail": "Write classes, __init__/__del__, inheritance, and calculator logic in VS Code without AI autocomplete."},
            {"id": "d10_2", "course": "MGMT 3110", "split": "30%", "title": "Review MGMT 3110 Lectures 14–19", "detail": "Read through the second half of your post-midterm notes and highlight testable definitions."},
        ],
    },
    {
        "date": "Wed, Dec 9",
        "phase": "Phase 2: Coding & Business Apps (ISOM 3400)",
        "tasks": [
            {"id": "d11_1", "course": "ISOM 3400", "split": "70%", "title": "Part B Drill: BeautifulSoup + Streamlit + Pandas/NumPy", "detail": "Build a mini Streamlit app displaying a DataFrame with np.random.randint() & st.slider(), plus BS4 drills."},
            {"id": "d11_2", "course": "MGMT 3110", "split": "30%", "title": "AI Practice Questions: MGMT 3110 (Lec 10–19)", "detail": "Run 20–25 AI-generated MC/short-answer questions on post-midterm topics."},
        ],
    },
    {
        "date": "Thu, Dec 10",
        "phase": "Phase 2: Coding & Business Apps (ISOM 3400)",
        "tasks": [
            {"id": "d12_1", "course": "ISOM 3400", "split": "70%", "title": "Full Timed AI Mock Exam (Part A Code + Part B MC)", "detail": "Simulate exam timing: write Part A functions/classes from scratch and solve Part B BS4/Streamlit MCQs."},
            {"id": "d12_2", "course": "MGMT 3120", "split": "30%", "title": "Light Review: MGMT 3120 Lectures 11–15 on iPad", "detail": "Annotate key models and frameworks on your iPad notes."},
        ],
    },
    {
        "date": "Fri, Dec 11",
        "phase": "Phase 2: Coding & Business Apps (ISOM 3400)",
        "tasks": [
            {"id": "d13_1", "course": "ISOM 3400", "split": "70%", "title": "Re-code Missed Problems & Review Syntax Edge Cases", "detail": "Double-check try/except/else/finally order, None checks before .get_text(), and OOP syntax. Sleep early!"},
            {"id": "d13_2", "course": "MGMT 3110", "split": "30%", "title": "Skim MGMT 3110 Midterm Notes (Lectures 1–9)", "detail": "Quick cumulative refresher on foundational concepts from before the midterm."},
        ],
    },
    {
        "date": "Sat, Dec 12 — EXAM: ISOM 3400 (09:00–11:00)",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d14_1", "course": "MGMT 3110", "split": "70%", "title": "Post-Exam Session (13:00–15:00): Deep Review Lec 10–19", "detail": "After lunch/rest, review all post-midterm lectures and generate your first big batch of AI drills."},
            {"id": "d14_2", "course": "MGMT 3120", "split": "30%", "title": "Light Review: MGMT 3120 Lectures 16–20 on iPad", "detail": "Read through the final 5 lectures on your iPad so all 20 lectures have been reviewed once."},
        ],
    },
    {
        "date": "Sun, Dec 13",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d15_1", "course": "MGMT 3110", "split": "70%", "title": "Non-stop AI Practice Drills (70% Lec 10–19, 30% Lec 1–9)", "detail": "Generate cumulative quizzes and case questions; log every tricky concept."},
            {"id": "d15_2", "course": "MGMT 3120", "split": "30%", "title": "AI Practice Questions: MGMT 3120 (Lec 11–20)", "detail": "Do one 20-question AI quiz on post-midterm 3120 material."},
        ],
    },
    {
        "date": "Mon, Dec 14",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d16_1", "course": "MGMT 3110", "split": "70%", "title": "Final 3110 Mock Drills & Weak-Spot Review", "detail": "Focus on missed AI questions and compare frameworks across Lectures 1–19."},
            {"id": "d16_2", "course": "MGMT 3120", "split": "30%", "title": "Skim MGMT 3120 Midterm Notes (Lectures 1–10)", "detail": "Review pre-midterm iPad notes for cumulative awareness."},
        ],
    },
    {
        "date": "Tue, Dec 15 — EXAM: MGMT 3110 (12:30–15:30)",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d17_1", "course": "MGMT 3120", "split": "100%", "title": "Post-Exam Session (17:00–19:00): MGMT 3120 Lec 11–15 Drills", "detail": "Only 1 exam left! Dive into AI practice drills covering Lectures 11–15."},
        ],
    },
    {
        "date": "Wed, Dec 16",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d18_1", "course": "MGMT 3120", "split": "100%", "title": "MGMT 3120 Lec 16–20 Deep Dive & Non-stop AI Drills", "detail": "Generate AI application questions and scenario drills on Lectures 16–20 + skim Lec 1–10."},
        ],
    },
    {
        "date": "Thu, Dec 17",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d19_1", "course": "MGMT 3120", "split": "100%", "title": "Full Cumulative AI Mock Exam (70% Lec 11–20, 30% Lec 1–10)", "detail": "Final marathon of AI exercises, review flagged iPad notes, and get a full night's sleep."},
        ],
    },
    {
        "date": "Fri, Dec 18 — FINAL EXAM: MGMT 3120 (12:30–15:30)",
        "phase": "Phase 3: MGMT 3110 & 3120 Finish Line",
        "tasks": [
            {"id": "d20_1", "course": "MGMT 3120", "split": "100%", "title": "Morning Light Review & Exam Ready!", "detail": "Quick 30-min scan of your iPad summary highlights before 12:30. Enjoy winter break!"},
        ],
    },
]


def render_badge(text: str, bg: str, fg: str) -> str:
    return f'<span class="tag-pill" style="background:{bg};color:{fg};">{text}</span>'


def load_state():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    return {"checked": {}, "custom": {}}


def save_state(state):
    DATA_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


state = load_state()

# --- HEADER & PROGRESS METRICS ---
st.title("☕ Fall 2026 Finals Study Planner")
st.caption("70% Primary Exam Focus / 30% Interspersed Maintenance • Dark Brown & Cream Beige palette • Auto-saved to `planner_progress.json`")

all_tasks = []
for day in SCHEDULE:
    all_tasks.extend(day["tasks"])
    all_tasks.extend(state["custom"].get(day["date"], []))

total_count = len(all_tasks)
done_count = sum(1 for t in all_tasks if state["checked"].get(t["id"], False))
pct = int((done_count / total_count) * 100) if total_count else 0

st.progress(pct / 100, text=f"Overall Readiness: {done_count}/{total_count} tasks completed ({pct}%)")

# Course cards in cohesive cream beige & dark brown tones
cols = st.columns(4)
courses = [
    ("MGMT 3140", "Dec 7 • 12:30"),
    ("ISOM 3400", "Dec 12 • 09:00"),
    ("MGMT 3110", "Dec 15 • 12:30"),
    ("MGMT 3120", "Dec 18 • 12:30"),
]
for col, (cname, exam_time) in zip(cols, courses):
    bg, fg, accent = COURSE_STYLES[cname]
    c_tasks = [t for t in all_tasks if t["course"] == cname]
    c_done = sum(1 for t in c_tasks if state["checked"].get(t["id"], False))
    c_pct = int((c_done / len(c_tasks)) * 100) if c_tasks else 0
    col.markdown(
        f"""
        <div style="padding:12px 14px;border-radius:12px;border:1px solid #D6C3A9;border-top:4px solid {accent};background:{bg};color:{fg};">
            <div style="font-weight:800;font-size:1rem;">{cname}</div>
            <div style="font-size:0.8rem;color:#5C3D28;">Exam: {exam_time}</div>
            <div style="font-size:1.4rem;font-weight:800;margin-top:6px;color:{accent};">{c_pct}%</div>
            <div style="font-size:0.8rem;color:#4A2E1B;">{c_done}/{len(c_tasks)} tasks done</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.divider()

# --- FILTERS ---
f1, f2, f3 = st.columns([2, 2, 1])
course_filter = f1.selectbox("Filter by Course", ["All Courses", "MGMT 3140", "ISOM 3400", "MGMT 3110", "MGMT 3120"])
phase_filter = f2.selectbox("Filter by Phase", ["All Phases", "Phase 1: Sprint to MGMT 3140", "Phase 2: Coding & Business Apps (ISOM 3400)", "Phase 3: MGMT 3110 & 3120 Finish Line"])
hide_done = f3.checkbox("Hide completed tasks", value=False)

# --- RENDER DAYS ---
for day in SCHEDULE:
    if phase_filter != "All Phases" and day["phase"] != phase_filter:
        continue

    day_all_tasks = day["tasks"] + state["custom"].get(day["date"], [])
    day_done = sum(1 for t in day_all_tasks if state["checked"].get(t["id"], False))
    day_pct = day_done / len(day_all_tasks) if day_all_tasks else 0.0

    day_tasks = day_all_tasks
    if course_filter != "All Courses":
        day_tasks = [t for t in day_tasks if t["course"] == course_filter]
    if hide_done:
        day_tasks = [t for t in day_tasks if not state["checked"].get(t["id"], False)]

    if not day_tasks and (course_filter != "All Courses" or hide_done):
        continue

    with st.expander(f"📅 {day['date']}", expanded=True):
        st.markdown(
            f"""
            <div class="day-banner">
                <span class="day-title">{day['date']}</span>
                <span class="phase-pill">{day['phase']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(day_pct, text=f"Day progress: {day_done}/{len(day_all_tasks)}")

        for task in day_tasks:
            checked = state["checked"].get(task["id"], False)
            c_bg, c_fg, _ = COURSE_STYLES[task["course"]]
            s_bg, s_fg = SPLIT_STYLES.get(task["split"], ("#E6D6C1", "#2B1B12"))

            st.markdown(
                render_badge(task["course"], c_bg, c_fg) + render_badge(f"{task['split']} Focus", s_bg, s_fg),
                unsafe_allow_html=True,
            )
            new_val = st.checkbox(task["title"], value=checked, key=task["id"])
            if task.get("detail"):
                st.markdown(f'<div class="task-detail">↳ {task["detail"]}</div>', unsafe_allow_html=True)
            if new_val != checked:
                state["checked"][task["id"]] = new_val
                save_state(state)
                st.rerun()

        # Quick add custom task per day
        with st.form(key=f"add_{day['date']}", clear_on_submit=True):
            c1, c2, c3, c4 = st.columns([4, 2, 1.5, 1])
            new_title = c1.text_input("Add custom task", placeholder="Add extra drill or note...", label_visibility="collapsed")
            new_course = c2.selectbox("Course", ["MGMT 3140", "ISOM 3400", "MGMT 3110", "MGMT 3120"], label_visibility="collapsed")
            new_split = c3.selectbox("Split", ["70%", "30%"], label_visibility="collapsed")
            submitted = c4.form_submit_button("Add")
            if submitted and new_title.strip():
                custom_list = state["custom"].setdefault(day["date"], [])
                custom_list.append({
                    "id": f"custom_{day['date']}_{len(custom_list)}_{len(all_tasks)}",
                    "course": new_course,
                    "split": new_split,
                    "title": new_title.strip(),
                    "detail": "",
                })
                save_state(state)
                st.rerun()