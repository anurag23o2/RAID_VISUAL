from .utils import split_blocks, calculate_parity

def distribute(data, num_disks=3):
    disks = [[] for _ in range(num_disks)]

    blocks = split_blocks(data, num_disks - 1)

    for block in blocks:
        parity = calculate_parity(block)

        for i in range(num_disks):
            if i < len(block):
                disks[i].append(block[i])
            else:
                disks[i].append(parity)

    return disks