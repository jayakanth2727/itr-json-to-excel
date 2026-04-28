
def process_data(all_data):
    rows= all_data.get("cleaned")

    code_map = {} 

    for row in rows:
        code = row[1]
        value = row[2]

        if value is not None and "=" not in code:
            code_map[code.strip().upper()] = value 
     

    for row in rows:
        code = row[1]        

        if "=" in code:
            left,right = code.split("=")
            formula = right.strip()



            temp_formula = formula

            for key in code_map:
                temp_formula = temp_formula.replace(key, str(code_map[key]))

            safe_dict = {
                "max": max,
                "min": min,
                "abs": abs,
                "round": round
            }

            try:
                result = eval(temp_formula, {"__builtins__": None}, safe_dict)
            except Exception as e:
                result = 0


            # tokens = formula.replace("+"," + ").replace("-"," - ").split()

            # result = 0
            # operator = "+"
            # for token in tokens:
            #     if token in["+","-"]:
            #         operator = token

            #     else:
            #         key = token.strip().upper()
            #         value = code_map.get(key,0)    

            #         if operator == "+":
            #             result = result + value

            #         else:
            #             result = result - value

            # if "-" in formula:

                # parts = formula.split("-")

                # result = code_map.get(parts[0].strip().upper(),0)

                # for part in parts[1:]:
                #     key = part.strip().upper()
                #     value = code_map.get(key,0)

                #     result -= value

                # a,b = formula.split("-")
                # result = code_map[a.strip()] - code_map[b.strip()]

            row[2]=result
            code_map[left.strip().upper()]= result
            # print("DEBUG:", temp_formula, "=", result)
            # print("code_map",code_map)
    all_data["rows"] = rows
    all_data["status"] = "Render"  
    return all_data 
  