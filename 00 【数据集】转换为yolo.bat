@echo off
CHCP 65001

cd datasets
..\env\Scripts\python.exe json2yolo.py
pause