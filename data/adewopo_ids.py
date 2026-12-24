"""Map Adewopo et al. video files to the ids used in titan_benchmark_v1.csv.

The original file names are YouTube titles, so the benchmark lists each file as sha1(relative path)[:12], where the
relative path starts below the extracted dataset root (e.g. "test/Backend/<file>.mp4").

  python adewopo_ids.py /path/to/adewopo/raw  >  adewopo_map.csv
"""
import csv, hashlib, sys
from pathlib import Path

root = Path(sys.argv[1]); sys.stdout.reconfigure(encoding="utf-8", newline="")
w = csv.writer(sys.stdout); w.writerow(["source_file", "relative_path"])
for p in sorted(root.rglob("*.mp4")):
    r = p.relative_to(root).as_posix()
    w.writerow([f"sha1:{hashlib.sha1(r.encode('utf8')).hexdigest()[:12]}", r])
