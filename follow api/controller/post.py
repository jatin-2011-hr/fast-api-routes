from fastapi import HTTPException
from controller.user import db

posts=[]

def post_data(data1):
    for user in db:
        if user["email"] == data1.email:
            new_post = {
                "id": data1.id,
                "title": data1.title,
                "description": data1.description,
                "posted_by": data1.email
            }
            posts.append(new_post)
            return {"msg": "Post created successfully", "post": new_post}
    raise HTTPException(status_code=401, detail="User not found")