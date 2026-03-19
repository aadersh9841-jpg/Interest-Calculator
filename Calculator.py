import streamlit as st

st.title("sample calculator")
st.header('Calculate simple interest')
st.write('This is our interest calculator.')
#st.write - To show in web page, full linu cha vaney
#col_1 - column maa output dekhaune, col_2 - column maa input linay, col_3 - column maa output dekhaune, col_4 - column maa input linay
col_1, col_2 = st.columns(2)
name = col_1.text_input('Enter your name ') #st.text_input - to take input from user, st.write - to show in web page, full linu cha vaney
st.write(f"Enter your name{name}")
principal = col_2.number_input('Enter the principal amount', step = 1000, min_value = 1000)
st.write(principal)

rate = col_1.number_input('Enter the rate of interest', step = 0.1)
st.write(rate)

time = col_2.number_input('Enter the time in years', step=1)
st.write(time)
agreed = st.checkbox("I agreed the terms and condition")
if agreed: 
    clicked = st.button("CALCULATE INTEREST")
    if clicked:
        Interest_rate = (principal * rate * time) / 100
        st.write(f'The interest rate of{name} is{Interest_rate}')



DOB = st.date_input('Enter your DOB', min_value = "1980-01-01")
st.write(DOB)




feedback = st.text_area('Enter your feedback')
st.write(f"Your feedback is {feedback}")

