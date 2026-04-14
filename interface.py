import streamlit as st

from analysis import analyze_resume # method in analysis.py

st.set_page_config('Resume Analyzer',page_icon='🛠️')

st.title('RESUME ANALYZER USING AI📚💻✍🏼📓')

st.header(':blue[AI powered Resume analyzer with given Job description using AI🤖]')

st.subheader('''This page helps you to comapre the resume and the given job description and provide ATS score, Probability , Skill match, SWOT analysis etc.. 📌''')

st.sidebar.subheader('Drop your resume here📑')

pdf_doc = st.sidebar.file_uploader('Click here', type =['pdf'])

st.sidebar.markdown('Designed by Gabrilla Sabadini 👨🏻‍💻')
st.sidebar.markdown('Git hub : https://github.com/gabrillasabadini/resume_anayzer.ai')


job_des = st.text_area('Copy and paste the JD here✍️', max_chars=10000)

submit = st.button('Get Results🎯')

if submit:
    with st.spinner('Loading....⌛'):
        analyze_resume(pdf_doc,job_des)
