def log_action(action):
    with open("app.log","a") as f:
        f.write(action + "\n")
