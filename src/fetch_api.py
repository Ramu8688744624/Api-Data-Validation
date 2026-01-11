import requests

"""
    Fetch posts data from API
    Returns:
        list -> list of posts if success
        None -> if API fails
    """

def fetch_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    
     
    
    try:
        response = requests.get(url,timeout = 10)
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"API failed with status code: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"API request error: {response.status_code}")
        return None
    
    
    



         