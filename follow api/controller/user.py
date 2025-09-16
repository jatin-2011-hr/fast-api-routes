from fastapi import HTTPException
from userSchema.user_schema import FollowRequest

users = [
    {"id": 1,"name":"jatin", "followers": []},
    {"id": 2,"name":"Amar", "followers": []}
]

def follow_user(data: FollowRequest):
    follower_id = data.follower_id
    followee_id = data.followee_id

    follower = None
    for user in users:
        if user["id"] == follower_id:
            follower = user
            break
    
    if follower is None:
        raise HTTPException(status_code=404, detail="Follower not found")
    else:
        followee = None
        for user in users:
            if user["id"] == followee_id:
                followee = user
                break

        if followee is None:
            raise HTTPException(status_code=404, detail="Followee not found")
        else:
            if follower_id == followee_id:
                raise HTTPException(status_code=400, detail="You can't follow yourself")
            else:
                if follower_id in followee["followers"]:
                    raise HTTPException(status_code=400, detail="Already following")
                else:
                    followee["followers"].append(follower_id)

                    return {
                        "message": f"User {follower_id} is now following user {followee_id}"
                    }



def get_followers_of(name: str):
    followee = None
    for user in users:
        if user["name"] == name:
            followee = user
            break

    if followee:
        follower_names = []
        for user in users:
            if user["id"] in followee["followers"]:
                follower_names.append(user["name"])
        return follower_names
    else:
        return None







def get_following_of(name: str):
    current_user = None
    for user in users:
        if user["name"] == name:
            current_user = user
            break

    if current_user:
        following_names = []
        for user in users:
            if current_user["id"] in user["followers"]:
                following_names.append(user["name"])
        return following_names
    else:
        return None