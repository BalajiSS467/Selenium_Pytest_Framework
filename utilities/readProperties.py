import configparser
import os
config = configparser.RawConfigParser()
project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
config.read(project_dir+"\\configuration\\config.ini")

class ReadConfig:

    @staticmethod
    def getApplicationURL():
        url = config.get('commonInfo','baseURL')
        return url

    @staticmethod
    def getUsername():
        username = config.get('commonInfo','username')
        return username

    @staticmethod
    def getPassword():
        password = config.get('commonInfo','password')
        return password

    @staticmethod
    def getProjectDir():
        return project_dir