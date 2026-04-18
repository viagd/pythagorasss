import streamlit as st

from math import sqrt

def int_or_float(num):
    if float(num) == int(num):
        return int(num)
    else:
        num = round(num, 3)
        return float(num)


st.title("מחשבון פיתגורס")
        
which_side = st.text_input("כמה צלעות ניצבות נתונות (1/2)")      

if which_side == "2":
    side1 = st.number_input(" האורך של הצלע הראשונה (ס'מ)")
    side1 = float(side1)
    side1 = int_or_float(side1)
    side2 = st.number_input(" האורך של הצלע השנייה (ס'מ) ")
    side2 = float(side2)
    side2 = int_or_float(side2)
    squard1 = side1 * side1
    squard1 = int_or_float(squard1)
    squard2 = side2 * side2
    squard2 = int_or_float(squard2)
    squard3 = squard1 + squard2
    squard3 = int_or_float(squard3)
    st.subheader(f"{side1} x {side1} = {squard1} ")
    st.subheader(f"{side2} x {side2} = {squard2} ")
    st.subheader(f"{squard1} + {squard2} = {squard3} ")
    side3 = sqrt(squard3)
    side3 = int_or_float(side3)
    perimeter = side1 + side2 + side3
    perimeter = int_or_float(perimeter)
    area = side1 * side2
    area /= 2
    area = int_or_float(area)
    st.subheader(f": השורש של {squard3} שווה {side3} ,אז")
    st.title(f"הצלע השלישית שווה {side3} ס'מ")
    st.header(f"ההיקף שווה {perimeter} ס'מ")
    st.header(f"השטח שווה {area} סמ'ר") 
    
    
if which_side == "1":
     side1 = st.number_input("האורך של היתר (ס'מ) ")
     side1 = float(side1)
     side1 = int_or_float(side1)
     side2 = st.number_input("האורך של הניצב (ס'מ) ")
     side2 = float(side2)
     side2 = int_or_float(side2)
     squard1 = side1 * side1
     squard1 = int_or_float(squard1)
     squard2 = side2 * side2
     squard2 = int_or_float(squard2)
     squard3 = squard1 - squard2
     squard3 = int_or_float(squard3)
     st.subheader(f"{side1} x {side1} = {squard1} ")
     st.subheader(f"{side2} x {side2} = {squard2} ")
     st.subheader(f"{squard1} - {squard2} = {squard3} ")
     side3 = sqrt(squard3)
     side3 = int_or_float(side3)
     perimeter = side1 + side2 + side3
     perimeter = int_or_float(perimeter)
     area = side3 * side2
     area /= 2
     area = int_or_float(area)
     st.subheader(f": השורש של {squard3} שווה {side3} , אז")
     st.title(f" הניצב השני שווה {side3} ס'מ")
     st.header(f" ההיקף שווה {perimeter} ס'מ")
     st.header(f" השטח שווה {area} סמ'ר")