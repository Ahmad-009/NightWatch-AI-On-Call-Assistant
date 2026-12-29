from langchain_core.tools import tool
# from file_names import get_files_names
from pathlib import Path

def get_logs():

    '''
    Issue Logs
    '''

    return '''2026-12-16T15:40:01.112Z [INFO]  [api-gateway] Incoming POST /api/v1/orders (trace_id=req-9981a)
2026-12-16T15:40:01.245Z [INFO]  [order-service] Validating cart items for user_id=48291 (trace_id=req-9981a)
2026-12-16T15:40:02.890Z [WARN]  [order-service] HikariPool-1 - Connection is not available, request timed out after 1500ms. Active=50, Idle=0, Waiting=34
2026-12-16T15:40:04.401Z [ERROR] [order-service] org.postgresql.util.PSQLException: FATAL: remaining connection slots are reserved for non-replication superuser connections (trace_id=req-9981a)
2026-12-16T15:40:04.405Z [ERROR] [api-gateway] Upstream 503 Service Unavailable from order-service (latency=3293ms, trace_id=req-9981a)
2026-12-16T15:40:05.012Z [ALERT] [monitoring-agent] Alert triggered: HighErrorRate on order-service (5xx > 15% over 2m)
'''

path = Path("/home/ahmad/NightWatch/docker-microservices-stack")
@tool
def get_files_names()-> list:
    '''
    This tool returns the address of all the files and folders inside address it has been given. It is assumed that these files and folders makeup the software or app codebase you are attached to
    '''
    paths_list = []
    for i in path.rglob("*"):
        paths_list.append(i)
    return paths_list
