import json 
# from pymongo import MongoClient


def collect_data(all_data):
    # client = MongoClient("mongodb://localhost:27017")
    # db = client["itr_database"]
    # collection = db["itr_collection"]
    # data = collection.find_one()
    file_path = input("Enter the file path:")
    all_data["file_path"] = file_path

    with open(file_path) as f:
        data=json.load(f)

    all_data["json_data"] = data    

    all_data["status"] = "Validate"

    return all_data