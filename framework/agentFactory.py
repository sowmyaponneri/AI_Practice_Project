#initiate agents
from autogen_agentchat.agents import AssistantAgent

from framework.mcp_config import McpConfig


class AgentFactory:
    #constructor
    def __init__(self,model_client):
        #to make model_client variable from constructor as public to access across all
        # the methods we need to assign that variable with self keyword
        self.model_client=model_client
        self.mcp_config=McpConfig()

    def create_database_agent(self,system_message):
        database_agent = AssistantAgent(name="DatabaseAgent", model_client=self.model_client,
                                     workbench=self.mcp_config.get_mysql_workbench(),
                                     system_message=system_message)
        return database_agent

    def create_api_agent(self,system_message):
        api_agent = AssistantAgent(name="APIAgent", model_client=self.model_client,
                                   workbench=[self.mcp_config.get_rest_api_workbench(),self.mcp_config.get_filesystem_workbench()],
                                   system_message=system_message)
        return api_agent

    def create_excel_agent(self,system_message):
        excel_agent = AssistantAgent(name="ExcelAgent",model_client=self.model_client,
                                   workbench=self.mcp_config.get_excel_workbench(),
                                     system_message=system_message)
        return excel_agent