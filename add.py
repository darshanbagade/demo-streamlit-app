import streamlit as st
import numpy as np
import pandas as pd

st.title("Hello, Streamlit!")
# st.header("This is header")
# st.subheader("This is subheader")
# st.write(":streamlit: this is your first streamlit app")
# st.text("This is text")
# st.markdown("# Markdown")
# st.code("for i in range(5):print(i)",language='python')
# st.text_input("What is your name?")
# st.text_area("Write something..")
# st.number_input("Pick a number " , min_value = 0 , max_value = 100)
# st.slider("choose a range",0, 100)
# st.selectbox("Select a friut", ["Apple", "Banana", "Mango"])
# st.multiselect("choose toppings", ["Cheese", "Tomato", "Olives"])
# st.radio("Pick one", ["Opiton A", "Option B"])
# st.checkbox("I agree to the terms and copnditions ")


# conditions
# name  = st.text_input("Enter your name :")
# if st.button("Greet me "):
#     st.success(f"Hello, {name}")
#     st.success("How are you?")

#Displaying the data and charts
# df = pd.DataFrame(np.random.randn(10,2) , columns =['A','B'])
# st.line_chart(df)
# st.bar_chart(df)


#media layouts and advance widget
# st.sidebar.title("Navigation")
# st.image("https://images.stockcake.com/public/9/0/0/900ca585-62ce-44f5-8345-85faaa60a0b0_large/amused-monkey-face-stockcake.jpg", caption="Sample Image" )
# st.video("https://www.youtube.com/watch?v=hhcIsxONSnE")


#file uploading and caching topics
# upload_file = st.file_uploader("upload a csv",type='csv')
# if(upload_file):
#     df = pd.read_csv(upload_file)
#     st.dataframe(df)







# if st.button("Clicked me "):
#     st.success("Button Clicked!")

# if st.checkbox("Show details"):
#     st.info("Here are more details")



# radio with conditions
# option = st.radio("Choose view" , ["Show chart", "Show Table"])
# if option == "Show chart":
#     st.write("Chart would appear here")
# else:
#     st.write("Tabel would appear here")

with st.form("login_form"):
    username = st.text_input("Entet your username")
    password = st.text_input("Enter your password " , type='password')
    submitted = st.form_submit_button("Login")

    if submitted :
        st.success(f'Welcome {username}')
        st.success(f'Your password is {password}')