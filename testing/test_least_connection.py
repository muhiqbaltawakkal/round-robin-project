connections = {

    "SERVER 1": 5,
    "SERVER 2": 1,
    "SERVER 3": 3
}

print("\nPENGUJIAN LEAST CONNECTION\n")

for i in range(10):

    server = min(
        connections,
        key=connections.get
    )

    connections[server] += 1

    print(
        f"Request {i+1} --> {server}"
    )

print("\nHASIL AKHIR\n")

for server, total in connections.items():

    print(
        f"{server}: {total}"
    )