"""Run the complete project. Usage: python run_all.py"""
import subprocess
import sys
from pathlib import Path


def main():
    base=Path(__file__).resolve().parent
    for question in (1,2,3):
        print(f'\nRUNNING QUESTION {question}\n'+('='*72),flush=True)
        subprocess.run([sys.executable,str(base/f'question{question}_analysis.py')],check=True)
    print('\nAll three analyses completed. Open the results folder to view the outputs.',flush=True)


if __name__=='__main__':main()
