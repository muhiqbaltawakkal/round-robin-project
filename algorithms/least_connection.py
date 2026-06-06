class LeastConnection:
    
    def __init__(self):

        self.connections = {

            "SERVER 1": 0,
            "SERVER 2": 0,
            "SERVER 3": 0
        }

    def get_server(self):

        server = min(
            self.connections,
            key=self.connections.get
        )

        self.connections[server] += 1

        return server

    def get_connections(self):

        return self.connections