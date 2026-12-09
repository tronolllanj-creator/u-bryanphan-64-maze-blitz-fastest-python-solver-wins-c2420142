import os  # stdlib only
import sys

def solve(data: bytes) -> str:
    tokens = data.split()
    if not tokens:
        return ""
    
    it = iter(tokens)
    T = int(next(it))
    out = []
    
    for _ in range(T):
        R = int(next(it))
        C = int(next(it))
        W = C + 2
        
        # Flat grid padded with walls ('#')
        grid = bytearray(b'#' * (W * (R + 2)))
        s = 0
        e = 0
        
        for r in range(1, R + 1):
            row_bytes = next(it)
            row_start = r * W + 1
            grid[row_start : row_start + C] = row_bytes
            # Find 'S'
            idx = row_bytes.find(b'S')
            if idx != -1:
                s = row_start + idx
            # Find 'E'
            idx = row_bytes.find(b'E')
            if idx != -1:
                e = row_start + idx
        
        if s == e:
            out.append("0")
            continue
            
        dist = [0] * len(grid)
        dist[s] = 1
        dist[e] = -1
        
        fs = [s]
        fe = [e]
        ds = 0
        de = 0
        
        ans = -1
        while fs and fe:
            # Expand the smaller frontier for efficiency
            if len(fs) <= len(fe):
                ds += 1
                ns_val = ds + 1
                next_fs = []
                for p in fs:
                    # Check neighbour p - 1
                    q = p - 1
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:  # ord('#') == 35
                            dist[q] = ns_val
                            next_fs.append(q)
                    elif d_q < 0:
                        # Meeting from opposite side: formula ds - dist[q] - 1
                        ans = ds - d_q - 1
                        break
                    
                    # Check neighbour p + 1
                    q = p + 1
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ns_val
                            next_fs.append(q)
                    elif d_q < 0:
                        ans = ds - d_q - 1
                        break
                    
                    # Check neighbour p - W
                    q = p - W
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ns_val
                            next_fs.append(q)
                    elif d_q < 0:
                        ans = ds - d_q - 1
                        break
                    
                    # Check neighbour p + W
                    q = p + W
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ns_val
                            next_fs.append(q)
                    elif d_q < 0:
                        ans = ds - d_q - 1
                        break
                if ans != -1:
                    break
                fs = next_fs
            else:
                de += 1
                ne_val = -(de + 1)
                next_fe = []
                for p in fe:
                    # Check neighbour p - 1
                    q = p - 1
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ne_val
                            next_fe.append(q)
                    elif d_q > 0:
                        # Meeting from opposite side: formula dist[q] + de - 1
                        ans = d_q + de - 1
                        break
                    
                    # Check neighbour p + 1
                    q = p + 1
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ne_val
                            next_fe.append(q)
                    elif d_q > 0:
                        ans = d_q + de - 1
                        break
                    
                    # Check neighbour p - W
                    q = p - W
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ne_val
                            next_fe.append(q)
                    elif d_q > 0:
                        ans = d_q + de - 1
                        break
                    
                    # Check neighbour p + W
                    q = p + W
                    d_q = dist[q]
                    if d_q == 0:
                        if grid[q] != 35:
                            dist[q] = ne_val
                            next_fe.append(q)
                    elif d_q > 0:
                        ans = d_q + de - 1
                        break
                if ans != -1:
                    break
                fe = next_fe
        
        out.append(str(ans))
        
    return '\n'.join(out) + '\n'

def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    in_file = None
    if os.path.exists(input_dir):
        for name in os.listdir(input_dir):
            if name.endswith('.in'):
                in_file = os.path.join(input_dir, name)
                break
                
    if in_file:
        with open(in_file, 'rb') as f:
            data = f.read()
        result = solve(data)
        os.makedirs(output_dir, exist_ok=True)
        out_name = os.path.basename(in_file)[:-3] + '.out'
        with open(os.path.join(output_dir, out_name), 'w') as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        result = solve(data)
        sys.stdout.write(result)

if __name__ == '__main__':
    main()
