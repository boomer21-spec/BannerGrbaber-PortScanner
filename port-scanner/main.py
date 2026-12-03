import argparse
import sys
import scanner
import utils
   

def parse_ports(text):
    #Turn strings of port into sorted list of port numbers
    ports = []
    for chunk in text.split(","):
        chunk = chunk.strip()
        if not chunk:
            continue 
        print(f"Parsing object: {chunk}")
        port = int(chunk)
        if not 1 <= port <= 65535:
            raise ValueError(f"Port {port} is out of range,Range must be in between 1 to 65535.")
        ports.append(port)
    if not ports:
        raise ValueError("No ports given")
    return sorted(set(ports))


def main():
    parser = argparse.ArgumentParser(description = "scan TCP ports on host")  
    parser.add_argument("--host",required = True,help = "host to scan,for example 127.0.0.1")  
    parser.add_argument("--ports",default = "21,22,25,53,80,110,143,443,445,3306,3389",help = "Comma separated port list")
    parser.add_argument("--timeout",type = float, default = 1.0,help = "seconds to wait per port")
    args = parser.parse_args()

    try:
        ports = parse_ports(args.ports)
    except ValueError as exc:
        print(f"Bad --ports value: {exc}")  
        sys.exit(2)

    watch = utils.Stopwatch()
    watch.begin()
    results = scanner.scan_ports(args.host, ports, args.timeout)
    watch.stop()

    open_count = sum(1 for _, status in results if status == "open")
    print("   Port  Status        Service")
    for port, status in results:
       print(f"{port:>6}  {status:<12}  {utils.service_name(port)}")
    print(f"{open_count} of {len(results)} ports are open "f"(scan took {watch.elapsed:.1f} seconds)")
    
    print(f"Scanning {args.host} on {len(ports)} ports...")    
    results = scanner.scan_ports(args.host,ports,args.timeout)
    for port,status in results:
        print(f"Port {port}: {status}")  

    open_count = sum(1 for _ , status in results if status == "open")  
    sys.exit(0 if open_count > 0 else 1)  

 

if __name__ == "__main__":
    main()    