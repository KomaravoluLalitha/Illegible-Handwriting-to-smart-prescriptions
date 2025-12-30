import tkinter
from tkinter import *
from PIL import ImageTk, Image
from tkinter import filedialog, NW
from tkinter import messagebox
import presc as pr
import speech_recognition as sr
import cv2
from PIL import Image, ImageTk
import pyttsx3
import os
import smtplib
import base64
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import date
import numpy as np
import pandas as pd

mainroot = Tk()
mainroot.title("Doctor Sign In")
mainroot.geometry("%dx%d+0+0" % (mainroot.winfo_screenwidth(), mainroot.winfo_screenheight()))
mainroot.configure(bg='#fff')

# img=ImageTk.PhotoImage(Image.open("logo.png"))
# img=img.resize((20,20))

# main Image
image = Image.open('logo.png')
image = image.resize((500, 500))
image = ImageTk.PhotoImage(image)
l = Label(image=image, bg='white')
l.place(x=50, y=140)

# blue cirlce image
image1 = Image.open('bluecircle.png')
image1 = image1.resize((75, 75))
image1 = ImageTk.PhotoImage(image1)
l1 = Label(image=image1, bg='white')
l1.place(x=10, y=40)

blabel = Label(text="Blue Circle Medi Services", font=("yu gothic ui", 30 ,'bold'), bg="white", fg='#2275C1')
blabel.place(x=100, y=55)


# ===========LOGN===========#
def login():
    try:
        with open("credential.txt", "r") as f:
            info = f.readlines()
            i = 0
            for e in info:
                u, p = e.split(",")
                if u.strip() == username_entry.get() and p.strip() == password_entry.get():
                    print("welcome")
                    os.environ[
                        "TCL_LIBRARY"] = "C:\\Users\\Krishna Deepika\\AppData\\Local\\Programs\\Python\\Python39\\tcl\\tcl8.6"
                    os.environ[
                        "TK_LIBRARY"] = "C:\\Users\\Krishna Deepika\\AppData\\Local\\Programs\\Python\\Python39\\tcl\\tk8.6"

                    root = tkinter.Toplevel(mainroot)
                    root.title("Voice Prescription")
                    root.geometry("%dx%d+0+0" % (root.winfo_screenwidth(), root.winfo_screenheight()))
                    root.configure(bg='#fff')
                    root.resizable(0, 0)

                    engine = pyttsx3.init()
                    voices = engine.getProperty('voices')
                    engine.setProperty('voice', voices[1].id)

                    r = sr.Recognizer()
                    # List of the symptoms is listed here in list l1.

                    l1 = ['itching', 'skin rash', 'nodal_skin_eruptions', 'continuous_sneezing', 'shivering', 'chills',
                          'joint_pain',
                          'stomach_pain', 'acidity', 'ulcers_on_tongue', 'muscle_wasting', 'vomiting',
                          'burning_micturition',
                          'spotting_ urination', 'fatigue', 'weight_gain', 'anxiety', 'cold_hands_and_feets',
                          'mood_swings', 'weight_loss',
                          'restlessness', 'lethargy', 'patches_in_throat', 'irregular_sugar_level', 'cough',
                          'high_fever', 'sunken_eyes',
                          'breathlessness', 'sweating', 'dehydration', 'indigestion', 'headache', 'yellowish_skin',
                          'dark_urine', 'nausea',
                          'loss_of_appetite', 'pain_behind_the_eyes', 'back pain', 'constipation', 'abdominal_pain',
                          'diarrhoea',
                          'mild_fever', 'yellow_urine', 'yellowing_of_eyes', 'acute_liver_failure', 'fluid_overload',
                          'swelling_of_stomach',
                          'swelled_lymph_nodes', 'malaise', 'blurred_and_distorted_vision', 'phlegm',
                          'throat_irritation',
                          'redness_of_eyes', 'sinus_pressure', 'runny_nose', 'congestion', 'chest_pain',
                          'weakness_in_limbs',
                          'fast_heart_rate', 'pain_during_bowel_movements', 'pain_in_anal_region', 'bloody_stool',
                          'irritation_in_anus',
                          'neck_pain', 'dizziness', 'cramps', 'bruising', 'obesity', 'swollen_legs',
                          'swollen_blood_vessels',
                          'puffy_face_and_eyes', 'enlarged_thyroid', 'brittle_nails', 'swollen_extremeties',
                          'excessive_hunger',
                          'extra_marital_contacts', 'drying_and_tingling_lips', 'slurred_speech', 'knee_pain',
                          'hip_joint_pain',
                          'muscle_weakness', 'stiff_neck', 'swelling_joints', 'movement_stiffness',
                          'spinning_movements', 'loss_of_balance',
                          'unsteadiness', 'weakness_of_one_body_side', 'loss_of_smell', 'bladder_discomfort',
                          'foul_smell_of urine',
                          'continuous_feel_of_urine', 'passage_of_gases', 'internal_itching', 'depression',
                          'irritability', 'muscle_pain', 'altered_sensorium', 'red_spots_over_body', 'belly_pain',
                          'abnormal_menstruation',
                          'watering_from_eyes', 'increased_appetite', 'polyuria', 'family_history', 'mucoid_sputum',
                          'rusty_sputum', 'lack_of_concentration', 'visual_disturbances', 'receiving_blood_transfusion',
                          'receiving_unsterile_injections', 'coma', 'stomach_bleeding', 'distention_of_abdomen',
                          'history_of_alcohol_consumption', 'fluid_overload', 'blood_in_sputum',
                          'prominent_veins_on_calf', 'palpitations',
                          'painful_walking', 'pus_filled_pimples', 'blackheads', 'scurring', 'skin_peeling',
                          'silver_like_dusting',
                          'small_dents_in_nails', 'inflammatory_nails', 'blister', 'red_sore_around_nose',
                          'yellow_crust_ooze', ]

                    # print(len(l1))
                    # List of Diseases is listed in list disease.

                    disease = ['Fungal infection', 'Allergy', 'GERD', 'Chronic cholestasis', 'Drug Reaction',
                               'Peptic ulcer diseae', 'AIDS', 'Diabetes', 'Gastroenteritis', 'Bronchial Asthma',
                               'Hypertension',
                               ' Migraine', 'Cervical spondylosis',
                               'Paralysis (brain hemorrhage)', 'Jaundice', 'Malaria', 'Chicken pox', 'Dengue',
                               'Typhoid', 'hepatitis A',
                               'Hepatitis B', 'Hepatitis C', 'Hepatitis D', 'Hepatitis E', 'Alcoholic hepatitis',
                               'Tuberculosis',
                               'Common Cold', 'Pneumonia', 'Dimorphic hemmorhoids(piles)',
                               'Heartattack', 'Varicoseveins', 'Hypothyroidism', 'Hyperthyroidism', 'Hypoglycemia',
                               'Osteoarthristis',
                               'Arthritis', '(vertigo) Paroymsal  Positional Vertigo', 'Acne',
                               'Urinary tract infection', 'Psoriasis',
                               'Impetigo']

                    l2 = []

                    for i in range(0, len(l1)):
                        l2.append(0)

                    df = pd.read_csv("Prototype.csv")

                    # Replace the values in the imported file by pandas by the inbuilt function replace in pandas.

                    df.replace({'prognosis': {'Fungal infection': 0, 'Allergy': 1, 'GERD': 2, 'Chronic cholestasis': 3,
                                              'Drug Reaction': 4,
                                              'Peptic ulcer diseae': 5, 'AIDS': 6, 'Diabetes ': 7, 'Gastroenteritis': 8,
                                              'Bronchial Asthma': 9, 'Hypertension ': 10,
                                              'Migraine': 11, 'Cervical spondylosis': 12,
                                              'Paralysis (brain hemorrhage)': 13, 'Jaundice': 14, 'Malaria': 15,
                                              'Chicken pox': 16,
                                              'Dengue': 17, 'Typhoid': 18, 'hepatitis A': 19,
                                              'Hepatitis B': 20, 'Hepatitis C': 21, 'Hepatitis D': 22,
                                              'Hepatitis E': 23,
                                              'Alcoholic hepatitis': 24, 'Tuberculosis': 25,
                                              'Common Cold': 26, 'Pneumonia': 27, 'Dimorphic hemmorhoids(piles)': 28,
                                              'Heart attack': 29,
                                              'Varicose veins': 30, 'Hypothyroidism': 31,
                                              'Hyperthyroidism': 32, 'Hypoglycemia': 33, 'Osteoarthristis': 34,
                                              'Arthritis': 35,
                                              '(vertigo) Paroymsal  Positional Vertigo': 36, 'Acne': 37,
                                              'Urinary tract infection': 38,
                                              'Psoriasis': 39,
                                              'Impetigo': 40}}, inplace=True)

                    # check the df
                    # print(df.head())

                    X = df[l1]

                    # print(X)

                    y = df[["prognosis"]]
                    np.ravel(y)

                    # print(y)

                    # Read a csv named Testing.csv

                    tr = pd.read_csv("Prototype-1.csv")

                    # Use replace method in pandas.

                    tr.replace({'prognosis': {'Fungal infection': 0, 'Allergy': 1, 'GERD': 2, 'Chronic cholestasis': 3,
                                              'Drug Reaction': 4,
                                              'Peptic ulcer disease': 5, 'AIDS': 6, 'Diabetes ': 7,
                                              'Gastroenteritis': 8,
                                              'Bronchial Asthma': 9, 'Hypertension ': 10,
                                              'Migraine': 11, 'Cervical spondylosis': 12,
                                              'Paralysis (brain hemorrhage)': 13, 'Jaundice': 14, 'Malaria': 15,
                                              'Chicken pox': 16,
                                              'Dengue': 17, 'Typhoid': 18, 'hepatitis A': 19,
                                              'Hepatitis B': 20, 'Hepatitis C': 21, 'Hepatitis D': 22,
                                              'Hepatitis E': 23,
                                              'Alcoholic hepatitis': 24, 'Tuberculosis': 25,
                                              'Common Cold': 26, 'Pneumonia': 27, 'Dimorphic hemmorhoids(piles)': 28,
                                              'Heart attack': 29,
                                              'Varicose veins': 30, 'Hypothyroidism': 31,
                                              'Hyperthyroidism': 32, 'Hypoglycemia': 33, 'Osteoarthristis': 34,
                                              'Arthritis': 35,
                                              '(vertigo) Paroymsal  Positional Vertigo': 36, 'Acne': 37,
                                              'Urinary tract infection': 38,
                                              'Psoriasis': 39,
                                              'Impetigo': 40}}, inplace=True)

                    X_test = tr[l1]
                    # print(tr[l1])
                    y_test = tr[["prognosis"]]

                    # print(y_test)

                    np.ravel(y_test)

                    def DecisionTree():
                        from sklearn import tree
                        clf3 = tree.DecisionTreeClassifier()
                        clf3 = clf3.fit(X, y)
                        from sklearn.metrics import accuracy_score
                        y_pred = clf3.predict(X_test)
                        # print(accuracy_score(y_test, y_pred))
                        # print(accuracy_score(y_test, y_pred,normalize=False))
                        psymptoms = [sym1_entry.get(), sym2_entry.get(), sym3_entry.get(), sym4_entry.get(),
                                     sym5_entry.get()]
                        for k in range(0, len(l1)):
                            for z in psymptoms:
                                if (z == l1[k]):
                                    l2[k] = 1
                        inputtest = [l2]
                        predict = clf3.predict(inputtest)
                        predicted = predict[0]
                        h = 'no'
                        for a in range(0, len(disease)):
                            if (predicted == a):
                                h = 'yes'
                                break
                        if (h == 'yes'):
                            predict_text.delete("1.0", END)
                            predict_text.insert(END, disease[a])
                            pr.diagnosis(predict_text.get("1.0", END))
                        else:
                            predict_text.delete("1.0", END)
                            predict_text.insert(END, "Not Found")
                            pr.diagnosis(predict_text.get("1.0", END))


                    def speak(audio):
                        engine.say(audio)
                        engine.runAndWait()

                    # blue cirlce image
                    image1 = Image.open('bluecircle.png')
                    image1 = image1.resize((50, 50))
                    image1 = ImageTk.PhotoImage(image1)
                    lab1 = Label(root,image=image1, bg='white')
                    lab1.place(x=10, y=10)

                    #doclabel = Label(root,text="Dr. ", font=("yu gothic ui", 15, 'bold'), bg="white", fg='#2275C1')
                    #doclabel.place(x=900, y=25)
                    #doctor_entry=tkinter.Entry(root,width=50, fg='black', border=0, bg='white', font=("yu gothic ui", 11))
                    #doctor_entry.place(x=950, y=30)
                    #doctor_entry.insert(username_entry.get())

                    serial_label = Label(root,text="Serial no: ", font=("yu gothic ui", 15, 'bold'), bg="white",
                                         fg='#2275C1')
                    serial_label.place(x=900, y=55)
                    serial_entry = tkinter.Entry(root,width=3, fg='black', border=1, bg='white', font=("yu gothic ui", 11))
                    serial_entry.place(x=1000, y=65)
                    pr.serial(serial_entry.get())

                    blabel = Label(root,text="Blue Circle Medi Services", font=("yu gothic ui", 20, 'bold'), bg="white",
                                   fg='#2275C1')
                    blabel.place(x=75, y=15)

                    frame1 = tkinter.Frame(root, width=1250, height=100, bg='white', highlightbackground='black',
                                           highlightthickness=2)
                    frame1.place(x=10, y=100)

                    pa_label = Label(root,text="PATIENT'S DETAILS", font=("yu gothic ui", 15, 'bold'), fg='#2275C1',
                                     bg='white')
                    pa_label.place(x=30, y=85)

                    def name():
                        with sr.Microphone() as source:

                            speak("patient\'s name")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                name_entry.insert(0, t1)
                                # pr.name(name_entry.get())

                            except:
                                speak("could not recognize")

                    name_button = tkinter.Button(frame1, text="Name", font=("yu gothic ui", 11, 'bold'), border=0,
                                                 bg='white', command=name)
                    name_entry = tkinter.Entry(frame1, width=25, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    name_line = Canvas(frame1, width=200, height=2.0, highlightthickness=0, bg='black')
                    name_button.place(x=10, y=20)
                    name_entry.place(x=10, y=60)
                    # name_line.place(x=10, y=70)

                    def age():
                        with sr.Microphone() as source:

                            speak("patient\'s age")
                            r.adjust_for_ambient_noise(source, duration=1)
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                age_entry.insert(0, t1)
                                # pr.age(age_entry.get())
                            except:
                                speak(' could not recognize ')

                    age_button = tkinter.Button(frame1, text="Age", font=("yu gothic ui", 11, 'bold'), bg="white",
                                                border=0, command=age)
                    age_entry = tkinter.Entry(frame1, width=25, fg='black', border=1, bg='white',
                                              font=("yu gothic ui", 11))
                    age_line = Canvas(frame1, width=200, height=2.0, highlightthickness=0, bg='black')
                    age_button.place(x=500, y=20)
                    age_entry.place(x=500, y=50)

                    # age_line.place(x=10, y=70)

                    def gender():
                        with sr.Microphone() as source:
                            speak("patient\'s gender")
                            r.adjust_for_ambient_noise(source, duration=1)
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                if t1 == 'mail':
                                    t1 = 'male'
                                gender_entry.insert(0, t1)
                                pr.gender(gender_entry.get())
                            except:
                                speak(' could not recognize ')

                    gender_button = tkinter.Button(frame1, text="Gender", font=("yu gothic ui", 11, 'bold'), bg="white",
                                                   border=0,
                                                   command=gender)
                    gender_entry = tkinter.Entry(frame1, width=25, fg='black', border=1, bg='white',
                                                 font=("yu gothic ui", 11))
                    gender_line = Canvas(frame1, width=200, height=2.0, highlightthickness=0, bg='black')
                    gender_button.place(x=1000, y=20)
                    gender_entry.place(x=1000, y=50)
                    # gender_line.place(x=10, y=70)

                    frame2 = tkinter.Frame(root, width=500, height=200, bg='white', highlightbackground='black',
                                           highlightthickness=2)
                    frame2.place(x=10, y=225)

                    sy_label = Label(root,text="PATIENT'S SYMPTOMS", font=("yu gothic ui", 15, 'bold'), fg='#2275C1',
                                     bg='white')
                    sy_label.place(x=30, y=210)

                    def sym1():
                        with sr.Microphone() as source:
                            speak("Symptom 1")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                sym1_entry.insert(0, t1)
                                pr.sym1(sym1_entry.get())
                            except:
                                speak("could not recognize")

                    sym1_button = tkinter.Button(frame2, text="Symptom 1 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=sym1)
                    sym1_entry = tkinter.Entry(frame2, width=25, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    sym1_line = Canvas(frame2, width=200, height=2.0, highlightthickness=0, bg='black')
                    sym1_button.place(x=10, y=20)
                    sym1_entry.place(x=115, y=25)

                    # sym1_line.place(x=10, y=70)

                    def sym2():
                        with sr.Microphone() as source:
                            speak("Symptom 2")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                sym2_entry.insert(0, t1)
                                pr.sym2(sym2_entry.get())
                            except:
                                speak("could not recognize")

                    sym2_button = tkinter.Button(frame2, text="Symptom 2 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=sym2)
                    sym2_entry = tkinter.Entry(frame2, width=25, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    sym2_line = Canvas(frame2, width=200, height=2.0, highlightthickness=0, bg='black')
                    sym2_button.place(x=10, y=50)
                    sym2_entry.place(x=115, y=55)

                    # sym2_line.place(x=10, y=70)

                    def sym3():
                        with sr.Microphone() as source:
                            speak("Symptom 3")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                sym3_entry.insert(0, t1)
                                pr.sym3(sym3_entry.get())
                            except:
                                speak("could not recognize")

                    sym3_button = tkinter.Button(frame2, text="Symptom 3 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=sym3)
                    sym3_entry = tkinter.Entry(frame2, width=25, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    sym3_line = Canvas(frame2, width=200, height=2.0, highlightthickness=0, bg='black')
                    sym3_button.place(x=10, y=80)
                    sym3_entry.place(x=115, y=85)

                    # sym3_line.place(x=10, y=70)

                    def sym4():
                        with sr.Microphone() as source:
                            speak("Symptom 4")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                sym4_entry.insert(0, t1)
                                pr.sym4(sym4_entry.get())
                            except:
                                speak("could not recognize")

                    sym4_button = tkinter.Button(frame2, text="Symptom 4 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=sym4)
                    sym4_entry = tkinter.Entry(frame2, width=25, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    sym4_line = Canvas(frame2, width=200, height=2.0, highlightthickness=0, bg='black')
                    sym4_button.place(x=10, y=110)
                    sym4_entry.place(x=115, y=115)

                    # sym4_line.place(x=10, y=70)

                    def sym5():
                        with sr.Microphone() as source:
                            speak("Symptom 5")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                sym5_entry.insert(0, t1)
                                pr.sym5(sym5_entry.get())
                            except:
                                speak("could not recognize")

                    sym5_button = tkinter.Button(frame2, text="Symptom 5 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=sym5)
                    sym5_entry = tkinter.Entry(frame2, width=25, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    sym5_line = Canvas(frame2, width=200, height=2.0, highlightthickness=0, bg='black')
                    sym5_button.place(x=10, y=140)
                    sym5_entry.place(x=115, y=145)
                    # sym1_line.place(x=10, y=70)

                    frame3 = tkinter.Frame(root, width=500, height=125, bg='white', highlightbackground='black',
                                           highlightthickness=2)
                    frame3.place(x=10, y=450)

                    prog_label = Label(root,text="PROGNOSIS", font=("yu gothic ui", 15, 'bold'), fg='#2275C1', bg='white')
                    prog_label.place(x=30, y=435)

                    predict_button = tkinter.Button(frame3, text="Predict Disease ", font=("yu gothic ui", 11, 'bold'),
                                                    bg="#57a1f8",
                                                    border=2, fg='black', command=DecisionTree)
                    predict_button.config(height=1, width=20)
                    predict_text = tkinter.Text(frame3, fg='black', border=1, bg='white', font=("yu gothic ui", 11),
                                                width=50, height=1)
                    predict_line = Canvas(frame3, width=200, height=2.0, highlightthickness=0, bg='black')
                    predict_button.place(x=10, y=20)
                    predict_text.place(x=10, y=60)
                    # predict_line.place(x=10, y=70)

                    frame4 = tkinter.Frame(root, width=730, height=350, bg='white', highlightbackground='black',
                                           highlightthickness=2)
                    frame4.place(x=525, y=225)

                    doct_label = Label(root,text="DOCTOR'S PRESCRIPTION", font=("yu gothic ui", 15, 'bold'), fg='#2275C1',
                                       bg='white')
                    doct_label.place(x=550, y=208)

                    med_label = Label(root,text="Medicines With Instruction", font=("yu gothic ui", 11, 'bold'), bg='white',
                                      fg='#2275C1')
                    med_label.place(x=540, y=245)

                    def med1():
                        with sr.Microphone() as source:
                            speak("Medicine 1")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                med1_entry.insert(0, t1)
                                pr.med1(med1_entry.get())
                            except:
                                speak("could not recognize")

                    med1_button = tkinter.Button(frame4, text="Medicine 1 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=med1)
                    med1_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    med1_line = Canvas(frame4, width=200, height=2.0, highlightthickness=0, bg='black')
                    med1_button.place(x=10, y=50)
                    med1_entry.place(x=115, y=55)

                    # med1_line.place(x=10, y=70)

                    def med2():
                        with sr.Microphone() as source:
                            speak("Medicine 2")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                med2_entry.insert(0, t1)
                                pr.med2(med2_entry.get())
                            except:
                                speak("could not recognize")

                    med2_button = tkinter.Button(frame4, text="Medicine 2 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=med2)
                    med2_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    med2_line = Canvas(frame4, width=200, height=2.0, highlightthickness=0, bg='black')
                    med2_button.place(x=10, y=80)
                    med2_entry.place(x=115, y=85)

                    # med2_line.place(x=10, y=70)

                    def med3():
                        with sr.Microphone() as source:
                            speak("Medicine 3")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                med3_entry.insert(0, t1)
                                pr.med3(med3_entry.get())
                            except:
                                speak("could not recognize")

                    med3_button = tkinter.Button(frame4, text="Medicine 3 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=med3)
                    med3_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    med3_line = Canvas(frame4, width=200, height=2.0, highlightthickness=0, bg='black')
                    med3_button.place(x=10, y=110)
                    med3_entry.place(x=115, y=115)

                    # med3_line.place(x=10, y=70)

                    def med4():
                        with sr.Microphone() as source:
                            speak("Medicine 4")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                med4_entry.insert(0, t1)
                                pr.med4(med4_entry.get())
                            except:
                                speak("could not recognize")

                    med4_button = tkinter.Button(frame4, text="Medicine 4 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=med4)
                    med4_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    med4_line = Canvas(frame4, width=200, height=2.0, highlightthickness=0, bg='black')
                    med4_button.place(x=10, y=140)
                    med4_entry.place(x=115, y=145)

                    # med4_line.place(x=10, y=70)

                    def med5():
                        with sr.Microphone() as source:
                            speak("Medicine 5")
                            r.adjust_for_ambient_noise(source, duration=1)
                            # r.pause_thershold = 1
                            audio = r.listen(source)
                            try:
                                print("You have said \n" + r.recognize_google(audio))
                                t1 = r.recognize_google(audio)
                                med5_entry.insert(0, t1)
                                pr.med5(med5_entry.get())
                            except:
                                speak("could not recognize")

                    med5_button = tkinter.Button(frame4, text="Medicine 5 : ", font=("yu gothic ui", 11, 'bold'),
                                                 bg="white", border=0,
                                                 command=med5)
                    med5_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                               font=("yu gothic ui", 11))
                    med5_line = Canvas(frame4, width=200, height=2.0, highlightthickness=0, bg='black')
                    med5_button.place(x=10, y=170)
                    med5_entry.place(x=115, y=175)

                    # med5_line.place(x=10, y=70)

                    def advice():
                        with sr.Microphone() as source:

                            speak("advice for patient")
                            r.adjust_for_ambient_noise(source, duration=1)
                            audio = r.listen(source)
                            try:
                                t1 = r.recognize_google(audio)
                                adv_entry.insert(0, t1)
                                pr.advice(adv_entry.get())
                            except:
                                speak(' could not recognize ')

                    adv_button = tkinter.Button(frame4, text="Advice", font=("yu gothic ui", 11, 'bold'), bg="white",
                                                border=0,
                                                fg='#2275C1', command=advice)
                    adv_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                              font=("yu gothic ui", 11))
                    adv_line = Canvas(frame4, width=200, height=2.0, highlightthickness=0, bg='black')
                    adv_button.place(x=10, y=210)
                    adv_entry.place(x=10, y=240)
                    # adv_line.place(x=10, y=70)

                    sig_label = Label(frame4, text="Signature", font=("yu gothic ui", 11, 'bold'), bg='white',
                                      fg='#2275C1')
                    sig_entry = tkinter.Entry(frame4, width=50, fg='black', border=1, bg='white',
                                              font=("yu gothic ui", 11))
                    sig_label.place(x=10, y=280)
                    sig_entry.place(x=10, y=310)



                    # save_button = tkinter.Button(text="SAVE", font=("yu gothic ui", 11, 'bold'), bg='#AFC6E9', border=2, fg='black',command=save)
                    # save_button.config(height=1, width=15)
                    # save_button.place(x=250, y=600)

                    def show():
                        window = tkinter.Toplevel(root)
                        window.geometry("%dx%d+0+0" % (root.winfo_screenwidth(), root.winfo_screenheight()))
                        window.resizable(0, 0)
                        window.configure(bg='#fff')
                        window.title("View Prescription")
                        frame5 = tkinter.Frame(window, highlightthickness=2, highlightbackground='black')
                        # frame5.pack()
                        image_frame = Label(frame5)

                        def mesagebox():
                            toplevel = Toplevel(window)
                            #toplevel.place(x=500,y=100)

                            toplevel.title("Information")
                            toplevel.geometry("500x100")
                            lab = Label(toplevel, text="saved at location : " + os.getcwd())
                            lab.grid(row=0, column=1, columnspan=3, pady=(7, 10), sticky="w")
                            b1 = Button(toplevel, text="close", command=toplevel.destroy, width=10)
                            b1.grid(row=1, column=1, padx=(2, 35), sticky="e")


                        def save():
                            pr.save()
                            mesagebox()
                            # window = tkinter.Toplevel(root)
                            # window.geometry(200,200)
                            # window.resizable(0, 0)
                            # window.configure(bg='#fff')
                            # window.title("Information")

                            #messagebox.showinfo("information", "saved at location : " + os.getcwd())

                        #############SAVE#########################
                        save_button = tkinter.Button(window, text="SAVE PRESCRIPTION",
                                                     font=("yu gothic ui", 11, 'bold'), bg="#57a1f8",
                                                     border=3, fg='black',
                                                     command=save)
                        save_button.config(height=1, width=20)
                        save_button.place(x=700, y=425)

                        def attachments():
                            file_path = filedialog.askopenfilename()
                            return file_path

                        def send():
                            try:
                                print("1")
                                msg = MIMEMultipart()
                                print("1")
                                sender = m1_entry.get()
                                print("1")
                                receiver = m3_entry.get()
                                msg['To'] = receiver
                                msg['From'] = sender
                                msg['Subject'] = f'Medical-Prescription-{date.today()}'

                                filename = attachments()
                                html = '''
                                    <html>
                                        <body>
                                            <h1>Medical Prescription</h1>
                                            <p>Dear Patient, PFA the prescription for your diagnosis.</p>
                                            <br>
                                            <p>Regards</p>
                                            <br>
                                        </body>
                                    </html>
                                    '''
                                with open(filename, "rb") as attachment:

                                    part = MIMEBase("application", "octet-stream")

                                    part.set_payload(attachment.read())

                                encoders.encode_base64(part)
                                part.add_header(
                                    "Content-Disposition",
                                    f"attachment; filename= Prescription-{date.today()}.pdf", )
                                msg.attach(part)
                                msg.attach(MIMEText(html, "html"))
                                sign = sig_entry.get()
                                msg_text3 = MIMEText(sign)
                                msg.attach(msg_text3)
                                text = msg.as_string()
                                server = smtplib.SMTP("smtp.gmail.com", 587)
                                server.ehlo()
                                server.starttls()
                                server.login(m1_entry.get(), m2_entry.get())
                                server.sendmail(m1_entry.get(), m3_entry.get(), text)
                                server.close()
                                messagebox.showinfo("information", "< MAIL SENT >")
                            except:
                                messagebox.showwarning("warning", "MAIL NOT SENT. TRY AGAIN")

                        #########MAIL##############
                        frame6 = tkinter.Frame(window, width=500, height=200, bg='white', highlightbackground='black',
                                               highlightthickness=2)
                        frame6.place(x=700, y=200)

                        mail_label = Label(window, text="MAIL PRESCRIPTION", font=("yu gothic ui", 13, 'bold'),
                                           fg='#2275C1', bg='white')
                        mail_label.place(x=720, y=185)

                        m1_label = Label(frame6, text="Doctor's Mail ID ", font=("yu gothic ui", 11, 'bold'),
                                         bg="white")
                        m1_entry = tkinter.Entry(frame6, width=30, fg='black', border=1, bg='white',
                                                 font=("yu gothic ui", 11))
                        m2_label = Label(frame6, text='Password ', font=("yu gothic ui", 11, 'bold'), bg="white")
                        m2_entry = tkinter.Entry(frame6, width=30, fg='black', border=1, bg='white',
                                                 font=("yu gothic ui", 11), show="*")
                        m3_label = Label(frame6, text="Patient's Mail ID ", font=("yu gothic ui", 11, 'bold'),
                                         bg="white")
                        m3_entry = tkinter.Entry(frame6, width=30, fg='black', border=1, bg='white',
                                                 font=("yu gothic ui", 11))
                        m1_label.place(x=10, y=40)
                        m1_entry.place(x=130, y=42)
                        m2_label.place(x=10, y=70)
                        m2_entry.place(x=130, y=72)
                        m3_label.place(x=10, y=100)
                        m3_entry.place(x=130, y=102)

                        mail_button = tkinter.Button(frame6, text="SEND", font=("yu gothic ui", 11, 'bold'),
                                                     bg="#57a1f8", border=2,
                                                     fg='black', command=send)
                        mail_button.config(height=1, width=15)
                        mail_button.place(x=125, y=150)

                        def cv():

                            img = cv2.cvtColor(pr.templete, cv2.COLOR_BGR2RGB)
                            img = cv2.resize(img, (
                                int(img.shape[1] * (root.winfo_screenheight() / float(img.shape[0]))),
                                root.winfo_screenheight() - 50))
                            img = Image.fromarray(img)
                            img = ImageTk.PhotoImage(image=img)
                            image_frame.ImageTk = img
                            image_frame.configure(image=img)
                            # showid = image_frame.after(10, show)
                            image_frame.grid(row=0, column=0)

                        image_frame.grid(row=0, column=0)
                        frame5.place(x=90, y=10)

                        pr.name(name_entry.get())
                        pr.age(age_entry.get())
                        pr.gender(gender_entry.get())
                        pr.serial(serial_entry.get())
                        # pr.medicine(md_entry.get())
                        pr.diagnosis(predict_text.get("1.0", 'end-1c'))
                        pr.advice(adv_entry.get())
                        pr.signature(sig_entry.get())
                        pr.sym1(sym1_entry.get())
                        pr.sym2(sym2_entry.get())
                        pr.sym3(sym3_entry.get())
                        pr.sym4(sym4_entry.get())
                        pr.sym5(sym5_entry.get())
                        pr.med1(med1_entry.get())
                        pr.med2(med2_entry.get())
                        pr.med3(med3_entry.get())
                        pr.med4(med4_entry.get())
                        pr.med5(med5_entry.get())
                        pr.docname(username_entry.get())
                        cv()

                    view_button = tkinter.Button(root,text="VIEW PRESCRIPTION", font=("yu gothic ui", 11, 'bold'),
                                                 bg="#57a1f8", border=2,
                                                 fg='black', command=show)
                    view_button.config(height=1, width=20)
                    view_button.place(x=475, y=600)

                    # ===== view icon =========
                    view_icon = Image.open(
                        'C:\\Users\\Krishna Deepika\\PycharmProjects\\project2_voice_prescription\\show.png')
                    photo = ImageTk.PhotoImage(view_icon)
                    view_icon_label = Label(root, image=photo, bg="#57a1f8")
                    view_icon_label.image = photo
                    view_icon_label.place(x=640, y=608)

                    root.mainloop()
                    i = 1
                    break

            if i == 0:
                messagebox.showinfo("Error", "Please provide correct username and password!!")
    except:
        messagebox.showinfo("Error", "Please register to get started!!")


# =========SIGN UP=======#
def register():
    mainwindow = tkinter.Toplevel(mainroot)
    mainwindow.geometry("%dx%d+0+0" % (mainroot.winfo_screenwidth(), mainroot.winfo_screenheight()))
    mainwindow.resizable(0, 0)
    mainwindow.configure(bg='#fff')
    mainwindow.title("Sign Up")

    # main Image
    img = Image.open('logo.png')
    img = img.resize((500, 500))
    img = ImageTk.PhotoImage(img)
    l = Label(mainwindow, image=img, bg='white')
    l.place(x=50, y=140)

    # blue circle image
    img1 = Image.open('bluecircle.png')
    img1 = img1.resize((75, 75))
    img1 = ImageTk.PhotoImage(img1)
    lab1 = Label(mainwindow, image=img1, bg='white')
    lab1.place(x=10, y=40)

    blab1 = Label(mainwindow, text="Blue Circle Medi Services", font=("yu gothic ui", 30, 'bold'), bg="white", fg='#2275C1')
    blab1.place(x=100, y=55)

    rframe = tkinter.Frame(mainwindow, width=500, height=500, bg='white')
    rframe.place(x=700, y=70)

    # ===== Username icon =========
    user_icon = Image.open('username_icon.png')
    ph = ImageTk.PhotoImage(user_icon)
    user_icon_label = Label(rframe, image=ph, bg='white')
    user_icon_label.image = ph

    # ===== password icon =========
    password_icon = Image.open('password_icon.png')
    ph1 = ImageTk.PhotoImage(password_icon)
    password_icon_label = Label(rframe, image=ph1, bg='white')
    password_icon_label.image = ph1

    # =====confirm password icon =========
    conf_password_icon = Image.open('password_icon.png')
    ph2 = ImageTk.PhotoImage(conf_password_icon)
    conf_password_icon_label = Label(rframe, image=ph2, bg='white')
    conf_password_icon_label.image = ph2

    signup_label = tkinter.Label(rframe, text="Sign Up", font=("yu gothic ui", 30, 'bold'), bg='white', fg='#57a1f8')
    usernam_label = tkinter.Label(rframe, text="Username", font=("yu gothic ui", 11, 'bold'), bg="white")
    usernam_entry = tkinter.Entry(rframe, width=25, fg='black', border=0, bg='white', font=("yu gothic ui", 11))
    usernam_line = Canvas(rframe, width=300, height=2.0, highlightthickness=0, bg='black')
    pasword_entry = tkinter.Entry(rframe, show="*", border=0, font=("yu gothic ui", 11))
    pasword_label = tkinter.Label(rframe, text="Password", font=("yu gothic ui", 11, 'bold'), bg="white")
    pasword_line = Canvas(rframe, width=300, height=2.0, highlightthickness=0, bg='black')
    conf_pasword_entry = tkinter.Entry(rframe, show="*", border=0, font=("yu gothic ui", 11))
    conf_pasword_label = tkinter.Label(rframe, text="confirm Password", font=("yu gothic ui", 11, 'bold'), bg="white")
    conf_pasword_line = Canvas(rframe, width=300, height=2.0, highlightthickness=0, bg='black')


    def check():
        if usernam_entry.get() != "" and pasword_entry.get() != "" and conf_pasword_entry.get() != "":
            if pasword_entry.get() == conf_pasword_entry.get():
                with open("credential.txt", "a") as f:
                    f.write(usernam_entry.get() + "," + pasword_entry.get() + "\n")
                    messagebox.showinfo("Welcome", "You are registered successfully!!")
            else:
                messagebox.showinfo("Error", "Your passwords doesn't match!!")
        else:
            messagebox.showinfo("Error", "Please fill the complete field!!")

    reg_button = tkinter.Button(rframe, text="Register", bg='#57a1f8', font=("yu gothic ui", 11), fg='white', width=35,
                                command=check)

    signup_label.place(x=100, y=5)
    usernam_label.place(x=35, y=100)
    usernam_entry.place(x=10, y=130)
    usernam_line.place(x=10, y=150)
    user_icon_label.place(x=10, y=100)
    pasword_label.place(x=35, y=200)
    pasword_entry.place(x=10, y=230)
    pasword_line.place(x=10, y=250)
    conf_pasword_label.place(x=35, y=300)
    conf_pasword_entry.place(x=10, y=330)
    conf_pasword_line.place(x=10, y=350)
    password_icon_label.place(x=10, y=200)
    conf_password_icon_label.place(x=10, y=300)
    reg_button.place(x=10, y=400)

    mainwindow.mainloop()


frame = tkinter.Frame(mainroot, width=500, height=500, bg='white')
frame.place(x=700, y=70)

login_label = tkinter.Label(frame, text="Sign In", font=("yu gothic ui", 30, 'bold'), bg='white', fg='#57a1f8')
username_label = tkinter.Label(frame, text="Username", font=("yu gothic ui", 11, 'bold'), bg="white")
username_entry = tkinter.Entry(frame, width=25, fg='black', border=0, bg='white', font=("yu gothic ui", 11))
#username_text = tkinter.Text(frame, width=25, fg='black', border=0, bg='white', font=("yu gothic ui", 11))
#username_text.insert(username_entry)
username_line = Canvas(frame, width=300, height=2.0, highlightthickness=0, bg='black')
password_entry = tkinter.Entry(frame, show="*", border=0, font=("yu gothic ui", 11))
password_label = tkinter.Label(frame, text="Password", font=("yu gothic ui", 11, 'bold'), bg="white")
password_line = Canvas(frame, width=300, height=2.0, highlightthickness=0, bg='black')
login_button = tkinter.Button(frame, text="Sign In", bg='#57a1f8', font=("yu gothic ui", 11,'bold'), fg='black', width=35,
                              command=login)
new_label = tkinter.Label(frame, text="Don't have an account?", font=("yu gothic ui", 11), bg='white')
register_button = tkinter.Button(frame, text="sign up", bg='white', font=("Georgia", 11, 'bold'), fg='#57a1f8',
                                 border=0, command=register)

# ===== Username icon =========
username_icon = Image.open('username_icon.png')
photo = ImageTk.PhotoImage(username_icon)
username_icon_label = Label(frame, image=photo, bg='white')
username_icon_label.image = photo

# ===== password icon =========
pass_icon = Image.open('password_icon.png')
photo1 = ImageTk.PhotoImage(pass_icon)
pass_icon_label = Label(frame, image=photo1, bg='white')
pass_icon_label.image = photo1

login_label.place(x=100, y=5)
username_label.place(x=35, y=100)
username_entry.place(x=10, y=130)
username_line.place(x=10, y=150)
username_icon_label.place(x=10, y=100)
password_label.place(x=35, y=200)
password_entry.place(x=10, y=230)
password_line.place(x=10, y=250)
pass_icon_label.place(x=10, y=200)
login_button.place(x=10, y=300)
new_label.place(x=10, y=350)
register_button.place(x=170, y=347)

mainroot.mainloop()
