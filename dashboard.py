import streamlit as st
import pandas as pd
from dataclasses import asdict
from main import simulate, alerts
st.set_page_config(page_title="Hospital IoT Digital Twin",page_icon="🏥",layout="wide")
st.title("Hospital IoT Digital Twin")
st.caption("CONNECTED EQUIPMENT / DIGITAL REPLAY")
st.warning("Simulated devices and thresholds only. Do not use for clinical or operational alarms.")
ward=st.sidebar.selectbox("Ward",["ICU","ER","General"])
device=st.sidebar.selectbox("Device",["pump-01","monitor-02","ventilator-03"])
count=st.sidebar.slider("Number of simulated readings",12,480,60)
start=st.sidebar.slider("Starting sequence",0,400,0)
if st.button("Run telemetry replay",type="primary"):
    rows=[]
    for seq in range(start,start+count):
        r=simulate(seq,device,ward)
        rows.append({**asdict(r),"alerts":", ".join(alerts(r))})
    st.session_state["rows"]=rows
if "rows" in st.session_state:
    st.header("Results")
    df=pd.DataFrame(st.session_state["rows"])
    a,b,c=st.columns(3)
    a.metric("Samples",len(df));b.metric("Alerted samples",int((df.alerts!="").sum()));c.metric("Last battery",f"{df.battery.iloc[-1]:.1f}%")
    tabs=st.tabs(["Temperature","Vibration","Battery","Event log"])
    for tab,field in zip(tabs[:3],["temperature","vibration","battery"]):
        with tab: st.line_chart(df.set_index("sequence")[[field]])
    with tabs[3]:
        st.dataframe(df[df.alerts!=""])
    st.download_button("Export telemetry CSV",df.to_csv(index=False),"telemetry.csv","text/csv")
st.info("For MQTT and Node-RED, see the separate Docker Compose instructions in README.")
