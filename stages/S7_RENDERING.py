import pandas as pd 

def render_data(all_data):
   rows = all_data.get("rows")

   df=pd.DataFrame(rows, columns=["Describtion","code","value"])

   Writer = pd.ExcelWriter("Final_ITR_Report.xlsx", engine="xlsxwriter")
   df.to_excel(Writer, index=False, sheet_name ="Report")

   workbook = Writer.book
   worksheet = Writer.sheets["Report"]

   header_format = workbook.add_format({"bold": True, "bg_color" : "pink","color":"black","top":1,"left":1,"right":1,"bottom":1,"border_color":"black"})

   data_format = workbook.add_format({'top': 1,"bottom":1,"left":1,"right":1,"border_color":"black","color":"black","bg_color":"#E6D6F5"})

   for col_num, value in enumerate(df.columns):
       worksheet.write(0, col_num, value, header_format)

   for row_num, row in enumerate(rows, start=1):
    for col_num, cell in enumerate(row):
        worksheet.write(row_num, col_num, cell, data_format)    

   Writer.close()    

   all_data["status"] = "Completed"