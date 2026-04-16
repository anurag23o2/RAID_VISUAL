def split_blocks(data, size):
    return [list(data[i:i+size]) for i in range(0, len(data), size)]

def calculate_parity(block):
    parity = 0
    for ch in block:
        parity ^= ord(ch)
    return chr(parity)