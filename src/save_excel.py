from openpyxl import Workbook
import os
def save_posts_to_excel(posts):
    if not posts:
        print("No Data to Save return")
    
    os.makedirs('output',exist_ok=True)
    
    wb = Workbook()
    sheet = wb.active
    sheet.title="posts"
    
     # Header row
    sheet.append(["id","title","userId"])
    
    for post in posts:
        sheet.append([
            post.get("id"),
            post.get("title"),
            post.get("userId")
            ])
    file_path = "output/posts.xlsx"
    wb.save(file_path)
    print(f"Raw data saved to {file_path}")
    