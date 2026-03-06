import os
from h5py import File

from src.preprocessing.parse_trigger import parse_trigger

SESSION = "02ES_ses10.12.2025_calib_v1.1"
SUBJECT = SESSION[:SESSION.find("_")]
DATA_FOLDER = os.path.join(r".\data\raw\pilot\01_calib_sessions", SESSION, "data")

DATA_FOLDER_OUTPUT = os.path.join(r".\data\interim\pilot\parsed_trigger\01_calib_sessions")

for filename in os.listdir(DATA_FOLDER):
    if filename == "01-opened-closed-eyes.hdf":
        continue
    data = parse_trigger(os.path.join(DATA_FOLDER, filename))
    
    new_filename = os.path.join(DATA_FOLDER_OUTPUT, SUBJECT+"_"+filename)
    with File(new_filename, "w") as h5f:
        h5f.create_dataset("data", data=data)

    print("---{} processed---".format(filename))