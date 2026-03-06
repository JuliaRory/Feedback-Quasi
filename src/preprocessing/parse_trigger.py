import numpy as np 

from src.utils.parse_h5df import load_h5df, ttl2binary, reverse_trigger
from src.utils.fb_quasi_parse_events import trigger_to_event_v1_1


def parse_trigger(data_filename):
    data, _ = load_h5df(data_filename)
    signal = data[:, :-1]

    trigger = ttl2binary(data[:, -1], bit_index=0)
    trigger = reverse_trigger(trigger)
    events, _ = trigger_to_event_v1_1(trigger, window_size=600)        # 1 - motor, 2 - rest

    data_new = np.concatenate([signal, events.reshape((-1, 1))], axis=1)
    return data_new
    
