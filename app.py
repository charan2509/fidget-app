import streamlit as st
import plotly.graph_objects as go

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="BMI & Calorie Calculator",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ BMI, Calories & Protein Calculator")
st.caption("Professional health metrics using validated formulas")

st.divider()

# ------------------ UNIT SELECTION ------------------
unit = st.radio("Units", ["Metric (kg, cm)", "Imperial (lb, ft/in)"], horizontal=True)

# ------------------ INPUTS ------------------
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=10, max_value=100, value=22)
    gender = st.selectbox("Gender", ["Male", "Female"])

with col2:
    activity = st.selectbox(
        "Activity Level",
        [
            "Sedentary (little or no exercise)",
            "Light (1–3 days/week)",
            "Moderate (3–5 days/week)",
            "Active (6–7 days/week)",
            "Very Active (hard training)"
        ]
    )

st.divider()

# ------------------ BODY INPUT ------------------
if unit.startswith("Metric"):
    weight = st.number_input("Weight (kg)", min_value=20.0, max_value=300.0, value=75.0)
    height = st.number_input("Height (cm)", min_value=100.0, max_value=230.0, value=175.0)
else:
    weight_lb = st.number_input("Weight (lb)", min_value=50.0, max_value=660.0, value=165.0)
    ft = st.number_input("Height (ft)", min_value=3, max_value=7, value=5)
    inch = st.number_input("Height (in)", min_value=0, max_value=11, value=8)
    weight = weight_lb * 0.453592
    height = (ft * 30.48) + (inch * 2.54)

# ------------------ BMI ------------------
bmi = weight / ((height / 100) ** 2)

if bmi < 18.5:
    bmi_status = "Underweight"
elif bmi < 25:
    bmi_status = "Normal"
elif bmi < 30:
    bmi_status = "Overweight"
else:
    bmi_status = "Obese"

# ------------------ BMI GAUGE ------------------
fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=bmi,
    number={"suffix": " BMI"},
    gauge={
        "axis": {"range": [0, 40]},
        "bar": {"color": "#4CAF50"},
        "steps": [
            {"range": [0, 18.5], "color": "#ADD8E6"},
            {"range": [18.5, 25], "color": "#90EE90"},
            {"range": [25, 30], "color": "#FFD580"},
            {"range": [30, 40], "color": "#FF7F7F"},
        ],
        "threshold": {
            "line": {"color": "black", "width": 4},
            "thickness": 0.75,
            "value": bmi,
        },
    },
))

st.subheader("📊 BMI Meter")
st.plotly_chart(fig, use_container_width=True)
st.metric("BMI Category", bmi_status)

# ------------------ IDEAL WEIGHT RANGE ------------------
min_weight = 18.5 * ((height / 100) ** 2)
max_weight = 24.9 * ((height / 100) ** 2)

if bmi < 18.5:
    diff = round(min_weight - weight, 1)
    weight_msg = f"You are **{diff} kg under** the healthy range"
elif bmi > 24.9:
    diff = round(weight - max_weight, 1)
    weight_msg = f"You are **{diff} kg above** the healthy range"
else:
    weight_msg = "You are within the **healthy weight range** ✅"

st.info(weight_msg)

# ------------------ BMR ------------------
if gender == "Male":
    bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
else:
    bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

activity_multipliers = {
    "Sedentary (little or no exercise)": 1.2,
    "Light (1–3 days/week)": 1.375,
    "Moderate (3–5 days/week)": 1.55,
    "Active (6–7 days/week)": 1.725,
    "Very Active (hard training)": 1.9
}

tdee = bmr * activity_multipliers[activity]

# ------------------ CALORIES ------------------
maintenance = round(tdee)
fat_loss = round(tdee - 500)
muscle_gain = round(tdee + 300)

# ------------------ PROTEIN ------------------
protein_min = round(weight * 0.8)       # general health
protein_maint = round(weight * 1.2)     # maintenance
protein_gain = round(weight * 1.8)      # muscle gain

st.divider()

# ------------------ OUTPUT ------------------
st.subheader("🔥 Daily Calories")

c1, c2, c3 = st.columns(3)
c1.metric("Fat Loss", f"{fat_loss} kcal")
c2.metric("Maintenance", f"{maintenance} kcal")
c3.metric("Muscle Gain", f"{muscle_gain} kcal")

st.subheader("🥩 Protein Intake (grams/day)")

p1, p2, p3 = st.columns(3)
p1.metric("Minimum", f"{protein_min} g")
p2.metric("Maintenance", f"{protein_maint} g")
p3.metric("Muscle Gain", f"{protein_gain} g")

st.caption("Protein based on body weight (evidence-based ranges)")
st.caption("Calories via Mifflin-St Jeor equation")

st.divider()
st.caption("⚠️ Estimates only. Not a medical diagnosis.")
