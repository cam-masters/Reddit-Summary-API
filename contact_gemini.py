import os
import google.generativeai as genai
from models import RedditDiscussion


def get_gemini_model():
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    return genai.GenerativeModel('gemini-1.5-flash')


async def summarize_discussions(comment_data: list[RedditDiscussion]) -> str:
    """
    Function to summarize reddit discussions using the Gemini API.
    """
    model = get_gemini_model()

    main_prompt = """You are a text summary tool specialising in reddit submissions, 
    you will recieve a list of the following, a Main Title, the name of the author and 
    the user given score which represents how engaging the post is. For each submission
    you will also recieve a list of the comments which have an author and a respective score.
    You will summarise the following and provide the top 5 authors and comments that are noteworthy. : """

    response = await model.generate_content_async(main_prompt + " ".join([discussion.model_dump_json() for discussion in comment_data]))
    return response.text
