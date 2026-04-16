def distribute(data, num_disks=3):
    return [list(data) for _ in range(num_disks)]