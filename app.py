import streamlit as st
from search_engine import fetch_business_leads

st.set_page_config(page_title="Auto Lead Gen & Outreach Engine", layout="wide")

st.title("🤖 Automated Lead Generation & Outreach Engine")
st.write("Find business leads, extract contact details, and prepare automated outreach.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    category = st.text_input("Enter Business Category", placeholder="e.g. Dental Clinics, Restaurants")

with col2:
    city = st.text_input("Enter City / Location", placeholder="e.g. Austin, Lahore")

if st.button("🚀 Start Lead Search", type="primary"):
    if not category or not city:
        st.warning("Please enter both category and city!")
    else:
        with st.spinner("Fetching businesses and extracting email addresses..."):
            df_leads = fetch_business_leads(category, city)
            
        st.success(f"Found {len(df_leads)} leads for **{category}** in **{city}**!")
        
        # Display Results Table
        st.subheader("📋 Extracted Lead Data")
        st.dataframe(df_leads, use_container_width=True)

