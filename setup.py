from setuptools import setup , find_packages

with open("requirements.txt") as f:
    requirement=f.read().splitlines()

setup(

     name="Medical Chatbot",
     version="0.1",
     author="Dhivya",
     packages=find_packages(),
     install_requires=requirement
)