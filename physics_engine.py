"""
physics_engine.py
Contains all physics calculations for F1 simulation
"""

import numpy as np

# Physical constants
g = 9.81  # Gravitational constant

def calculate_aerodynamics(rho, V_entry, S_fw, S_rw, S_floor, S_diff, 
                         CL_fw, CL_rw, CL_floor, CL_diff,
                         r_fw_front, r_fw_rear, r_rw_front, r_rw_rear,
                         r_floor_front, r_floor_rear, r_diff_front, r_diff_rear):
    """
    Calculate aerodynamic downforces for each component
    """
    # Component downforces
    F_FW = 0.5 * rho * V_entry**2 * S_fw * CL_fw
    F_RW = 0.5 * rho * V_entry**2 * S_rw * CL_rw
    F_FLOOR = 0.5 * rho * V_entry**2 * S_floor * CL_floor
    F_DIFF = 0.5 * rho * V_entry**2 * S_diff * CL_diff
    
    # Total downforce distribution
    Front_DF = r_fw_front*F_FW + r_rw_front*F_RW + r_floor_front*F_FLOOR + r_diff_front*F_DIFF
    Rear_DF = r_fw_rear*F_FW + r_rw_rear*F_RW + r_floor_rear*F_FLOOR + r_diff_rear*F_DIFF
    F_DF_total = Front_DF + Rear_DF
    
    return F_FW, F_RW, F_FLOOR, F_DIFF, Front_DF, Rear_DF, F_DF_total


def calculate_cornering_forces(m, alpha, mu, g, V_entry, R_nominal, corner_angle_deg,
                              Front_DF, Rear_DF):
    """
    Calculate all cornering forces and slip conditions
    """
    # Centripetal acceleration
    a_lat_req = V_entry**2 / R_nominal
    F_lat_req_total = m * a_lat_req
    
    # Small angle correction
    if corner_angle_deg < 60:
        angle_factor = 0.4 + 0.6 * (corner_angle_deg / 60)
        F_lat_req_total *= angle_factor
    
    # Required forces per axle
    F_lat_req_front = alpha * F_lat_req_total
    F_lat_req_rear = (1-alpha) * F_lat_req_total
    
    # Maximum available forces
    F_lat_max_front = mu * (alpha * m * g + Front_DF)
    F_lat_max_rear = mu * ((1-alpha) * m * g + Rear_DF)
    
    # Grip margins
    front_margin = F_lat_max_front - F_lat_req_front
    rear_margin = F_lat_max_rear - F_lat_req_rear
    
    return (a_lat_req, F_lat_req_total, F_lat_req_front, F_lat_req_rear,
            F_lat_max_front, F_lat_max_rear, front_margin, rear_margin)


def detect_slip(front_margin, rear_margin, R_nominal, F_lat_req_front, F_lat_req_rear):
    """
    Determine slip mode and effective radius
    """
    k_under = 0.6
    k_over = 0.4
    
    if front_margin < 0 and rear_margin >= 0:
        slip_mode = "Understeer (front slips)"
        R_effective = R_nominal * (1 + k_under * (-front_margin) / (F_lat_req_front + 1e-9))
    elif rear_margin < 0 and front_margin >= 0:
        slip_mode = "Oversteer (rear slips)"
        R_effective = R_nominal * (1 + k_over * (-rear_margin) / (F_lat_req_rear + 1e-9))
    elif front_margin < 0 and rear_margin < 0:
        slip_mode = "All-slip (both axles)"
        R_effective = R_nominal * 2.0
    else:
        slip_mode = "Grip (within limits)"
        R_effective = R_nominal
    
    return slip_mode, R_effective


def calculate_max_corner_speed(F_lat_max_front, F_lat_max_rear, R_nominal, m):
    """
    Calculate maximum theoretical corner speed
    """
    F_lat_max_total = F_lat_max_front + F_lat_max_rear
    V_corner_max = np.sqrt(F_lat_max_total * R_nominal / m)
    return V_corner_max, V_corner_max * 3.6  # km/h


def generate_corner_trajectory(R_nominal, R_effective, corner_angle_deg, turn_direction):
    """
    Generate corner coordinates for plotting
    """
    theta_start = 0.0
    angles = theta_start + turn_direction * np.linspace(
        0, np.radians(corner_angle_deg), int(corner_angle_deg/360*100)
    )
    
    xs_nom = R_nominal * np.cos(angles)
    ys_nom = R_nominal * np.sin(angles)
    xs = R_effective * np.cos(angles)
    ys = R_effective * np.sin(angles)
    
    return angles, xs_nom, ys_nom, xs, ys


def simulate_acceleration(F_engine, m, rho, rolling_coeff, g,
                         S_fw, S_rw, S_floor, S_diff,
                         CL_fw, CL_rw, CL_floor, CL_diff,
                         dt_acc=0.1, t_max_acc=20.0):
    """
    Simulate straight-line acceleration
    """
    V_acc = 0.0
    V_list = []
    time_list = []
    
    for t in np.arange(0, t_max_acc, dt_acc):
        # Dynamic drag at current speed
        F_drag = 0.5 * rho * V_acc**2 * (
            S_fw*CL_fw + S_rw*CL_rw + S_floor*CL_floor + S_diff*CL_diff
        )
        F_roll = rolling_coeff * m * g
        
        # Net acceleration
        a_long = max(0, F_engine - F_drag - F_roll) / m
        V_acc += a_long * dt_acc
        
        V_list.append(V_acc * 3.6)  # km/h
        time_list.append(t)
    
    return time_list, V_list


def calculate_force_curve(F_engine, m, rho, rolling_coeff, g,
                         S_fw, S_rw, S_floor, S_diff,
                         CL_fw, CL_rw, CL_floor, CL_diff,
                         max_speed_kmh=300):
    """
    Calculate force vs speed curve
    """
    speeds_mps = np.linspace(0, max_speed_kmh/3.6, 20)
    
    engine_forces = []
    drag_forces = []
    net_forces = []
    
    for v in speeds_mps:
        F_drag = 0.5 * rho * v**2 * (
            S_fw*CL_fw + S_rw*CL_rw + S_floor*CL_floor + S_diff*CL_diff
        )
        F_roll = rolling_coeff * m * g
        net_force = F_engine - F_drag - F_roll
        
        engine_forces.append(F_engine)
        drag_forces.append(F_drag)
        net_forces.append(max(0, net_force))
    
    speeds_kmh = [s * 3.6 for s in speeds_mps]
    return speeds_kmh, engine_forces, drag_forces, net_forces