from pymongo import MongoClient
import os
mongodb_uri = os.getenv("MONGODB_URI")
conn=MongoClient(mongodb_uri)