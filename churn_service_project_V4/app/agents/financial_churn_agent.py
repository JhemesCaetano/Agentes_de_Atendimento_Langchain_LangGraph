from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate
from app.config import OPENAI_API_KEY
from app.tools.offers_tools import get_retention_offers_tool, _get_retention_offers_logic
from app.tools.context_tools import (
    update_negotiation_state_tool, _update_negotiation_state_logic,
    transfer_to_human_tool, _transfer_to_human_logic,
    reset_context_tool, _reset_context_logic
)
from app.memory import get_memory_for_session
from app.common import load_prompt

def build_financial_churn_agent(session_id: str):
    """
    Constrói o agente de retenção financeira.
    """
    prompt_str = load_prompt("app/prompts/fin_churn_agent.md")
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", prompt_str),
        ("placeholder", "{chat_history}"),
        ("user", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    # Associa a lógica interna de cada ferramenta à sua definição
    get_retention_offers_tool.func = lambda: _get_retention_offers_logic(session_id=session_id)
    update_negotiation_state_tool.func = lambda state: _update_negotiation_state_logic(state=state, session_id=session_id)
    transfer_to_human_tool.func = lambda: _transfer_to_human_logic(session_id=session_id)
    reset_context_tool.func = lambda: _reset_context_logic(session_id=session_id)
    
    tools = [
        get_retention_offers_tool,
        update_negotiation_state_tool,
        transfer_to_human_tool,
        reset_context_tool
    ]

    llm = ChatOpenAI(model="gpt-4o", temperature=0, openai_api_key=OPENAI_API_KEY)
    agent = create_openai_tools_agent(llm, tools, prompt)
    memory = get_memory_for_session(f"{session_id}:financial_churn")

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        memory=memory,
        handle_parsing_errors=True,
        max_iterations=10
    )