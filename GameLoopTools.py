import numpy as np
def oscillation_generator(current_time, speed, amplitude, shift):    
    sim_time = (current_time % ((1 / speed) * 6000)) / (1 / speed * 6000)
    oscillation_time = amplitude * (np.absolute(sim_time * 4 - 2) - 1) + shift
    return oscillation_time
