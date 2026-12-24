"""Isolated reporting viewer, no broker or Supabase client."""
import json
import streamlit as st
st.set_page_config(page_title='OMEGA • Research',layout='wide')
st.caption('OMEGA   /   5B.96   /   PAPER RESEARCH')
st.title('Session review')
st.write('Choose the aggregate summary.json from an OMEGA_5B95 report. The file is sent to the Streamlit server for this session. Never upload journal files, secrets or broker data.')
f=st.file_uploader('Research summary',type=['json'])
if f:
    try:
        if f.size>1000000:raise ValueError()
        s=json.load(f)
        if s['orders_approved'] is not False or s['research_only'] is not True:raise ValueError()
        st.text(str(s['day'])+'   •   '+str(int(s['rows']))+' export rows')
        st.caption('Snapshot only. Lower Brier is better. Forecasts overlap. Spot scenarios exclude fills and contract P&L.')
        if s['issues']:st.warning('Source warnings exist. Review your local audit.')
        for title,fields,rows in s['sections']:
            st.text(title)
            if rows:st.table([dict(zip(fields,map(str,r))) for r in rows])
            else:st.caption('No eligible rows')
    except (ValueError,TypeError,KeyError,AttributeError):st.error('Choose a valid OMEGA summary.')
