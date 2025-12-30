import cv2
import os
from datetime import date
from PIL import Image

today = date.today().strftime("%d/%m/%Y")

black = (0, 0, 0)
white = (255, 255, 255)

global addname, symptom1, symptom2, symptom3, symptom4, symptom5,doctname, medicine1, medicine2, medicine3, medicine4,medicine5, addage, addgender, addserial, addsignature, addsymptom, adddiagnosis, addadvice, templete, quantity, medname, af_bf, tim, medpos, qtypos, af_bfpos, timpos
addname = ""
symptom1 = ""
symptom2 = ""
symptom3 = ""
symptom4 = ""
symptom5 = ""
doctname= ""
medicine1 = ""
medicine2 = ""
medicine3 = ""
medicine4 = ""
medicine5 = ""
addage = ""
addgender = ""
addserial = ""
addsignature = ""
addsymptom = ""
adddiagnosis = ""
addadvice = ""
addmed = " "
templete = ""
medname = []
quantity = []
af_bf = []
tim = []
medpos = []
qtypos = []
af_bfpos = []
timpos = []


# symptom1=""


def generate():
    global addname, symptom1, symptom2, symptom3, symptom4, symptom5,doctname, medicine1, medicine2, medicine3, medicine4,medicine5, addage, addgender, addserial, addsignature, addsymptom, adddiagnosis, addadvice, templete, quantity, medname, af_bf, tim, medpos, qtypos, af_bfpos, timpos
    templete = cv2.imread(os.getcwd() + '/prescriptiontemp/template.png')
    write(str(addname), (210, 568), black, size=1.5)
    write(str(addage), (175, 642), black, size=1.5)
    write(str(addgender), (235, 718), black, size=1.5)
    write(str(addserial), (1185, 383), black, size=1.25)
    write(str(addsignature), (470, 1975), white, size=1.5)
    write(str(symptom1), (305, 795), black, size=1.5)
    write(str(symptom2), (305, 860), black, size=1.5)
    write(str(symptom3), (305, 925), black, size=1.5)
    write(str(symptom4), (305, 990), black, size=1.5)
    write(str(symptom5), (305, 1055), black, size=1.5)
    write(str(medicine1), (70, 1350), black, size=1.5)
    write(str(medicine2), (70, 1410), black, size=1.5)
    write(str(medicine3), (70, 1470), black, size=1.5)
    write(str(medicine4), (70, 1530), black, size=1.5)
    write(str(medicine5), (70, 1590), black, size=1.5)
    write(str(adddiagnosis), (300, 1155), black, size=1.5)
    write(str(addadvice), (230, 1823), black, size=1.5)
    write(str(today), (1100, 315), black, size=1.25)
    write(str(addmed), (120, 1200), black, size=1.5)
    write(str(doctname), (1050, 245), black, size=1.5)


def write(text, origin, color=black, size=0.6):
    global templete
    cv2.putText(templete, text, origin, cv2.FONT_HERSHEY_DUPLEX, size, color, 1, cv2.LINE_AA)


def name(x):
    global addname
    addname = x
    generate()


def age(x):
    global addage
    addage = x
    generate()


def gender(x):
    global addgender
    addgender = x.capitalize()
    generate()


def serial(x):
    global addserial
    addserial = x


def medicine(x):
    global addmed
    addmed = x


def signature(x):
    global addsignature
    addsignature = x
    generate()


def sym1(x):
    global symptom1
    symptom1 = x.capitalize()
    generate()


def sym2(x):
    global symptom2
    symptom2 = x.capitalize()
    generate()


def sym3(x):
    global symptom3
    symptom3 = x.capitalize()
    generate()


def sym4(x):
    global symptom4
    symptom4 = x.capitalize()
    generate()


def sym5(x):
    global symptom5
    symptom5 = x.capitalize()
    generate()


def med1(x):
    global medicine1
    medicine1 = x.capitalize()
    generate()


def med2(x):
    global medicine2
    medicine2 = x.capitalize()
    generate()


def med3(x):
    global medicine3
    medicine3 = x.capitalize()
    generate()


def med4(x):
    global medicine4
    medicine4 = x.capitalize()
    generate()


def med5(x):
    global medicine5
    medicine5 = x.capitalize()
    generate()

def docname(x):
    global doctname
    doctname = x
    generate()


def diagnosis(x):
    global adddiagnosis
    adddiagnosis = x
    generate()


def advice(x):
    global addadvice
    addadvice = x
    generate()


def save():
    count = 0
    global addserial
    im_pil = Image.fromarray(cv2.cvtColor(templete, cv2.COLOR_BGR2RGB))
    im_pil.save("prescription" + str(addserial) + ".pdf", "PDF", resolution=100)
