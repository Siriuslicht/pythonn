import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class Handler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.src_path.endswith("main.py"):
            os.system("cls")  # PowerShell clear
            os.system("python main.py")

if __name__ == "__main__":
    observer = Observer()
    observer.schedule(Handler(), ".", recursive=False)
    observer.start()
    print("Watching main.py... Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
 