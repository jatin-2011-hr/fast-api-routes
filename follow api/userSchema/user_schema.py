from pydantic import BaseModel

class FollowRequest(BaseModel):
    follower_id: int
    followee_id: int
