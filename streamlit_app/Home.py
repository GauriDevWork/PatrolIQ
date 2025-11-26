import streamlit as st
st.set_page_config(page_title='PatrolIQ - Home', layout='wide')

def main():
    st.title('PatrolIQ - Smart Safety Analytics Platform')
    st.markdown('''This is a demo skeleton for PatrolIQ. Add your dataset to `data/raw/chicago_crimes.csv` and run preprocessing notebooks.''')
    st.info('Pages: Geographic Hotspots, Temporal Patterns, Dimensionality Reduction, Model Performance, MLflow Experiments')
    st.write('Files included in repo:')
    st.write('- src/ (preprocessing, clustering, dimensionality, visualization)')
    st.write('- notebooks/ (starter notebooks)')
    st.write('- streamlit_app/pages/ (multi-page app skeleton)')
