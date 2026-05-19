import streamlit as st
import pandas as pd
import pickle

model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

st.title("Texas Salary Prediction")

st.write("Enter values")

# simple inputs
hrly_rate = st.number_input("HRLY RATE", 0.0)
hrs_per_wk = st.number_input("HRS PER WK", 0.0)
experience = st.number_input("EXPERIENCE", 0)

agency = st.text_input("AGENCY NAME")
class_title = st.text_input("CLASS TITLE")

gender = st.selectbox("GENDER", ["MALE", "FEMALE"])
ethnicity = st.selectbox("ETHNICITY", ["ASIAN", "BLACK", "HISPANIC", "WHITE"])

if st.button("Predict"):

    input_df = pd.DataFrame(0, index=[0], columns=columns)

    # numeric
    if "HRLY RATE" in columns:
        input_df["HRLY RATE"] = hrly_rate
    if "HRS PER WK" in columns:
        input_df["HRS PER WK"] = hrs_per_wk
    if "EXPERIENCE" in columns:
        input_df["EXPERIENCE"] = experience

    # categorical one-hot style
    agency_col = f"AGENCY NAME_{agency}"
    class_col = f"CLASS TITLE_{class_title}"
    gender_col = f"GENDER_{gender}"
    eth_col = f"ETHNICITY_{ethnicity}"

    for col in [agency_col, class_col, gender_col, eth_col]:
        if col in input_df.columns:
            input_df[col] = 1

    prediction = model.predict(input_df)

    st.success(f"Predicted Salary: {prediction[0]}")