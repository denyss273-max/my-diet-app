import streamlit as st
import pandas as pd
import datetime
import os

import plotly.express as px

st.set_page_config(page_title="BodyTrack 2026", layout="wide")

def load_data():
    if os.path.exists('diary.csv'):
        return pd.read_csv('diary.csv')
    return pd.DataFrame(columns=['Дата', 'Продукт', 'Ккал'])

data = load_data()

st.sidebar.header("⚙️ Налаштування")
weight = st.sidebar.number_input("Вага (кг)", value=75.0)
goal = st.sidebar.number_input("Ціль ккал на день", value=1800)

st.title("📊 Мій персональний трекер")

st.subheader("🍕 Додати прийом їжі")
col1, col2 = st.columns([2, 1])
with col1:
    food_name = st.text_input("Що ви з'їли?", key="food")
with col2:
    food_cal = st.number_input("Ккал", min_value=0, step=10, key="cal")

if st.button("Зберегти"):
    if food_name:
        new_row = pd.DataFrame({
            'Дата': [datetime.date.today().strftime("%Y-%m-%d")],
            'Продукт': [food_name],
            'Ккал': [food_cal]
        })
        data = pd.concat([data, new_row], ignore_index=True)
        data.to_csv('diary.csv', index=False)
        st.success(f"Додано: {food_name}")
        st.rerun()

st.divider()
today = datetime.date.today().strftime("%Y-%m-%d")
today_sum = data[data['Дата'] == today]['Ккал'].sum()

c1, c2 = st.columns(2)
c1.metric("Сьогодні спожито", f"{int(today_sum)} ккал")
c2.metric("Залишилось", f"{int(goal - today_sum)} ккал")

if not data.empty:
    st.subheader("📈 Динаміка за тиждень")
    daily_stats = data.groupby('Дата')['Ккал'].sum().reset_index()
    fig = px.bar(daily_stats, x='Дата', y='Ккал',
                 color='Ккал', color_continuous_scale='GnBu')
    st.plotly_chart(fig, use_container_width=True)

    with st.expander("Переглянути всі записи"):
        st.dataframe(data, use_container_width=True)