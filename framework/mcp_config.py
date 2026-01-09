import os

from autogen_ext.tools.mcp import StdioServerParams, McpWorkbench

os.environ["MYSQL_HOST"] = ""
os.environ["MYSQL_PORT"] = ""
os.environ["MYSQL_USER"] = ""
os.environ["MYSQL_PASSWORD"] = ""
os.environ["MYSQL_DATABASE"] = ""

os.environ["REST_BASE_URL"] = ""
os.environ["HEADER_Accept"] = ""

os.environ["EXCEL_MCP_PAGING_CELLS_LIMIT"] = ""

class McpConfig:

    @staticmethod
    def get_mysql_workbench():
        mysql_server_params = StdioServerParams(
            command="",
            args= [
            "--directory",
            "",
            "run",
            "mysql_mcp_server" ])
        return McpWorkbench(server_params=mysql_server_params)
    @staticmethod
    def get_rest_api_workbench():
        rest_api_server_params = StdioServerParams(
            command = "node",
            args = [
            ""
        ])
        return McpWorkbench(server_params=rest_api_server_params)
    @staticmethod
    def get_excel_workbench():
        excel_server_params = StdioServerParams(
            command= "cmd",
            args= ["/c", "npx", "--yes", "@negokaz/excel-mcp-server"],
            read_timeout_seconds=60)
        return McpWorkbench(server_params=excel_server_params)
    @staticmethod
    def get_filesystem_workbench():
        filesystem_server_params = StdioServerParams(
            command= "npx",
            args= [
            "-y",
            "@modelcontextprotocol/server-filesystem",
            ""
        ],
            read_timeout_seconds=60)
        return McpWorkbench(server_params=filesystem_server_params)



