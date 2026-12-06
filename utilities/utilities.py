import os

# ANSI escape code for grey text
START_SEQUENCE="\033[90m"

# ANSI escape code to reset text color
END_SEQUENCE="\033[0m"
def log(text):
    if os.getenv("DEBUG") == "TRUE":
        print(f" {START_SEQUENCE}{text}{END_SEQUENCE}")