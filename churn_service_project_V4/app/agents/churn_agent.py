from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_core.prompts import ChatPromptTemplate
from app.config import OPENAI_API_KEY
from app.tools.customer_tools import identify_customer_tool, _identify_customer_logic
from app.tools.context_tools import set_churn_reason_tool, _set_churn_reason_logic
from app.memory import get_memory_for_session
from app.common import load_prompt


def build_churn_agent(session_id: str):
    """
    Constrói o agente de diagnóstico de churn.
    """
    prompt_str = load_prompt("app/prompts/churn_agent.md")

    prompt = ChatPromptTemplate.from_messages([
        ("system", prompt_str),
        ("placeholder", "{chat_history}"),
        ("user", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    # Associa a lógica interna à ferramenta que a IA vê
    identify_customer_tool.func = lambda cpf: _identify_customer_logic(cpf=cpf, session_id=session_id)
    # Associa a lógica da nova ferramenta
    set_churn_reason_tool.func = lambda reason: _set_churn_reason_logic(reason=reason, session_id=session_id)

    # Usa a nova ferramenta específica em vez da genérica
    tools = [identify_customer_tool, set_churn_reason_tool]

    llm = ChatOpenAI(model="gpt-4o", temperature=0, openai_api_key=OPENAI_API_KEY)
    agent = create_openai_tools_agent(llm, tools, prompt)
    memory = get_memory_for_session(f"{session_id}:churn")

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        memory=memory,
        handle_parsing_errors=True,
        max_iterations=10
    )
