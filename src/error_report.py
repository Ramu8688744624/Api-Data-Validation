from openpyxl import Workbook
import os

"""
    Generate Excel report for invalid records
    Args:
        error_records (list): list of error dictionaries
    """

def generate_error_report(error_records):
     
    if not error_records:
        print('No error records found, error report not generated')
        return
    
    os.makedirs('output',exist_ok=True)
    
    
    
    
    wb=Workbook()
    sheet = wb.active
    sheet.title = "Errors"
    
    sheet.append(["Post_id","Reason"])
    for error in error_records:
        sheet.append ([
            error.get("post_id"),
            error.get("reason")
            ])
    
    file_path = "output/errors.xlsx"
    wb.save(file_path)
    print(f"Error report generated at {file_path}")
            
            
        
    