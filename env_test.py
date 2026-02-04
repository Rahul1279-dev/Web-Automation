import os
from dotenv import load_dotenv, find_dotenv

print("Env file path:", find_dotenv())  # Debug

load_dotenv()

print("USERNAME:", os.getenv("USERNAME"))
print("PASSWORD:", os.getenv("PASSWORD"))

