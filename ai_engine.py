import streamlit as st
from search_engine import fetch_business_leads
from ai_engine import generate_personalized_email

st.set_page_config(page_title="Auto Lead Gen & Outreach Engine", layout="wide")

st.title("🤖 Automated Lead Generation & Outreach Engine")
st.write("Find business leads, extract contact details, and generate AI-personalized outreach emails.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    category = st.text_input("Enter Business Category", placeholder="e.g. Dental Clinics, Restaurants")

with col2:
    city = st.text_input("Enter City / Location", placeholder="e.g. Austin, Lahore")

if st.button("🚀 Start Lead Search & Outreach", type="primary"):
    if not category or not city:
        st.warning("Please enter both category and city!")
    else:
        with st.spinner("Fetching businesses, scraping emails, and running AI generation..."):
            df_leads = fetch_business_leads(category, city)
            
            # AI Email Generation Loop for qualified leads
            ai_emails = []
            outreach_logs = []

            for _, row in df_leads.iterrows():
                if row["Status"] == "Ready for Outreach":
                    email_body = generate_personalized_email(
                        row["Business Name"], category, row["Rating"], city
                    )
                    ai_emails.append(email_body)
                    outreach_logs.append("Queued for Sending")
                else:
                    ai_emails.append("N/A (Skipped)")
                    outreach_logs.append(row["Status"])

            df_leads["Generated Email Pitch"] = ai_emails
            df_leads["Outreach Log"] = outreach_logs

        st.success(f"Execution Completed for **{category}** in **{city}**!")
        
        # Display Results Table
        st.subheader("📋 Extracted Leads & AI Outreach Pipeline")
        st.dataframe(df_leads, use_container_width=True)

        # Show Generated Pitch Preview
        st.divider()
        st.subheader("✉️ Sample AI Personalized Pitch")
        qualified_leads = df_leads[df_leads["Status"] == "Ready for Outreach"]
        
        if not qualified_leads.empty:
            sample_lead = qualified_leads.iloc[0]
            st.info(f"**Target:** {sample_lead['Business Name']} ({sample_lead['Email']})")
            st.code(sample_lead["Generated Email Pitch"], language="markdown")
        else:
            st.warning("No qualified leads found for email generation.")