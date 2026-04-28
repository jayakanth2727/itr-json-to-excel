
def validate_data(all_data):
   file_path = all_data.get("file_path")

   if file_path.endswith('.json'):
       all_data["status"] = "Verify" 
       
   else:
       all_data["status"] = "Invalid file"       
       
   return all_data

   