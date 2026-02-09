import subprocess

subprocess.run(
    "npm exec nodemon -- --watch main.py --exec python main.py",
    shell=True
)
