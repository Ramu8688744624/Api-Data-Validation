from openpyxl import Workbook
import os


"""
    Generate summary report with post count per user
    Args:
        valid_posts (list): list of validated post records
    """


def generate_summary_report(valid_posts):
     
    if not valid_posts:
        print('No Valid data to generate posts')
        return
    
    os.makedirs('output',exist_ok=True)
    
    user_posts_count = {}
    
    for post in valid_posts:
        user_id = post.get("userId")
        
        if user_id in user_posts_count:
            user_posts_count[user_id] += 1
        else:
            user_posts_count[user_id] = 1
    wb=Workbook()
    sheet = wb.active
    sheet.title = "Summary"
    
    sheet.append(["user_id","Count"])
    for user_id,count in user_posts_count.items():
        sheet.append([user_id,count])
    
    file_path = "output/summary.xlsx"
    wb.save(file_path)
    print(f"Summary report generated at {file_path}")
            
            
        
    