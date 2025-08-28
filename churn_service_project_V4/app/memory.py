from langchain_community.chat_message_histories import RedisChatMessageHistory
from langchain.memory import ConversationBufferWindowMemory
from app.config import REDIS_URL

def get_memory_for_session(session_id: str):
    message_history = RedisChatMessageHistory(
        url=REDIS_URL, session_id=session_id
    )
    return ConversationBufferWindowMemory(
        memory_key="chat_history",
        chat_memory=message_history,
        return_messages=True,
        k=15 
    )