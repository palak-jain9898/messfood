import streamlit as st
import pandas as pd
import numpy as np

# -------------------------------
# App Title
# -------------------------------
st.title("🍱 Mess Food Wastage Analyzer")
st.write("Analyze and monitor daily food wastage in your college mess using Pandas & NumPy.")

# -------------------------------
# Sample Data (Stored Locally)
# -------------------------------
data = {
    'Day': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    'Cooked_kg': [50, 40, 60, 45, 55],
    'Consumed_kg': [45, 38, 50, 40, 48]
}

df = pd.DataFrame(data)

# -------------------------------
# Calculations
# -------------------------------
df['Wastage_kg'] = df['Cooked_kg'] - df['Consumed_kg']
df['Wastage_%'] = np.round((df['Wastage_kg'] / df['Cooked_kg']) * 100, 2)

avg_waste = np.mean(df['Wastage_%'])
max_day = df.loc[df['Wastage_kg'].idxmax(), 'Day']

# -------------------------------
# Display Section
# -------------------------------
st.subheader("📊 Mess Data")
st.dataframe(df, use_container_width=True)

st.subheader("📈 Summary Report")
st.write(f"**Average Wastage:** {avg_waste:.2f}%")
st.write(f"**Day with Maximum Wastage:** {max_day}")

# -------------------------------
# Optional User Input
# -------------------------------
st.subheader("➕ Add Your Own Data")

new_day = st.text_input("Enter Day (e.g., Saturday)")
cooked = st.number_input("Food Cooked (kg)", min_value=0.0)
consumed = st.number_input("Food Consumed (kg)", min_value=0.0)

if st.button("Add Data"):
    if new_day and cooked >= consumed:
        new_entry = pd.DataFrame({
            'Day': [new_day],
            'Cooked_kg': [cooked],
            'Consumed_kg': [consumed],
            'Wastage_kg': [cooked - consumed],
            'Wastage_%': [round(((cooked - consumed) / cooked) * 100, 2)]
        })
        df = pd.concat([df, new_entry], ignore_index=True)
        st.success("✅ New data added successfully!")
        st.dataframe(df)
    else:
        st.error("⚠️ Please enter valid data (Cooked ≥ Consumed).")

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption("Developed by a B.Tech Student | Powered by Streamlit + Pandas + NumPy")
