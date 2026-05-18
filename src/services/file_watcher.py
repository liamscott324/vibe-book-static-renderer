import time
from pathlib import Path
import logging

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileCreatedEvent, FileModifiedEvent

logger = logging.getLogger("brightlearn")


class JSONFileHandler(FileSystemEventHandler):
    
    def __init__(self, process_callback):
        super().__init__()
        self.process_callback = process_callback
        self.processing = set()
    
    def on_created(self, event):
        if isinstance(event, FileCreatedEvent) and not event.is_directory:
            self._handle_file(Path(event.src_path))
    
    def on_modified(self, event):
        if isinstance(event, FileModifiedEvent) and not event.is_directory:
            self._handle_file(Path(event.src_path))
    
    def _handle_file(self, file_path: Path):
        if file_path.suffix != ".json":
            return
        
        if file_path in self.processing:
            return
        
        logger.info(f"Detected new file: {file_path.name}")
        
        if not self._wait_for_file_ready(file_path):
            logger.warning(f"File not ready after timeout: {file_path.name}")
            return
        
        self.processing.add(file_path)
        
        try:
            self.process_callback(file_path)
        finally:
            self.processing.discard(file_path)
    
    def _wait_for_file_ready(self, file_path: Path, timeout: int = 30) -> bool:
        start_time = time.time()
        last_size = -1
        
        while time.time() - start_time < timeout:
            try:
                if not file_path.exists():
                    time.sleep(0.5)
                    continue
                
                current_size = file_path.stat().st_size
                
                if current_size == last_size and current_size > 0:
                    with file_path.open('rb') as f:
                        pass
                    logger.debug(f"File ready: {file_path.name}")
                    return True
                
                last_size = current_size
                time.sleep(1)
                
            except (PermissionError, IOError):
                time.sleep(1)
            except Exception as e:
                logger.error(f"Error checking file readiness: {e}")
                return False
        
        return False


class FileWatcher:
    
    def __init__(self, watch_dir: Path, process_callback):
        self.watch_dir = watch_dir
        self.process_callback = process_callback
        self.observer = None
    
    def start(self):
        logger.info(f"Starting file watcher on: {self.watch_dir}")
        logger.info("Drop JSON files into batch-process/ to process them automatically")
        logger.info("Press Ctrl+C to stop")
        
        event_handler = JSONFileHandler(self.process_callback)
        self.observer = Observer()
        self.observer.schedule(event_handler, str(self.watch_dir), recursive=False)
        self.observer.start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("Stopping file watcher...")
            self.stop()
    
    def stop(self):
        if self.observer:
            self.observer.stop()
            self.observer.join()
            logger.info("File watcher stopped")
