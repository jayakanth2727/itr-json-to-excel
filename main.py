from stages.S1_COLLECTING import collect_data
from stages.S2_VALIDATEING import validate_data
from stages.S3_VERIFYING import verify_data
from stages.S4_EXTRACTING import extract_data
from stages.S5_PREPROCESSING  import preprocess_data
from stages.S6_PROCESSING import process_data
from stages.S7_RENDERING import render_data

if __name__ == "__main__":

    all_data = {}

    collect_data(all_data)
    print("collect complete")

    validate_data(all_data)
    print("valiadte complete")

    verify_data(all_data)
    print("verify complete")

    extract_data(all_data)
    print("extract complete")

    preprocess_data(all_data)
    print("preprocess complete")

    process_data(all_data)
    print("process complete")

    render_data(all_data)
    print("Render complete")