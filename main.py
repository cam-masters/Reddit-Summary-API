import os
from dotenv import load_dotenv
import praw
from praw.models import Submission, Comment
import google.generativeai as genai

load_dotenv()

def bot_login():
    return praw.Reddit(username = os.getenv("USERNAME"),
                password = os.getenv("PASSWORD"),
                client_id = os.getenv("CLIENT_ID"),
                client_secret = os.getenv("CLIENT_SECRET"),
                user_agent = "Cam's Reddit Bot")

def run_bot(r: praw.Reddit):
    submissions = []
    submission: Submission
    for submission in r.subreddit('UKPersonalFinance').hot(limit=10):
        submission_dict = {
            'User': submission.author,
            'Main Title': submission.title,
            'upvotes': submission.score
            }
        comments_list = []

        comment: Comment
        for comment in submission.comments.list():
            if hasattr(comment, 'author') and hasattr(comment, 'body') and hasattr(comment, 'score'):
                comment_dict = {
                    'User': comment.author,
                    'Comment': comment.body,
                    'score': comment.score
                    }
                comments_list.append(comment_dict)
        submission_dict['Comments'] = comments_list
        submissions.append(submission_dict)

    return submissions

def call_gemini_api(comment_data:list):
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

    model = genai.GenerativeModel('gemini-1.5-flash')

    main_prompt = """You are a text summary tool specialising in reddit submissions, 
    you will recieve a list of the following, a Main Title, the name of the author and 
    the user given score which represents how engaging the post is. For each submission
    you will also recieve a list of the comments which have an author and a respective score.
    You will summarise the following and provide the top 5 authors and comments that are noteworthy. : """

    response = model.generate_content(main_prompt + str(comment_data))
    print(response.text)



r = bot_login()
comment_data = run_bot(r)
call_gemini_api(comment_data)
