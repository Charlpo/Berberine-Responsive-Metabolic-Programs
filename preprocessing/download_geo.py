"""Download and validate gzip files from an HTTP byte-range endpoint."""

import gzip
import shutil
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen


def download(url, target):
    """Reassemble a gzip file from resumable segments and save it to target."""
    target = Path(target)
    probe = Request(url, headers={"Range": "bytes=0-0"})
    with urlopen(probe, timeout=25) as response:
        total = int(response.headers["Content-Range"].split("/")[-1])
    tmp = target.parent / (target.name + ".segments")
    tmp.mkdir(exist_ok=True)
    step = 256 * 1024

    def part(start):
        """Complete the segment starting at the given byte offset."""
        end = min(start + step, total) - 1
        dest = tmp / f"{start:010d}"
        for attempt in range(5):
            offset = start + (dest.stat().st_size if dest.exists() else 0)
            if offset > end:
                return dest
            try:
                separator = "&" if "?" in url else "?"
                req = Request(
                    f"{url}{separator}segment={start}",
                    headers={"Range": f"bytes={offset}-{end}"},
                )
                with urlopen(req, timeout=25) as response:
                    assert (
                        response.status == 206
                        and response.headers["Content-Range"]
                        == f"bytes {offset}-{end}/{total}"
                    )
                    with dest.open("ab") as sink:
                        while block := response.read(16384):
                            sink.write(block)
            except (OSError, TimeoutError) as error:
                print(f"{target.name} at {offset}: {error}", flush=True)
        if not dest.exists() or dest.stat().st_size != end - start + 1:
            raise IOError(f"Could not complete {start}-{end} of {target.name}")
        return dest

    with ThreadPoolExecutor(max_workers=4) as pool:
        pieces = list(pool.map(part, range(0, total, step)))
    complete = target.with_suffix(target.suffix + ".part")
    with complete.open("wb") as output:
        for piece in pieces:
            with piece.open("rb") as handle:
                shutil.copyfileobj(handle, output)
    assert complete.stat().st_size == total
    with gzip.open(complete, "rb") as archive:
        while archive.read(1 << 20):
            pass
    complete.replace(target)
    for piece in pieces:
        piece.unlink()
    tmp.rmdir()
    print(target, total, flush=True)


if __name__ == "__main__":
    cli = ArgumentParser()
    cli.add_argument("url")
    cli.add_argument("file")
    args = cli.parse_args()
    download(args.url, args.file)
