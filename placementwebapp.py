import numpy as np
import pickle
import streamlit as st
from sklearn.preprocessing import LabelEncoder

# Function to load the saved model
def load_model():
    try:
        model = pickle.load(open('model.pkl', 'rb'))
        return model
    except FileNotFoundError:
        st.error("Model file not found. Please ensure the model file exists at the specified path.")

# Function for placement prediction
def placement_prediction(model, input_data):
    # Making prediction
    prediction = model.predict(input_data)

    if prediction[0] == 0: 
        return 'Not Placed'
    else:
        return 'Placed'

# Function to display welcome page
def welcome_page():
    st.title('Student Placement Prediction Web App')
    st.write('This web app predicts whether a student will be placed or not based on given attributes.')

    st.subheader('How to Use:')
    st.write("""
    1. Enter the student's details in the input fields provided.
    2. Click the 'Placement Prediction Result' button.
    """)

# Function to display prediction page
def prediction_page(model):
    st.title('Placement Prediction Result')
    Age = st.text_input('Age of the student')
    Gender = st.selectbox('Gender of the student', ['Male', 'Female'])
    Stream = st.selectbox('Stream of the student', ['Computer Science', 'Electrical Engineering', 'Mechanical Engineering', 'Civil Engineering', 'Other'])
    Internships = st.text_input('Number of Internships')
    CGPA = st.text_input('CGPA')
    Hostel = st.selectbox('Hostel', ['Yes', 'No'])
    HistoryOfBacklogs = st.text_input('History of Backlogs')

    # Mapping categorical values to numerical
    Gender = 1 if Gender == 'Male' else 0
    Hostel = 1 if Hostel == 'Yes' else 0

    # Label encode 'Stream' feature
    stream_encoder = LabelEncoder()
    Stream_encoded = stream_encoder.fit_transform([Stream])

    # Reshape input data into a 2D array
    input_data = np.array([[Age, Gender, Stream_encoded[0], Internships, CGPA, Hostel, HistoryOfBacklogs]])

    # Creating a button for prediction
    if st.button('Placement Prediction Result'):
        prediction = placement_prediction(model, input_data)
        if prediction == 'Placed':
            st.success('Prediction: ' + prediction)
        else:
            st.error('Prediction: ' + prediction)

# Main function to manage page navigation and model loading
def main():
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("", ["Home", "Placement Prediction"])

    model = load_model()  # Load the model

    if page == "Home":
        welcome_page()
    elif page == "Placement Prediction":
        if model:
            prediction_page(model)
        else:
            st.error("Failed to load the model. Please check the model file path.")

if __name__ == '__main__':
    main()
