import os
import praw
from praw.models import Submission, Comment
from config import DEFAULT_THREADS
from models import RedditDiscussion, RedditComment


def reddit_connection():
    return praw.Reddit(
        username = os.getenv("USERNAME"),
        password = os.getenv("PASSWORD"),
        client_id = os.getenv("CLIENT_ID"),
        client_secret = os.getenv("CLIENT_SECRET"),
        user_agent = "Cam's Reddit Bot"
        )


def get_discussions(r_client: praw.Reddit, thread_name: str) -> list[RedditDiscussion]:
    discussions = []
    for submission in r_client.subreddit(thread_name).hot(limit=DEFAULT_THREADS):
        discussion = RedditDiscussion(
            user=submission.author.name if submission.author else "Unknown",
            title=submission.title,
            upvotes=submission.score,
        )
        for comment in submission.comments.list():
            if hasattr(comment, 'author') and hasattr(comment, 'body') and hasattr(comment, 'score'):
                discussion.comments.append(RedditComment(
                    user=comment.author.name if comment.author else "Unknown",
                    comment=comment.body,
                    upvotes=comment.score
                ))
        discussions.append(discussion)

    return discussions
