"""
    Validate post data based on business rules
    Args:
        posts (list): raw API data
    Returns:
        tuple: (valid_posts, error_records)
    """


def validate_posts(posts):
    valid_posts=[]
    error_posts=[]
    
    for post in posts:
        post_id = post.get("id")
        title=post.get("title")
        user_id=post.get("userId")
        
        if not title or not title.strip():
            error_posts.append({
                "post_id" : post_id,
                "reason:":"Missing or Empty title"
            })
            continue
        if not isinstance(user_id,int) or user_id<=0:
            error_posts.append({
            "post_id":post_id,
            "reason: ":"Invalid userId"
            })
            continue
        valid_posts.append(post)
    return valid_posts,error_posts
            
        