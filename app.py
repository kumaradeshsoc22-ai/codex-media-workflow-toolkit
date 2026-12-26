from datetime import date, datetime, time, timedelta
import streamlit as st
from media_workflow.auth import require_access
from media_workflow.data import PRODUCTION_TEMPLATES, GEAR, DELIVERY_CHECKLIST, EXPORT_PRESETS
from media_workflow.planning import make_checklist, build_schedule
from media_workflow.exports import rows_to_csv

st.set_page_config(page_title="Media Production Workflow Toolkit", page_icon="🎬", layout="wide")
require_access()
st.markdown("""<style>
:root {--ink:#17212b;--muted:#687786;--accent:#d97732}
.block-container{padding-top:2rem;max-width:1200px} h1,h2,h3{letter-spacing:-.025em}
[data-testid="stMetric"]{background:#f4f6f8;border:1px solid #e6e9ed;padding:16px;border-radius:12px}
</style>""", unsafe_allow_html=True)
st.title("🎬 Media Production Workflow Toolkit")
st.caption("Plan the shoot. Protect the footage. Deliver with confidence.")

pages = ["Overview", "Production checklist", "Shoot-day schedule", "Camera & gear", "Post-production delivery", "Export settings"]
page = st.sidebar.radio("Workspace", pages)
st.sidebar.markdown("---")
st.sidebar.caption("Local-first planning tools. Your work stays in this browser session.")

if page == "Overview":
    st.subheader("A practical workspace for production teams")
    st.write("Build a prep checklist, map a shoot day, verify the kit, and prepare delivery versions from one lightweight toolkit.")
    cols = st.columns(3)
    for col, title, desc in zip(cols, ["Prep", "Shoot", "Deliver"], ["Generate a tailored production checklist.", "Sequence timed blocks and spot schedule overruns.", "Track post tasks and reference platform exports."]):
        with col:
            st.markdown(f"### {title}")
            st.write(desc)
    st.info("Choose a workspace from the sidebar. Checklists can be downloaded as CSV for sharing or printing.")

elif page == "Production checklist":
    st.header("Production checklist")
    kind = st.selectbox("Production type", list(PRODUCTION_TEMPLATES))
    title = st.text_input("Project name", "Untitled production")
    custom = st.text_area("Add custom tasks", placeholder="One task per line")
    items = make_checklist(kind, PRODUCTION_TEMPLATES[kind], custom.splitlines())
    st.caption(f"{len(items)} tasks · {title or 'Untitled production'}")
    checked = []
    for i, item in enumerate(items):
        checked.append(st.checkbox(item["task"], key=f"prod_{kind}_{i}"))
    st.download_button("Download checklist CSV", rows_to_csv(["Category", "Task", "Done"], [(kind, x["task"], done) for x, done in zip(items, checked)]), file_name="production-checklist.csv", mime="text/csv")

elif page == "Shoot-day schedule":
    st.header("Shoot-day schedule")
    c1,c2,c3 = st.columns(3)
    shoot_date = c1.date_input("Shoot date", date.today())
    call = c2.time_input("Crew call", time(7,0))
    wrap = c3.time_input("Target wrap", time(19,0))
    rows = st.session_state.setdefault("schedule_rows", [{"activity":"Crew call & unload","minutes":30},{"activity":"Lighting / camera prep","minutes":60},{"activity":"Block 1","minutes":120},{"activity":"Meal break","minutes":45},{"activity":"Block 2","minutes":150},{"activity":"Strike & media check","minutes":45}])
    with st.form("schedule_form"):
        edited = st.data_editor(rows, num_rows="dynamic", use_container_width=True, column_config={"activity":st.column_config.TextColumn("Activity", required=True),"minutes":st.column_config.NumberColumn("Minutes", min_value=1, step=5, required=True)})
        submitted = st.form_submit_button("Build schedule", type="primary")
    if submitted:
        try:
            start, finish = datetime.combine(shoot_date, call), datetime.combine(shoot_date, wrap)
            if finish <= start: finish = finish + timedelta(days=1)
            schedule = build_schedule(start, finish, edited)
            st.session_state.schedule_rows = edited
            st.session_state.schedule_result = schedule
        except (ValueError, TypeError, KeyError) as exc: st.error(str(exc))
    if "schedule_result" in st.session_state:
        schedule = st.session_state.schedule_result
        st.dataframe([{"Start":x["start"].strftime("%H:%M"),"End":x["end"].strftime("%H:%M"),"Activity":x["activity"],"Minutes":x["minutes"],"Status":"Over target wrap" if x["overrun"] else "On plan"} for x in schedule], use_container_width=True, hide_index=True)
        over = sum(x["overrun"] for x in schedule)
        st.warning(f"{over} block(s) extend past target wrap. Adjust durations or wrap time.") if over else st.success("All blocks fit within target wrap.")

elif page == "Camera & gear":
    st.header("Camera & gear checklist")
    st.write("Mark each item as packed. Add kit specific to this production.")
    extras = st.text_area("Custom gear items", placeholder="One item per line")
    rows=[]
    for group, gear in GEAR.items():
        with st.expander(group, expanded=True):
            for i, item in enumerate(gear):
                packed=st.checkbox(item,key=f"gear_{group}_{i}")
                rows.append((group,item,packed))
    for i,item in enumerate(x.strip() for x in extras.splitlines() if x.strip()):
        packed=st.checkbox(item,key=f"gear_custom_{i}"); rows.append(("Custom",item,packed))
    done=sum(x[2] for x in rows); st.progress(done/len(rows) if rows else 0, text=f"{done} of {len(rows)} packed")
    st.download_button("Download gear checklist CSV",rows_to_csv(["Category", "Item", "Packed"], rows),file_name="gear-checklist.csv",mime="text/csv")

elif page == "Post-production delivery":
    st.header("Post-production delivery")
    project=st.text_input("Project name","Untitled production")
    states=[]
    for i,item in enumerate(DELIVERY_CHECKLIST): states.append(st.checkbox(item,key=f"delivery_{i}"))
    finished=sum(states); st.progress(finished/len(states),text=f"{finished} of {len(states)} complete")
    csv=rows_to_csv(["Project", "Task", "Complete"], [(project, task, ok) for task, ok in zip(DELIVERY_CHECKLIST, states)])
    st.download_button("Download delivery checklist CSV",csv,file_name="delivery-checklist.csv",mime="text/csv")

else:
    st.header("Video export settings reference")
    st.caption("Practical starting points. Match the source frame rate and confirm current platform limits before final delivery.")
    platform=st.selectbox("Platform",[x["platform"] for x in EXPORT_PRESETS])
    selected=next(x for x in EXPORT_PRESETS if x["platform"]==platform)
    for label,key in [("Frame & resolution","frame"),("Codec & container","codec"),("Frame rate & data rate","rate"),("Notes","notes")]:
        st.markdown(f"**{label}**  \n{selected[key]}")
    st.subheader("All presets")
    st.dataframe(EXPORT_PRESETS,use_container_width=True,hide_index=True)
    st.markdown("Sources: [YouTube upload encoding recommendations](https://support.google.com/youtube/answer/1722171) · [TikTok creative guidance](https://ads.tiktok.com/business/library/SMB_Creative_Playbook_External.pdf)")
