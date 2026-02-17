from dotenv import load_dotenv
import os

load_dotenv()

DATABASEURL = os.getenv("DATABASEURL")
