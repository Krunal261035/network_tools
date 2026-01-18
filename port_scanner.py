import socket,argparse,threading

paraser = argparse.ArgumentParser(description="Wlecom to the tools like nmap")
paraser.add_argument("-t",required=True,)
paraser.add_argument("-T")
args = paraser.parse_args()
# print(args.t)

def scan(port):
    try:

        s = socket.socket()
        s.settimeout(0.5)
        result = s.connect_ex((args.t,port))
        if result == 0:
            print(f"+ port open {port}")
        s.close()
    except Exception as e:
        print(e)

threat = []

for port in range(0,1024):
    t = threading.Thread(target=scan,args=(port,))
    t.start()
    threat.append(t)

for t in threat:
    t.join()
