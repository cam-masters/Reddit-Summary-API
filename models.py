from pydantic import BaseModel

class RedditComment(BaseModel):
    user: str = ""
    comment: str = ""
    upvotes: int = 0

    
class RedditDiscussion(BaseModel):
    user: str = ""
    title: str = ""
    upvotes: int = 0
    comments: list[RedditComment] = []
