from tools import github_api

data = github_api()

print(

    data["current_user_url"]

)

print()

print(

    data["repository_url"]

)