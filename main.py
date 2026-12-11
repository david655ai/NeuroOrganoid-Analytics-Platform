from neuroorganoid.project_info import get_project_info
print("================================")
print(get_project_info()["name"])
print("================================")
print("Version:",get_project_info()["version"])
print("Domain:",get_project_info()["domain"])
print("Main Task:",get_project_info()["main_task"])
print("================================")

