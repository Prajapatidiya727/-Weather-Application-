import streamlit as st
from datetime import datetime
import requests

st.set_page_config(page_title='🌦️ Weather Application',page_icon="🌦️",layout="centered")

st.title("🌍 World Weather App")
st.caption("This is global weather app where you will get the Weather by just entering the name of the metro City")

with st.sidebar:
      st.title("Weather Data by Entering City Name")
      city=st.text_input("Enter City Name", placeholder='eg...Mumbai,paris,Dubai')
      st.markdown("---")
      st.subheader("📌 Options")
      unit=st.radio("Choose thhe Weather Measure",['Fahrenheit','Celsius'])
      show_Humidity=st.checkbox('select humidity',value=True)
      show_Wind=st.checkbox('select wind',value=True)
      st.markdown('--')
      search=st.button('🔍Search Weather')
      st.caption('Decoded By Diya ✨')
      
API_KEY="ab807163c8c08e85b3b03c4cf22c11d9"
def get_weather(city, units="metric"):
      try:
            url=f"https://api.openweathermap.org/data/2.5/weather"
            params={'q':city,'appid':API_KEY,'units':units}
            res=requests.get(url,params=params)
            data=res.json()
            
            if  res.status_code==200:
                  return {
                         "City": data["name"],
                         "Country": data["sys"]["country"],
                         "Temperature": data["main"]["temp"],
                         "Feels Like": data["main"]["feels_like"],
                         "Humidity": data["main"]["humidity"],
                         "Weather": data["weather"][0]["description"].title(),
                         "Wind Speed": data["wind"]["speed"],
                         "Icon": data["weather"][0]["icon"],
                         "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                  }
            else:
                  return{'error': data.get('message','unknown error')}
      except Exception as e:
            return{'error': str(e)}

if search and city:
      unit_param = "imperial" if unit == "Fahrenheit" else "metric"
      result=get_weather(city,units=unit_param)
      
      if 'error' in result:
            st.error(f"❌ error: {result['error']}")
      else:
            st.success(f"✅ Weather of  {result['City']},{result['Country']}")
            
      col1,col2=st.columns([1,3])
      with col1:
            icon_url=f"http://openweathermap.org/img/wn/{result['Icon']}@2x.png"
            st.image(icon_url)
      with col2:
            st.subheader(f"{result['Weather']}")
            st.write(f"{result['City']}, {result['Country']}")
            st.write(f"🕒 Last Updated: {result['Timestamp']}")
            
      st.divider()
      
      temp_unit='f' if unit=="Fahrenheit" else "°C"
      wind_unit='mph' if unit=="Fahrenheit" else "m/s"
      
      col3,col4=st.columns(2)
      col3.metric("🌡️ Temperature ", f"{result['Temperature']}{temp_unit}")
      col4.metric(" 🌬️ Feels Like: ", f"{result['Feels Like']}{temp_unit}")
      
      col5,col6=st.columns(2)
      if show_Humidity or show_Wind:
            col5.metric("💧 Humidity",f"{result['Humidity']}%")
      if show_Wind:
            col6.metric(" 💨 Wind Speed",f"{result['Wind Speed']}{wind_unit}")
            

      st.markdown("Weather Tips")
      temp=result['Temperature']

      if unit=="Fahrenheit":
            temp=(temp-32)*5/9
            
      if temp >35:
            st.warning('❤️‍🔥 It is hot outside keep a keep cold coffee with you.')
      elif temp <10:
            st.info("☃️ it's cold outside keep a hot girl with you ")
      elif   20 <=temp <=30:  
            st.success('😊 weather is pleasent you can plan outing with friends ')   
      else:
            st. write('☔ raining keep ☂️ with you')
            
elif search:
      st.warning('⚠️ Enter the correct name of city or enter well')