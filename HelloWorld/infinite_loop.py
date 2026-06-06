while True:
    command = input(">")
    print("ECHO", command)
    if command.lower() == "quite":
        break
