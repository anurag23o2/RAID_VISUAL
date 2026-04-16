def distribute(data, num_disks=3):
    disks = [[] for _ in range(num_disks)]

    for i, ch in enumerate(data):
        disks[i % num_disks].append(ch)

    return disks