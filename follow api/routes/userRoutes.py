from fastapi import APIRouter
from controller.user import follow_user,get_followers_of,get_following_of
from userSchema.user_schema import FollowRequest

router = APIRouter()



@router.post("/follow")
def follow(follow:FollowRequest):
    return follow_user(follow)

@router.get("/follower/{name}")
def get_follower(name: str):
    follower = get_followers_of(name)
    return follower


@router.get("/following/{name}")
def get_following(name: str):
    following = get_following_of(name)
    return following