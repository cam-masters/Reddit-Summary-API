from dotenv import load_dotenv
from fastapi import FastAPI, APIRouter
from contact_reddit import reddit_connection, get_discussions
from contact_gemini import summarize_discussions
from caching import get_cached_data, set_cached_data
    
load_dotenv()

app = FastAPI()
router = APIRouter()


@router.get("/{thread_name}/summarize")
async def summarize_thread(thread_name: str):
    if cached_data:= get_cached_data(f"thread:{thread_name}"):
        return cached_data

    with reddit_connection() as reddit:
        submissions = get_discussions(reddit, thread_name)

    response_text = await summarize_discussions(submissions)
    set_cached_data(f"thread:{thread_name}", response_text)
    return response_text

app.include_router(router)
