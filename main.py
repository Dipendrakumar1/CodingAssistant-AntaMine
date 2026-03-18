# from retriever.project_scanner import scan_project

# files = scan_project(".")
# for file in files:
#     print(file)

# from retriever.vector_store import index_project, search_code

# # index project
# index_project(".")

# # search for code
# results = search_code("scan project files")

# print(results["metadatas"])

from retriever.vector_store import index_project
from agent.agent import ask_agent

# index project
index_project(".")

while True:

    prompt = input("\nAsk your coding agent: ")

    if prompt == "exit":
        break

    response = ask_agent(prompt)

    print("\nAgent Response:\n")
    print(response)