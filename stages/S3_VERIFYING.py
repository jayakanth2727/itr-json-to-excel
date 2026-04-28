
def verify_data(all_data):
    data = all_data.get("json_data")

    if "ITR" not in data:
        all_data["status"] = "Failed"
        return all_data

    if "ITR1" not in data["ITR"]:
        all_data["status"] = "Failed"   
        return all_data 
    
    all_data["status"] = "Extract"  
    return all_data    