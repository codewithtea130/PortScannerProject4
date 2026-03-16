import sys
import threading
from queue import Queue
from progress_manager import ProgressManager
from port_worker import scan_port


class PortScanner:
    def __init__(self,target,ports,thread_count = 500):
        self.target = target
        self.ports = ports
        self.thread_count = thread_count
        self.open_ports = []
        self.port_queue = Queue()
        self.lock = threading.Lock()
        self.progress_manager = ProgressManager(len(self.ports))

    def fil_port_queue(self):
        for port in self.ports:
            self.port_queue.put(port)

    def worker(self):
        while not self.port_queue.empty():
            port = self.port_queue.get()
            
            open_port = scan_port(self.target, port)

            if open_port:
                with self.lock:
                    self.open_ports.append(port)
                
            self.progress_manager.update()
            self.port_queue.task_done()

    def return_open_ports(self):
        self.fil_port_queue()

        threads = []

        for _ in range(self.thread_count):
            thread = threading.Thread(target=self.worker)
            thread.daemon = True
            thread.start()
            threads.append(thread)

        self.port_queue.join()

        self.progress_manager.finish()

        return sorted(self.open_ports)