import streamlit as st
import pandas as pd 
import mysql.connector
import datetime
st.set_page_config(page_title="Emplyoee Management System",page_icon="https://img.freepik.com/premium-vector/employee-management-flat-illustration_120816-55421.jpg")
st.title("EMPLOYEE MANAGEMENT SYSTEM")
choice=st.sidebar.selectbox("My Menu",("Home","Employee","Admin","Employee Handbook Documents"))
if(choice=="Home"):
    st.image("https://png.pngtree.com/png-vector/20230912/ourmid/pngtree-hr-department-human-resources-manager-searching-for-new-employees-png-image_10023427.png")
    st.markdown("<center><h1>WELCOME</hl><center>",unsafe_allow_html=True)
    st.write("This is a web application developed by Ashley as a part of training project.")
elif(choice=="Employee"):
    if 'login' not in st.session_state:
        st.session_state['login']=False
    uid=st.text_input("Enter Employee ID")
    upwd=st.text_input("Enter Password")
    btn=st.button("Login")
    if btn:
        mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
        c=mydb.custor()
        c.execute("select * from employee")
        for r in c:
            if(r[0]==eid and r[1]==pwd):
               st.session_state['alogin']=True
               break
        if(not st.session.state['login']):
            st.write("Incorrect ID or Password")
    if(st.session_state['login']):
        st.write("Login Successful")
        choice2=st.selectbox("Features",("None","View All Departments","View Your Department"))
        if(choice2=="View All Departments"):
            mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
            df=pd.read_sql("select * from departments",mydb)
            st.dataframe(df)
        elif(choice2=="Request to change Department"):
            eif=st.text_input("Enter your Department ID")
            deid=st.text_input("Enter your Department Name")
            delocation=st.text("Enter your Department Location")
            btn2=st.button("Submit Department change request ")
            if btn2:  
                iid=str(datetime.datetime.now())
                mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
                c=mydb.cursor()
                c.execute("insert into department values(%s,%s,%s)",(eif,deid,delocation))
                mydb.commit()
                st.header("Your Department change request has been sucessfully submitted ")
elif(choice=="Admin"):
    if 'alogin' not in st.session_state:
        st.session_state['alogin']=False
    aid=st.text_input("Enter Admin ID")
    apwd=st.text_input("Enter Password")
    btn=st.button("Login")
    if btn:
        mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
        c=mydb.custor()
        c.execute("select * from department")
        for r in c:
            if(r[0]==aid and r[1]==apwd):
               st.session_state['alogin']=True
               break
        if(not st.session.state['alogin']):
            st.write("Incorrect ID or Password")
    if(st.session_state['alogin']):
        st.write("Login Successful")
        choice2=st.selectbox("Features",("None","View All Departments","View Department"))
        if(choice2=="View All Departments"):
            mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
            df=pd.read_sql("select * from department",mydb)
            st.dataframe(df)
        elif(choice2=="Change Department"):
            eif=st.text_input("Change Department ID")
            deid=st.text_input("Change Department Name")
            delocation=st.text("Change Department Location")
            btn2=st.button("Change Department")
            if btn2:  
                mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
                c=mydb.cursor()
                c.execute("Change department values(%s,%s,%s)",(eif,deid,delocation))
                mydb.commit()
                st.header("Department has been changed Sucessfully")
        elif(choice2=="Add Department"):
            eif=st.text_input("Enter Department ID")
            deid=st.text_input("Enter Department Name")
            delocation=st.text("Enter Department Location")
            btn2=st.button("Add Department")
            if btn2:  
                mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
                c=mydb.cursor()
                c.execute("insert into department values(%s,%s,%s)",(deid,))
                mydb.commit()
                st.header("Department has been added Sucessfully")
        elif(choice2=="Delete Department"):
            eif=st.text_input("Enter Department ID")
            deid=st.text_input("Enter Department Name")
            delocation=st.text("Enter Department Location")
            btn2=st.button("Delete Department")
            if btn2:  
                mydb=mysql.connector.connect(host="localhost",user="root",password="Arozetta@#0505",database="employeemanagement")
                c=mydb.cursor()
                c.execute("insert into department values(%s,%s,%s)",(deid,))
                mydb.commit()
                st.header("Department has been Delete Sucessfully")
elif(choice=="Employee Handbook Documents"):
    choice3=st.selectbox("Choose Employee Handbook Documents",("None","Company Policies","Hourly Schedules","Human Resource Document"))
    if(choice3=="Company Policies"):
      st.markdown("<iframe src='https://www.lisc.org/media/filer_public/93/dd/93ddc43d-3917-4361-8381-70c1f0a5de54/sample_policy_and_procedures_manual.pdf' width'100%'height='500px'</iframe>",unsafe_allow_html=True)
    if(choice3=="Hourly Schedules"):
      st.markdown("<iframe src='https://cdd.tamu.edu/wp-content/uploads/sites/33/2019/11/Weekly-Hourly-Planner200.pdf' width'100%'height='500px'</iframe>",unsafe_allow_html=True)
    if(choice3=="Human Resource Document"):
      st.markdown("<iframe src='https://www.hrndgov.org/image/cache/hr-checklist.pdf' width'100%'height='500px'</iframe>",unsafe_allow_html=True)

