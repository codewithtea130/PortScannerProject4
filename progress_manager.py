from rich.progress import Progress


class ProgressManager:
    def __init__(self,total_ports):

        self.progress = Progress()
        self.total_ports = total_ports

        self.task = self.progress.add_task("[cyan]Scanning ports...", total=self.total_ports)

        self.progress.start()

    def update(self):
        self.progress.update(self.task, advance=1)

    def finish(self):
        self.progress.stop()