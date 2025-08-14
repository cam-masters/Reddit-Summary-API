from dotenv import load_dotenv
from fastapi import FastAPI, APIRouter
from contact_reddit import reddit_connection, get_discussions
from contact_gemini import summarize_discussions
    
load_dotenv()

app = FastAPI()
router = APIRouter()


@router.get("/{thread_name}/summarize")
async def summarize_thread(thread_name: str):

    with reddit_connection() as reddit:
        submissions = get_discussions(reddit, thread_name)

    return await summarize_discussions(submissions)

app.include_router(router)
