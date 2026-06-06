servers = [
    "SERVER 1",
    "SERVER 2",
    "SERVER 3"
]

counter = 0

print("\nPENGUJIAN ROUND ROBIN\n")

for i in range(15):

    server = servers[
        counter % len(servers)
    ]

    counter += 1

    print(
        f"Request {i+1} --> {server}"
    )