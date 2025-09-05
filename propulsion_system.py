import numpy as np

def calculate_thrust_vector(current_thrust, desired_direction, control_gains):
    """
    Calculates the thrust vector based on current thrust, desired direction, and control gains.
    """
    # Simulate complex calculations
    error = desired_direction - current_thrust['direction']
    correction = control_gains['proportional'] * error + \
                 control_gains['integral'] * np.sum(error) + \
                 control_gains['derivative'] * (error - current_thrust['previous_error'])
    
    new_thrust_vector = {
        'magnitude': current_thrust['magnitude'],
        'direction': current_thrust['direction'] + correction
    }
    return new_thrust_vector

def adjust_nozzle_angle(current_angle, target_angle, adjustment_rate):
    """
    Adjusts the nozzle angle towards the target angle at a given rate.
    """
    if abs(target_angle - current_angle) < adjustment_rate:
        return target_angle
    elif target_angle > current_angle:
        return current_angle + adjustment_rate
    else:
        return current_angle - adjustment_rate
