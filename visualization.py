"""
visualization.py
Contains all plotting functions for F1 simulation
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

def plot_corner(corner_name, slip_mode, speed_kmh, speed_corner_max_kmh,
               xs_nom, ys_nom, xs, ys, angles, R_nominal, R_effective, time_index=0):
    """
    Creates a visualization of the corner with car position and direction
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_aspect("equal", "box")
    
    # Plot paths
    ax.plot(xs_nom, ys_nom, '--', label='Nominal path')
    ax.plot(xs, ys, '-', label='Actual path')
    ax.plot(xs[:time_index+1], ys[:time_index+1], 'b', linewidth=3)
    
    # Car position and direction
    ax.plot(xs[time_index], ys[time_index], 's', markersize=12, label='Car')
    
    dx = -np.sin(angles[time_index])
    dy = np.cos(angles[time_index])
    
    arrow = FancyArrowPatch(
        (xs[time_index], ys[time_index]),
        (xs[time_index] + 4*dx, ys[time_index] + 4*dy),
        mutation_scale=10, arrowstyle='-|>', linewidth=1.5
    )
    ax.add_patch(arrow)
    
    # Set limits
    max_R = max(R_nominal, R_effective)
    ax.set_xlim(-1.2*max_R, 1.2*max_R)
    ax.set_ylim(-1.2*max_R, 1.2*max_R)
    
    # Title
    ax.set_title(f"{corner_name} — {slip_mode} — V_entry: {speed_kmh} km/h — V_max: {speed_corner_max_kmh:.1f} km/h")
    ax.legend()
    
    return fig


def plot_acceleration_curve(time_list, V_list):
    """
    Plot velocity vs time for acceleration
    """
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(time_list, V_list, 'r', linewidth=2)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Velocity (km/h)")
    ax.set_title("Straight-line Acceleration")
    ax.grid(True, alpha=0.3)
    ax.fill_between(time_list, V_list, alpha=0.2, color='red')
    
    return fig


def plot_force_vs_speed(speeds_kmh, engine_forces, drag_forces, net_forces):
    """
    Plot forces vs speed
    """
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(speeds_kmh, engine_forces, 'g-', label='Engine Force', linewidth=2)
    ax.plot(speeds_kmh, drag_forces, 'b-', label='Drag Force', linewidth=2)
    ax.plot(speeds_kmh, net_forces, 'r--', label='Net Force', linewidth=2)
    ax.set_xlabel("Speed (km/h)")
    ax.set_ylabel("Force (N)")
    ax.set_title("Force vs Speed")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_ylim(0, max(engine_forces)*1.1)
    
    return fig


def plot_downforce_distribution(Front_DF, Rear_DF):
    """
    Pie chart for downforce distribution
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    
    df_values = [Front_DF, Rear_DF]
    df_labels = [f'Front: {Front_DF/1000:.1f} kN', f'Rear: {Rear_DF/1000:.1f} kN']
    df_colors = ['#FF6B6B', '#4ECDC4']
    
    ax.pie(df_values, labels=df_labels, colors=df_colors,
           autopct='%1.1f%%', startangle=90)
    ax.set_title('Downforce Distribution')
    
    return fig


def plot_aero_components(F_FW, F_RW, F_FLOOR, F_DIFF):
    """
    Bar chart showing each aero component's contribution
    """
    fig, ax = plt.subplots(figsize=(8, 4))
    
    components = ['Front Wing', 'Rear Wing', 'Floor', 'Diffuser']
    forces = [F_FW/1000, F_RW/1000, F_FLOOR/1000, F_DIFF/1000]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    
    bars = ax.bar(components, forces, color=colors)
    ax.set_ylabel('Force (kN)')
    ax.set_title('Downforce by Aero Component')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                f'{height:.2f}', ha='center', va='bottom')
    
    return fig


def plot_force_margins(F_lat_req_front, F_lat_max_front, F_lat_req_rear, F_lat_max_rear):
    """
    Bar chart comparing required vs available lateral forces
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    
    categories = ['Front Required', 'Front Available', 'Rear Required', 'Rear Available']
    values = [F_lat_req_front, F_lat_max_front, F_lat_req_rear, F_lat_max_rear]
    colors = ['#FF9999', '#99FF99', '#FFB366', '#66B3FF']
    
    bars = ax.bar(categories, values, color=colors)
    ax.set_ylabel('Lateral Force (N)')
    ax.set_title('Lateral Force Analysis')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 100,
                f'{height/1000:.1f} kN', ha='center', va='bottom')
    
    # Add lower limit line
    ax.axhline(y=min(F_lat_max_front, F_lat_max_rear), color='r', 
               linestyle='--', alpha=0.5, label='Lower Limit')
    ax.legend()
    
    return fig