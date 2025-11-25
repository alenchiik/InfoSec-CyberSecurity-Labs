import os
import sys
import argparse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
import time

def get_file_info(file_path: Path, sig_size: int = 512):
    try:
        stat = file_path.stat()
        file_size = stat.st_size
        mtime = stat.st_mtime
        if file_size == 0:
            return b'', 0, mtime
        read_size = min(sig_size, file_size)
        with open(file_path, 'rb') as f:
            signature = f.read(read_size)
        return signature, file_size, mtime
    except:
        return None, None, None

def is_match(candidate: Path, target_sig: bytes, target_size: int):
    sig, size, _ = get_file_info(candidate, len(target_sig))
    if sig is None or size != target_size:
        return False
    return sig == target_sig

def find_copies(source_path: Path, search_dir: Path, sig_size: int, workers: int):
    if not source_path.exists() or not search_dir.is_dir():
        return []
    orig_sig, orig_size, _ = get_file_info(source_path, sig_size)
    if orig_sig is None:
        return []
    print(f"Сигнатура: {len(orig_sig)} байт | Размер: {orig_size:,} байт")
    print(f"Поиск в: {search_dir}\n")
    files_to_check = [p for p in search_dir.rglob('*') if p.is_file() and p.resolve() != source_path.resolve()]
    found = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_path = {executor.submit(is_match, path, orig_sig, orig_size): path for path in files_to_check}
        with tqdm(total=len(files_to_check), desc="Поиск копий", unit="файл", colour="magenta") as pbar:
            for future in as_completed(future_to_path):
                path = future_to_path[future]
                try:
                    if future.result():
                        found.append(path)
                except:
                    pass
                pbar.update(1)
    return sorted(found)

def print_results(found: list[Path], source: Path):
    if not found:
        print("\nКопии не найдены.")
        return
    print(f"\nНайдено копий: {len(found)}")
    print("-" * 110)
    print(f"{'№':>3} | {'Размер':>12} | {'Дата':^19} | {'Путь'}")
    print("-" * 110)
    for i, path in enumerate(found, 1):
        try:
            st = path.stat()
            size = f"{st.st_size:,} b"
            date = time.strftime("%Y-%m-%d %H:%M", time.localtime(st.st_mtime))
            print(f"{i:>3} | {size:>12} | {date} | {path}")
        except:
            print(f"{i:>3} | {'?':>12} | {'?':^19} | {path}")
    print("-" * 110)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source")
    parser.add_argument("directory")
    parser.add_argument("--size", type=int, default=512)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    source_path = Path(args.source).resolve()
    search_dir = Path(args.directory).resolve()
    sig_size = max(16, args.size)
    print("Практическая работа №4: Поиск по сигнатуре")
    print("=" * 50)
    copies = find_copies(source_path, search_dir, sig_size, args.workers)
    print_results(copies, source_path)

if __name__ == "__main__":
    main()