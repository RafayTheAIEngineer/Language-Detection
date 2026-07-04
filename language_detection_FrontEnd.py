import streamlit as st 
import requests

st.set_page_config(page_title="AI-Language-Detection", page_icon="🙍‍♂️", layout="wide")

st.sidebar.title('🌏Language Detection App')
st.sidebar.write('Type any text in this app and our app will recognize its language!')
st.sidebar.info('FastAPI Backend + Streamlit Frontend')

# Main Screen Setup
st.title('Recognize Language🙍‍♂️')
user_text = st.text_area('Yahan apna text type karein:', height=150)

if st.button('Recognize Language🚀'):
    if user_text:
        st.success(f'You have written: {user_text}')

        api_url = 'https://language-detection-api-nqyv.onrender.com/detect-language'

        data = {
            'text' : user_text
        }

        with st.spinner():
            try:
                response = requests.post(api_url, json=data)
                if response.status_code == 200 :
                    result = response.json()
                    st.success(f"Recognize Language : **{result['language_name']}**")

                    with st.expander('See further details'):
                        st.write(f"**Original Text:** {result['original_text']}")
                        st.write(f"**Language Code:** {result['language']}")

                else :
                    error_data = response.json()
                    st.error(error_data.get('detail', 'Any issue occurs, we are fixing this issue'))

            except requests.exceptions.ConnectionError:
                st.error('Cannot connect to backend server. Is your FastAPI server running?')
    else:
        st.warning('Please enter some text first.')


# Footer Section
st.markdown("---") # Yeh ek horizontal line banayega
st.write("Developed by Rafay")