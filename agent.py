from langchain_core.language_models import BaseChatModel
from langchain.chat_models import init_chat_model
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.graph.message import add_messages
from typing import Annotated, Literal, TypedDict
from langchain_core.language_models import BaseLanguageModel
from langfuse import Langfuse
import os
# from pprint import pprint
# from datetime import datetime

from constants import (
    BASE_PROMPT_GAIA_BENCHMARK, # base system prompt
    # DATE_FORMAT, TODAY, # formatters
    AGENT_TOOLS, # tools
    LANGFUSE_API_KEY, LANGFUSE_PUBLIC_KEY, # tracing keys
    DEBUG_AGENT_IN_CHAIN
)

class State(TypedDict): 
    # Messages have the type "list". 
    # The 'add_messages' function # in the annotation defines how this state key should be updated 
    # # (in this case, it appends messages to the list, rather than overwriting them)
    messages: Annotated[list, add_messages]

# TODO: fix since i cannot trace it, but for the moment we're using langsmith
langfuse = Langfuse(
  secret_key=LANGFUSE_API_KEY,
  public_key=LANGFUSE_PUBLIC_KEY,
  host="https://localhost:8000"
)

class AgentGraph:

    def __init__(self, model_string: str = "gpt-4.1", tools : list = AGENT_TOOLS, **kwargs):
        self._tools = tools
        tool_node = ToolNode(self._tools)
        self._model = init_chat_model(model_string).bind_tools(self._tools)
        # Define a new graph
        workflow = StateGraph(State)
        workflow.add_node("agent", self.call_model)
        workflow.add_node("tools", tool_node)
        workflow.add_edge(START, "agent")
        workflow.add_conditional_edges("agent", tools_condition)
        workflow.add_edge("tools", 'agent')
        self.app = workflow.compile()

    @property
    def tools(self):
        return self._tools
    
    @property
    def model(self) -> BaseLanguageModel:
        return self._model

    def call_model(self, state: State):
        messages = state['messages']
        response = self._model.invoke(messages) 
        # We return a list, because this will get added to the existing list
        return {"messages": [response]}
    
    def __call__(self, query : str):# calling the graph of the agent
        # messages = [{"role": "user", "content": query}]
        state = {
            "messages": [
                {"role": "system", "content": BASE_PROMPT_GAIA_BENCHMARK},
                {"role": "user", "content": query},
            ]
        }
        agent_responses = [agent_responses for agent_responses in self.execution(state)]
        return agent_responses[-1]['messages'][-1].content


    # ({"messages": messages})

    def execution(self, state : dict | None):
        for event in self.app.stream(
                state, 
                stream_mode="values", 
                debug=DEBUG_AGENT_IN_CHAIN
            ):
                # event["messages"][-1].pretty_print()
                yield event

def add_state_message(prompt, role : Literal["user", "assistant"] = "user"):
    st.session_state.state['messages'].append({"role": role, "content": prompt})

if __name__ == "__main__":
    import streamlit as st
    st.set_page_config(page_title="GAIA", page_icon=":robot_face:")
    agent = AgentGraph(model_string = "gpt-4.1", tools = AGENT_TOOLS)
    if not st.session_state.get('state'):
        st.session_state.state = {"messages": [{"role": "system", "content": BASE_PROMPT_GAIA_BENCHMARK}]}

    message = st.text_input(label="User Message")

    if message:
        add_state_message(message)
        for event in agent.execution(st.session_state.state):
            event["messages"][-1].pretty_print()
            st.write(event["messages"][-1].content)
