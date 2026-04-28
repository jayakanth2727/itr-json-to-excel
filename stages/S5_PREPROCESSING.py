
def preprocess_data(all_data):
    rows = all_data.get("result_rows")

    cleaned=[]

    for row in rows:
        Describtion=row[0]
        code=row[1]
        value=row[2]

        while isinstance(value, dict):
            value = list(value.values())[0] if value else 0

        if value is None:
            value=0    

        value = int(value)

        cleaned.append([Describtion, code,value])
    all_data["cleaned"] = cleaned
    all_data["status"] = "process"
    return all_data