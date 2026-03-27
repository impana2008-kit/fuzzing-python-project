def login(username, password):
    if len(username) > 10:
        raise Exception("Username too long!")
    if username == "admin" and password == "1234":
        return "Login successful"
    return "Login failed"

def search(query):
    if len(query) > 15:
        raise Exception("Query too long!")
    if query == "":
        return "Empty search"
    return f"Results for '{query}'"