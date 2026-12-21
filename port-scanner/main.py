"""Command line interface for the port scanner tool."""

import argparse
import sys
import threading
import scanner
import utils
import logger as logger_setup
import report
import banner as banner_module

def show_progress(done, total):
           if done % 25 == 0 or done == total:
               print(f"  progress: {done}/{total} ports checked")

       

def main():
    """Parse command line arguments and run the scan."""
    parser = argparse.ArgumentParser(description = "scan TCP ports on host")  
    parser.add_argument("--host",required = True,help = "host to scan,for example 127.0.0.1")  
    parser.add_argument("--ports",default = "21,22,25,53,80,110,143,443,445,3306,3389",help = "Comma separated port list")
    parser.add_argument("--timeout",type = float, default = utils.DEFAULT_TIMEOUT,help = "seconds to wait per port")
    parser.add_argument("--verbose", action="store_true", help="show every check on the console")
    parser.add_argument("--max-workers",type = int,default=50,help = "parallel connections(1-200)")
    parser.add_argument("--json",action="store_true",help="save a JSON report in reports/")
    parser.add_argument("--csv",action="store_true",help="save a CSV report in reports/")
    parser.add_argument("--banners",action="store_true",help="grab and parse banners from open ports after the scan")
    parser.add_argument("--targets",default="None",help=" comma list: IPs,CIDR nets,dash ranges,hostnames ")
        
    
    args = parser.parse_args()
    log = logger_setup.setup_logging(verbose=args.verbose)
    
    if not 1 <=args.max_workers <=200:
        print("--max-workers must be between 1 and 200")
        sys.exit(2) 
    try:
        ports = utils.parse_ports(args.ports)
    except ValueError as exc:
        print(f"Bad --ports value: {exc}")  
        sys.exit(2)
        
    total_checks = len(ports)
    
    hosts = utils.expand_targets(args.targets) if args.targets else [args.host]
    total_checks = len(hosts) * len(ports)
    if total_checks > 1000:
        print(
            f"WARNING: this scan will attempt {total_checks} connections."
            "Large scan need authorization AND patience."
        )    

    print(f"Scanning {args.host} on {len(ports)} ports...")    
    watch = utils.Stopwatch()
    watch.begin()
    #shared stop signal
    stop_event = threading.Event()
    
    try:
        all_results = {}
        for index, host in enumerate(hosts, start =1):
            print(f"[{index/len(hosts)}] {host}")
            results = scanner.scan_ports(host,ports,args.timeout,max_workers=args.max_workers,progress=show_progress)
            all_results[host] = results
            if args.json:
                print(f"JSON report: {report.save_json(results,args.host)}")
            if args.csv:
                print(f"CSV report: {report.save_csv(results,args.host)}")  

    #     results = scanner.scan_ports(
    #     args.host,
    #     ports,
    #     args.timeout,
    #     max_workers=args.max_workers,
    #     progress=show_progress,
    #     stop_event=stop_event,
    # )
    
    except KeyboardInterrupt:
        stop_event.set()
        #results = []
 
 
    if stop_event.is_set():
        print("\nScan interrupted by Ctrl+C.")
        sys.exit(130)
        
    if args.banners:
        print("Fingerprints:")
        for port,status in results:
            if status != utils.OPEN:
                continue
            text = banner_module.polite_grab_banner(args.host,port) 
            if text is None and port in (80,8080,8000):
                text = banner_module.http_banner(args.host,port)
            product = banner_module.parse_service(text)
            service = utils.service_name(port)  
            print(f" {service}: {product or 'unknown product'}")  
            log.debug("fingerprint %s:%s -> %r", args.host,port,text)   

    watch.stop()

    open_count = sum(1 for _, status in results if status == utils.OPEN)
    print("   Port  Status        Service")
    for port, status in results:
       print(f"{port:>6}  {status:<12}  {utils.service_name(port)}")
    print(f"{open_count} of {len(results)} ports are open "f"(scan took {watch.elapsed:.1f} seconds)")

    sys.exit(0 if open_count > 0 else 1)  

       
    

if __name__ == "__main__":
    main()