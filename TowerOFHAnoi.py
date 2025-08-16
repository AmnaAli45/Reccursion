def towerOfHanoi(n,src,helper,dest):
    if n == 1:
        print(f"taransfer disk {n} from {src} to {dest}")
        return
    towerOfHanoi(n-1,src,dest,helper)
    print(f"taransfer disk {n} from {src} to {dest}")
    towerOfHanoi(n-1,helper,src,dest)

n=5
towerOfHanoi(n,"S","H","D")