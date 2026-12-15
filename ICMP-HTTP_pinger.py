import requests, subprocess, platform

is_windows = platform.system().lower() == "windows"
ping_cmd = ['ping', '-n', '1', '-w', '1000'] if is_windows else ['ping', '-c', '1', '-w', '1']

with (
    open(r"domains.txt", encoding="utf-8") as infile, 
    open(r"output.txt", "w", encoding="utf-8") as outfile,
):
        domains = [line.strip() for line in infile if line.strip()]

        header = f"{'Domain':<25} | {'ICMP':<5} | {'HTTP':<21} | {'Time'}"
        separator = '-' * len(header)

        print(header)
        print(separator)
        
        outfile.write(header + "\n" + separator + "\n")

        for domain in domains:
            http_res_time = None
            ping_proc = (subprocess.run(
                        [*ping_cmd, domain],
                        stderr=subprocess.DEVNULL,
                        stdout=subprocess.DEVNULL
                    )
                    )
            icmp_status = "OK" if ping_proc.returncode == 0 else "FAIL"
            http_res_time = "-"
            try:
                http_res = requests.get(f"https://{domain}", timeout=5)
                http_status = str(http_res.status_code)
                elapsed_ms = http_res.elapsed.total_seconds() * 1000
                http_res_time = f"{elapsed_ms:.1f} ms"
            except requests.exceptions.RequestException as err:
                http_status = type(err).__name__
        
            result = f"{domain:.<25} | {icmp_status:<5} | {http_status:<21} | {http_res_time}"
            print(result)
            outfile.write(result + "\n")
input("Test complete. Press any key to exit....")