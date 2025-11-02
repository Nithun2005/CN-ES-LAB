import ftplib
import socket

def scan(host, port=21, timeout=5):
    ftp = ftplib.FTP()
    ftp.timeout = timeout
    try:
       
        ftp.connect(host, port, timeout=timeout)
      
        res = ftp.login('anonymous', 'anon@')
        print(f"[+] {host}:{port} - ANON OK -> {res}")
        try:
            files = ftp.nlst()
            print(f"    root entries: {len(files)} (showing up to 10)")
            for x in files[:10]:
                print("     ", x)
        except Exception as e:
            print("    (couldn't list directory or no permission)", e)
        ftp.quit()
    except ftplib.all_errors as e:
        print(f"[-] {host}:{port} -> {e}")
    except Exception as e:
        print(f"[!] Unexpected error for {host}:{port} -> {e}")

if __name__ == "__main__":
    tgt = "ftp.gnu.org"
    if not tgt:
        print("No target given. Exiting.")
    else:
        scan(tgt)
