import streamlit as st

st.title("Unit Converter Hub")

unit1 = st.selectbox("Select a unit you want to convert: ", ['Length', 'Weight/Mass', 'Volume', 'Temperature', 'Area', 'Speed'])
if unit1=='Weight/Mass':
    length_unit = st.selectbox("Select a weight/mass unit you want to convert: ", ['kg', 'g', 'pounds', 'ounces'])
    if length_unit=='kg':
        kg = st.number_input("Enter weight (kg):", min_value=0.0, format="%.2f")
        length_unit2 = st.selectbox("Select a result unit you want to see: ", ['g', 'pounds', 'ounces'])
        if length_unit2=='g':
            result = kg*1000
            st.success(f"Converted: {result}g")
        elif length_unit2=='pounds':
            result = kg*2.20462262
            st.success(f"Converted: {result}\tpounds")
        elif length_unit2=='ounces':
            result = kg*35.2739619
            st.success(f"Converted: {result}\tounces")

    elif length_unit=='g':
        g = st.number_input("Enter weight (g):", min_value=0.0, format="%.2f")
        length_unit2 = st.selectbox("Select a result unit you want to see: ", ['kg', 'pounds', 'ounces'])
        if length_unit2=='kg':
            result = g / 1000
            st.success(f"Converted: {result}g")
        elif length_unit2=='pounds':
            result = g*0.00220462
            st.success(f"Converted: {result}\tpounds")
        elif length_unit2=='ounces':
            result = g*0.03527396
            st.success(f"Converted: {result}\tounces")
    
    elif length_unit=='pounds':
        pounds = st.number_input("Enter pounds:", min_value=0.0, format="%.2f")
        length_unit2 = st.selectbox("Select a result unit you want to see: ", ['kg', 'g', 'ounces'])
        if length_unit2=='kg':
            result = pounds*0.45359237
            st.success(f"Converted: {result}kg")
        elif length_unit2=='g':
            result = pounds*453.59237
            st.success(f"Converted: {result}\tg")
        elif length_unit2=='ounces':
            result = pounds*16
            st.success(f"Converted: {result}\tounces")   

    elif length_unit=='ounces':
        ounces = st.number_input("Enter ounces:", min_value=0.0, format="%.2f")
        length_unit2 = st.selectbox("Select a result unit you want to see: ", ['kg', 'g', 'pounds'])
        if length_unit2=='kg':
            result = ounces*0.02834952
            st.success(f"Converted: {result}kg")
        elif length_unit2=='g':
            result = ounces*28.3495231
            st.success(f"Converted: {result}\tg")
        elif length_unit2=='pounds':
            result = ounces*0.0625
            st.success(f"Converted: {result}\tpounds")   

elif unit1=='Length':
        mass_unit = st.selectbox("Select a weight/mass unit you want to convert: ", ['cm', 'mm', 'km', 'm'])
        if mass_unit =="cm":
            cm = st.number_input("Enter cm:", min_value=0.0, format="%.2f")
            length_unit2 = st.selectbox("Select a result unit you want to see: ", ['mm', 'km', 'm'])
            if length_unit2=='mm':
                result = cm*10
                st.success(f"Converted: {result}\tmm")
            elif length_unit2=='km':
                result = cm*0.00001
                st.success(f"Converted: {result}\tkm")
            elif length_unit2=='m':
                result = cm*0.01
                st.success(f"Converted: {result}\tm")
        

        elif mass_unit =="mm":
            cm = st.number_input("Enter mm:", min_value=0.0, format="%.2f")
            length_unit2 = st.selectbox("Select a result unit you want to see: ", ['cm', 'km', 'm'])
            if length_unit2=='cm':
                result = cm/10
                st.success(f"Converted: {result}\tcm")
            elif length_unit2=='km':
                result = cm*0.000001
                st.success(f"Converted: {result}\tkm")
            elif length_unit2=='m':
                result = cm*0.001
                st.success(f"Converted: {result}\tm")

        elif mass_unit =="km":
            km = st.number_input("Enter km:", min_value=0.0, format="%.2f")
            length_unit2 = st.selectbox("Select a result unit you want to see: ", ['cm', 'mm', 'm'])
            if length_unit2=='cm':
                result = km*100
                st.success(f"Converted: {result}\tcm")
            elif length_unit2=='mm':
                result = km*100000
                st.success(f"Converted: {result}\tmm")
            elif length_unit2=='m':
                result = km*1000
                st.success(f"Converted: {result}\tm")

        elif mass_unit =="m":
            m = st.number_input("Enter m:", min_value=0.0, format="%.2f")
            length_unit2 = st.selectbox("Select a result unit you want to see: ", ['cm', 'mm', 'km'])
            if length_unit2=='cm':
                result = m*100
                st.success(f"Converted: {result}\tcm")
            elif length_unit2=='mm':
                result = m*100000
                st.success(f"Converted: {result}\tmm")
            elif length_unit2=='km':
                result = m*0.001
                st.success(f"Converted: {result}\tkm")

elif unit1=='Volume':
    volume_unit = st.selectbox("Select a volume unit you want to convert: ", ['L', 'mL', 'gallon', 'cup'])
    if volume_unit=='L':
        L = st.number_input("Enter volume (L):", min_value=0.0, format="%.2f")
        volume_unit2 = st.selectbox("Select a result unit you want to see: ", ['mL', 'gallon', 'cup'])
        if volume_unit2=='mL':
            result = L*1000
            st.success(f"Converted: {result}\tmL")
        elif volume_unit2=='gallon':
            result = L*0.264172052
            st.success(f"Converted: {result}\tgallon")
        elif volume_unit2=='cup':
            result = L*4.22675284
            st.success(f"Converted: {result}\tcup")

    elif volume_unit=='mL':
        mL = st.number_input("Enter volume (mL):", min_value=0.0, format="%.2f")
        volume_unit2 = st.selectbox("Select a result unit you want to see: ", ['L', 'gallon', 'cup'])
        if volume_unit2=='L':
            result = mL/1000
            st.success(f"Converted: {result}\tL")
        elif volume_unit2=='gallon':
            result = mL*0.000264172052
            st.success(f"Converted: {result}\tgallon")
        elif volume_unit2=='cup':
            result = mL*0.00422675284
            st.success(f"Converted: {result}\tcup")

elif unit1=='Temperature':
    temperature_unit = st.selectbox("Select a temperature unit you want to convert: ", ['Celsius', 'Fahrenheit', 'Kelvin'])
    if temperature_unit=='Celsius':
        celsius = st.number_input("Enter temperature (Celsius):", format="%.2f")
        temperature_unit2 = st.selectbox("Select a result unit you want to see: ", ['Fahrenheit', 'Kelvin'])
        if temperature_unit2=='Fahrenheit':
            result = (celsius * 9/5) + 32
            st.success(f"Converted: {result}\tFahrenheit")
        elif temperature_unit2=='Kelvin':
            result = celsius + 273.15
            st.success(f"Converted: {result}\tKelvin")

    elif temperature_unit=='Fahrenheit':
        fahrenheit = st.number_input("Enter temperature (Fahrenheit):", format="%.2f")
        temperature_unit2 = st.selectbox("Select a result unit you want to see: ", ['Celsius', 'Kelvin'])
        if temperature_unit2=='Celsius':
            result = (fahrenheit - 32) * 5/9
            st.success(f"Converted: {result}\tCelsius")
        elif temperature_unit2=='Kelvin':
            result = (fahrenheit - 32) * 5/9 + 273.15
            st.success(f"Converted: {result}\tKelvin")
    
    elif temperature_unit=='Kelvin':
        kelvin = st.number_input("Enter temperature (Kelvin):", format="%.2f")
        temperature_unit2 = st.selectbox("Select a result unit you want to see: ", ['Celsius', 'Fahrenheit'])
        if temperature_unit2=='Celsius':
            result = kelvin - 273.15
            st.success(f"Converted: {result}\tCelsius")
        elif temperature_unit2=='Fahrenheit':
            result = (kelvin - 273.15) * 9/5 + 32
            st.success(f"Converted: {result}\tFahrenheit")

elif unit1=='Area':
    area_unit = st.selectbox("Select an area unit you want to convert: ", ['square meter', 'square kilometer', 'square mile', 'acre'])
    if area_unit=='square meter':
        square_meter = st.number_input("Enter area (square meter):", min_value=0.0, format="%.2f")
        area_unit2 = st.selectbox("Select a result unit you want to see: ", ['square kilometer', 'square mile', 'acre'])
        if area_unit2=='square kilometer':
            result = square_meter*1e-6
            st.success(f"Converted: {result}\tsquare kilometer")
        elif area_unit2=='square mile':
            result = square_meter*3.86102159e-7
            st.success(f"Converted: {result}\tsquare mile")
        elif area_unit2=='acre':
            result = square_meter*0.000247105381
            st.success(f"Converted: {result}\tacre")
    
    elif area_unit=='square kilometer':
        square_kilometer = st.number_input("Enter area (square kilometer):", min_value=0.0, format="%.2f")
        area_unit2 = st.selectbox("Select a result unit you want to see: ", ['square meter', 'square mile', 'acre'])
        if area_unit2=='square meter':
            result = square_kilometer*1e6
            st.success(f"Converted: {result}\tsquare meter")
        elif area_unit2=='square mile':
            result = square_kilometer*0.386102159
            st.success(f"Converted: {result}\tsquare mile")
        elif area_unit2=='acre':
            result = square_kilometer*247.105381
            st.success(f"Converted: {result}\tacre")
    
    elif area_unit=='square mile':
        square_mile = st.number_input("Enter area (square mile):", min_value=0.0, format="%.2f")
        area_unit2 = st.selectbox("Select a result unit you want to see: ", ['square meter', 'square kilometer', 'acre'])
        if area_unit2=='square meter':
            result = square_mile*2.58998811e6
            st.success(f"Converted: {result}\tsquare meter")
        elif area_unit2=='square kilometer':
            result = square_mile*2.58998811
            st.success(f"Converted: {result}\tsquare kilometer")
        elif area_unit2=='acre':
            result = square_mile*640
            st.success(f"Converted: {result}\tacre")
    
    elif area_unit=='acre':
        acre = st.number_input("Enter area (acre):", min_value=0.0, format="%.2f")
        area_unit2 = st.selectbox("Select a result unit you want to see: ", ['square meter', 'square kilometer', 'square mile'])
        if area_unit2=='square meter':
            result = acre*4046.85642
            st.success(f"Converted: {result}\tsquare meter")
        elif area_unit2=='square kilometer':
            result = acre*0.00404685642
            st.success(f"Converted: {result}\tsquare kilometer")
        elif area_unit2=='square mile':
            result = acre*0.0015625
            st.success(f"Converted: {result}\tsquare mile")

elif unit1=='Speed':
    speed_unit = st.selectbox("Select a speed unit you want to convert: ", ['m/s', 'km/h', 'mph', 'knots'])
    if speed_unit=='m/s':
        mps = st.number_input("Enter speed (m/s):", min_value=0.0, format="%.2f")
        speed_unit2 = st.selectbox("Select a result unit you want to see: ", ['km/h', 'mph', 'knots'])
        if speed_unit2=='km/h':
            result = mps*3.6
            st.success(f"Converted: {result}\tkm/h")
        elif speed_unit2=='mph':
            result = mps*2.23693629
            st.success(f"Converted: {result}\tmph")
        elif speed_unit2=='knots':
            result = mps*1.94384449
            st.success(f"Converted: {result}\tknots")
    
    elif speed_unit=='km/h':
        kmh = st.number_input("Enter speed (km/h):", min_value=0.0, format="%.2f")
        speed_unit2 = st.selectbox("Select a result unit you want to see: ", ['m/s', 'mph', 'knots'])
        if speed_unit2=='m/s':
            result = kmh/3.6
            st.success(f"Converted: {result}\tm/s")
        elif speed_unit2=='mph':
            result = kmh*0.621371192
            st.success(f"Converted: {result}\tmph")
        elif speed_unit2=='knots':
            result = kmh*0.539956803
            st.success(f"Converted: {result}\tknots")
    
    elif speed_unit=='mph':
        mph = st.number_input("Enter speed (mph):", min_value=0.0, format="%.2f")
        speed_unit2 = st.selectbox("Select a result unit you want to see: ", ['m/s', 'km/h', 'knots'])
        if speed_unit2=='m/s':
            result = mph/2.23693629
            st.success(f"Converted: {result}\tm/s")
        elif speed_unit2=='km/h':
            result = mph*1.609344
            st.success(f"Converted: {result}\tkm/h")
        elif speed_unit2=='knots':
            result = mph*0.868976242
            st.success(f"Converted: {result}\tknots")
    
    elif speed_unit=='knots':
        knots = st.number_input("Enter speed (knots):", min_value=0.0, format="%.2f")
        speed_unit2 = st.selectbox("Select a result unit you want to see: ", ['m/s', 'km/h', 'mph'])
        if speed_unit2=='m/s':
            result = knots/1.94384449
            st.success(f"Converted: {result}\tm/s")
        elif speed_unit2=='km/h':
            result = knots*1.852
            st.success(f"Converted: {result}\tkm/h")
        elif speed_unit2=='mph':
            result = knots*1.15077945
            st.success(f"Converted: {result}\tmph")