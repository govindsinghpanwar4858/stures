import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-123'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///results.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False