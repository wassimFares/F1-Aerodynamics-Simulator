"""
app.py - Main Streamlit application for F1 Cornering & Acceleration Simulator
"""

import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Import our modular components
from physics_engine import (
    calculate_aerodynamics, calculate_cornering_forces, detect_slip,
    calculate_max_corner_speed, generate_corner_trajectory,
    simulate_acceleration, calculate_force_curve, g
)

from visualization import (
    plot_corner, plot_acceleration_curve, plot_force_vs_speed,
    plot_downforce_distribution, plot_aero_components, plot_force_margins
)

# ====================================================================
# 1. APP CONFIGURATION
# ====================================================================
st.set_page_config(layout="wide", page_title="F1 Cornering & Acceleration Simulator")
st.title("F1 Aero + Cornering + Acceleration Simulator")
st.markdown("""
Tune your wing/floor/diffuser setup, mass, tires, and corner parameters.
You can see cornering behavior, top speed in a corner, and straight-line acceleration.
""")

# ====================================================================
# 2. SIDEBAR CONTROLS - USER INPUTS
# ====================================================================

# 2.1 VEHICLE PARAMETERS
st.sidebar.header("Vehicle / corner parameters")
m = st.sidebar.number_input("Mass (kg)", value=740.0, min_value=500.0, max_value=1000.0, step=10.0)
alpha = 0.45  # Front weight distribution ratio
mu = st.sidebar.slider("Tire friction μ", min_value=0.5, max_value=2.2, value=1.6, step=0.05)

# 2.2 CORNER GEOMETRY
st.sidebar.header("Corner / speed")
corner_name = st.sidebar.text_input("Corner name", value="Sample Corner")
R_nominal = st.sidebar.number_input("Corner radius (m)", value=50.0, min_value=10.0, max_value=500.0, step=1.0)
corner_angle_deg = st.sidebar.number_input("Corner angle (deg)", value=90.0, min_value=10.0, max_value=360.0, step=1.0)

turn_direction = st.sidebar.selectbox("Turn direction", options=["Left", "Right"], index=0)
turn_direction = 1 if turn_direction=="Left" else -1

speed_kmh = st.sidebar.slider("Entry speed (km/h)", min_value=20, max_value=320, value=160, step=1)
V_entry = speed_kmh / 3.6

# 2.3 AERODYNAMICS
st.sidebar.header("Air / aero elements")
rho = st.sidebar.number_input("Air density ρ (kg/m³)", value=1.16, min_value=0.9, max_value=1.3, step=0.01)

st.sidebar.subheader("Reference areas (m²)")
S_fw = st.sidebar.number_input("S_front wing", value=1.0, min_value=0.1, max_value=5.0, step=0.1)
S_rw = st.sidebar.number_input("S_rear wing", value=1.0, min_value=0.1, max_value=5.0, step=0.1)
S_floor = st.sidebar.number_input("S_floor", value=2.5, min_value=0.5, max_value=10.0, step=0.1)
S_diff = st.sidebar.number_input("S_diffuser", value=1.0, min_value=0.1, max_value=5.0, step=0.1)

st.sidebar.subheader("Lift coefficients (C_L)")
CL_fw = st.sidebar.slider("C_L front wing", min_value=0.0, max_value=3.0, value=0.8, step=0.01)
CL_rw = st.sidebar.slider("C_L rear wing", min_value=0.0, max_value=4.0, value=1.1, step=0.01)
CL_floor = st.sidebar.slider("C_L floor", min_value=0.0, max_value=4.0, value=1.7, step=0.01)
CL_diff = st.sidebar.slider("C_L diffuser", min_value=0.0, max_value=2.0, value=0.6, step=0.01)

# Distribution ratios (could move to constants)
r_fw_front, r_fw_rear = 0.9, 0.1
r_rw_front, r_rw_rear = 0.1, 0.9
r_floor_front, r_floor_rear = 0.4, 0.6
r_diff_front, r_diff_rear = 0.25, 0.75

# 2.4 STRAIGHT-LINE ACCELERATION
st.sidebar.header("Straight acceleration")
F_engine = st.sidebar.number_input("Engine force (N)", value=15000.0, min_value=5000.0, max_value=22000.0, step=500.0)
rolling_coeff = 0.015

# ====================================================================
# 3. CALCULATIONS USING PHYSICS ENGINE
# ====================================================================

# Aerodynamics
(F_FW, F_RW, F_FLOOR, F_DIFF, Front_DF, Rear_DF, F_DF_total) = calculate_aerodynamics(
    rho, V_entry, S_fw, S_rw, S_floor, S_diff,
    CL_fw, CL_rw, CL_floor, CL_diff,
    r_fw_front, r_fw_rear, r_rw_front, r_rw_rear,
    r_floor_front, r_floor_rear, r_diff_front, r_diff_rear
)

# Cornering forces
(a_lat_req, F_lat_req_total, F_lat_req_front, F_lat_req_rear,
 F_lat_max_front, F_lat_max_rear, front_margin, rear_margin) = calculate_cornering_forces(
    m, alpha, mu, g, V_entry, R_nominal, corner_angle_deg, Front_DF, Rear_DF
)

# Slip detection
slip_mode, R_effective = detect_slip(
    front_margin, rear_margin, R_nominal, F_lat_req_front, F_lat_req_rear
)

# Maximum corner speed
V_corner_max, speed_corner_max_kmh = calculate_max_corner_speed(
    F_lat_max_front, F_lat_max_rear, R_nominal, m
)

# Corner trajectory
angles, xs_nom, ys_nom, xs, ys = generate_corner_trajectory(
    R_nominal, R_effective, corner_angle_deg, turn_direction
)

# Acceleration simulation
time_list, V_list = simulate_acceleration(
    F_engine, m, rho, rolling_coeff, g,
    S_fw, S_rw, S_floor, S_diff,
    CL_fw, CL_rw, CL_floor, CL_diff
)

# Force vs speed curve
speeds_kmh, engine_forces, drag_forces, net_forces = calculate_force_curve(
    F_engine, m, rho, rolling_coeff, g,
    S_fw, S_rw, S_floor, S_diff,
    CL_fw, CL_rw, CL_floor, CL_diff
)

# ====================================================================
# 4. STREAMLIT TABS INTERFACE
# ====================================================================
tab1, tab2, tab3 = st.tabs(["Corner Analysis", "Acceleration", "Force Distribution"])

with tab1:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Cornering Analysis")
        st.markdown(f"- **Slip mode:** {slip_mode}")
        st.markdown(f"- **Effective corner radius:** {R_effective:.1f} m")
        st.markdown(f"- **Max corner speed:** {speed_corner_max_kmh:.1f} km/h")
        st.markdown(f"- **Front lateral margin:** {front_margin:.0f} N")
        st.markdown(f"- **Rear lateral margin:** {rear_margin:.0f} N")
        
        # Grip margin
        total_margin = front_margin + rear_margin
        max_possible = F_lat_max_front + F_lat_max_rear
        grip_percentage = (total_margin / max_possible * 100) if max_possible > 0 else 0
        
        st.subheader("Grip Margin")
        st.progress(min(1.0, max(0.0, grip_percentage/100)))
        st.caption(f"Available grip margin: {grip_percentage:.1f}%")
        
    with col2:
        st.subheader("Corner Trajectory")
        t_idx = st.slider("Position along corner", 0, len(xs)-1, 0)
        fig_corner = plot_corner(corner_name, slip_mode, speed_kmh, speed_corner_max_kmh,
                                xs_nom, ys_nom, xs, ys, angles, R_nominal, R_effective, t_idx)
        st.pyplot(fig_corner)

with tab2:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Straight-line Acceleration")
        fig_acc = plot_acceleration_curve(time_list, V_list)
        st.pyplot(fig_acc)
        
        # Metrics
        final_speed = V_list[-1]
        time_to_200 = next((t for t, v in zip(time_list, V_list) if v >= 200), None)
        
        st.metric("Final Speed", f"{final_speed:.1f} km/h")
        if time_to_200:
            st.metric("0-200 km/h", f"{time_to_200:.1f} s")
    
    with col2:
        st.subheader("Force Analysis")
        fig_force = plot_force_vs_speed(speeds_kmh, engine_forces, drag_forces, net_forces)
        st.pyplot(fig_force)

with tab3:
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Downforce Distribution")
        fig_pie = plot_downforce_distribution(Front_DF, Rear_DF)
        st.pyplot(fig_pie)
        
        st.subheader("Aero Components Contribution")
        fig_aero = plot_aero_components(F_FW, F_RW, F_FLOOR, F_DIFF)
        st.pyplot(fig_aero)
    
    with col2:
        st.subheader("Force Margins")
        fig_margins = plot_force_margins(F_lat_req_front, F_lat_max_front, F_lat_req_rear, F_lat_max_rear)
        st.pyplot(fig_margins)
        
        st.subheader("Performance Summary")
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Total Downforce", f"{F_DF_total/1000:.2f} kN")
            st.metric("Lateral G-force", f"{a_lat_req/g:.2f}g")
        with col_b:
            st.metric("Cornering Speed", f"{speed_corner_max_kmh:.1f} km/h")
            st.metric("Balance Front/Rear", f"{Front_DF/Rear_DF:.2f}")