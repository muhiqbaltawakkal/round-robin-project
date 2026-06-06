class RoundRobin:
    
    def __init__(self):

        self.servers = [
            "SERVER 1",
            "SERVER 2",
            "SERVER 3"
        ]

        self.current = 0

    def get_server(self):

        server = self.servers[
            self.current % len(self.servers)
        ]

        self.current += 1

        return server