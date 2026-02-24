import argparse
import ftputil

def main() -> None:
  parser = argparse.ArgumentParser(description="Phone backup script")
  parser.add_argument("--domain", type=str, help="FTP server domain")
  parser.add_argument("--user", default="", type=str, help="FTP server user")
  parser.add_argument("--password", default="", type=str, help="FTP server password")
  parser.add_argument("--target", default=".", type=str, help="Target path to download files")

  args = parser.parse_args()

  # Connect to FTP server
  with ftputil.FTPHost(args.domain, args.user, args.password) as host:
    items = host.listdir(host.curdir)
    for item in items:
       if host.path.isfile(item):
          # Download file to a spefic target path
          target_file_path = f"{args.target}/{item}"
          host.download_if_newer(item, target_file_path)
          print(f"`{item}` dowloaded to {target_file_path}")

if __name__ == "__main__":
    main()
