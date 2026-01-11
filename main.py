from src.fetch_api import fetch_posts
from src.save_excel import save_posts_to_excel
from src.validate_data import validate_posts
from src.summary_report import generate_summary_report
from src.error_report import generate_error_report

def main():
    posts = fetch_posts()
    save_posts_to_excel(posts)

    valid_posts, errors = validate_posts(posts)

    generate_summary_report(valid_posts)
    generate_error_report(errors)

if __name__ == "__main__":
    main()
