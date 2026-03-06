import os
from src.analysis.receive_csp_components import receive_csp_components

DATASET = "pilot/01_calib_sessions"
SESSION = "02ES_ses10.12.2025_calib_v1.1"
DATA_FOLDER = os.path.join(r".\data\raw\pilot\01_calib_sessions", SESSION, "data")



receive_csp_components(DATA_FOLDER)