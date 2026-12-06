"""Đóng gói và tải dữ liệu qua Google Drive (dữ liệu không đi qua Git).

Người đóng gói (ví dụ Hậu):
    python scripts/data_sync.py pack tiki-csv data/processed/csv/reviews.csv data/processed/csv/products.csv
    -> tạo dist/tiki-csv.zip, ghi sha256 vào configs/datasets.json
    -> tải dist/tiki-csv.zip lên Google Drive, bật "Bất kỳ ai có đường liên kết",
       dán ID file vào trường "gdrive_id" trong configs/datasets.json, rồi commit file json đó.

Người nhận (sau khi git pull):
    python scripts/data_sync.py pull            # tải mọi bộ dữ liệu trong manifest
    python scripts/data_sync.py pull tiki-csv   # chỉ một bộ
    python scripts/data_sync.py pull tiki-csv --from-file "C:/Users/.../Downloads/tiki-csv.zip"
        (khi tải tự động bị chặn: tải zip bằng trình duyệt rồi trỏ vào file đó)

Xem trạng thái:
    python scripts/data_sync.py status

Cần: pip install gdown (chỉ cho lệnh pull tải từ Drive).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "configs" / "datasets.json"
DIST = ROOT / "dist"


# ---------- tiện ích ----------

def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest() -> dict:
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {}


def save_manifest(data: dict) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


# ---------- pack ----------

def cmd_pack(name: str, files: list[Path]) -> int:
    missing = [f for f in files if not f.is_file()]
    if missing:
        for f in missing:
            print(f"[LỖI] Không thấy file: {f}", file=sys.stderr)
        return 1

    DIST.mkdir(exist_ok=True)
    zip_path = DIST / f"{name}.zip"
    entries = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            arcname = rel(f)  # lưu đường dẫn tương đối so với gốc repo
            zf.write(f, arcname)
            entries.append({"path": arcname, "sha256": sha256_of(f), "bytes": f.stat().st_size})
            print(f"  + {arcname}")

    manifest = load_manifest()
    old = manifest.get(name, {})
    manifest[name] = {
        "archive": zip_path.name,
        "sha256": sha256_of(zip_path),
        "bytes": zip_path.stat().st_size,
        "gdrive_id": old.get("gdrive_id", ""),
        "packed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": entries,
    }
    save_manifest(manifest)

    mb = zip_path.stat().st_size / 1e6
    print(f"\n[OK] {rel(zip_path)} ({mb:.1f} MB)")
    print(f"     sha256 = {manifest[name]['sha256']}")
    print(f"     Đã ghi vào {rel(MANIFEST)}")
    print("\nViệc tiếp theo:")
    print(f"  1. Tải {rel(zip_path)} lên Google Drive, chia sẻ 'Bất kỳ ai có đường liên kết'.")
    print("  2. Lấy ID trong link (drive.google.com/file/d/<ID>/view)")
    print(f"     và dán vào \"gdrive_id\" của \"{name}\" trong {rel(MANIFEST)}.")
    print(f"  3. git add {rel(MANIFEST)} && git commit")
    if old.get("gdrive_id"):
        print("  (Lưu ý: đã giữ gdrive_id cũ. Nếu tải file mới lên Drive, nhớ cập nhật ID.)")
    return 0


# ---------- pull ----------

def files_ok(entry: dict) -> bool:
    for f in entry.get("files", []):
        p = ROOT / f["path"]
        if not p.is_file() or sha256_of(p) != f["sha256"]:
            return False
    return bool(entry.get("files"))


def download(gdrive_id: str, dest: Path) -> None:
    try:
        import gdown
    except ImportError:
        raise SystemExit("Thiếu thư viện gdown. Chạy: pip install gdown")
    out = gdown.download(id=gdrive_id, output=str(dest), quiet=False)
    if not out:
        raise RuntimeError(
            "Không tải được từ Google Drive. Kiểm tra file đã chia sẻ "
            "'Bất kỳ ai có đường liên kết', hoặc tải tay rồi dùng --from-file."
        )


def pull_one(name: str, entry: dict, from_file: Path | None, force: bool) -> bool:
    if not force and files_ok(entry):
        print(f"[BỎ QUA] {name}: dữ liệu đã có và khớp sha256.")
        return True

    with tempfile.TemporaryDirectory() as tmp:
        if from_file:
            archive = from_file
        else:
            if not entry.get("gdrive_id"):
                print(f"[LỖI] {name}: chưa có gdrive_id trong {rel(MANIFEST)}.", file=sys.stderr)
                return False
            archive = Path(tmp) / entry["archive"]
            print(f"[TẢI] {name} từ Google Drive...")
            download(entry["gdrive_id"], archive)

        actual = sha256_of(archive)
        if actual != entry["sha256"]:
            print(f"[LỖI] {name}: sha256 không khớp, file hỏng hoặc khác phiên bản.\n"
                  f"       cần  {entry['sha256']}\n       nhận {actual}", file=sys.stderr)
            return False

        with zipfile.ZipFile(archive) as zf:
            for member in zf.namelist():
                target = (ROOT / member).resolve()
                if ROOT not in target.parents:  # chặn đường dẫn thoát khỏi repo
                    print(f"[LỖI] Đường dẫn không hợp lệ trong zip: {member}", file=sys.stderr)
                    return False
            zf.extractall(ROOT)

    if not files_ok(entry):
        print(f"[LỖI] {name}: giải nén xong nhưng file không khớp manifest.", file=sys.stderr)
        return False
    for f in entry["files"]:
        print(f"  ✓ {f['path']}")
    print(f"[OK] {name}")
    return True


def cmd_pull(names: list[str], from_file: Path | None, force: bool) -> int:
    manifest = load_manifest()
    if not manifest:
        print(f"Chưa có {rel(MANIFEST)}. Người giữ dữ liệu cần chạy 'pack' trước.", file=sys.stderr)
        return 1
    targets = names or list(manifest)
    if from_file and len(targets) != 1:
        print("--from-file chỉ dùng khi pull đúng một bộ dữ liệu.", file=sys.stderr)
        return 1
    unknown = [n for n in targets if n not in manifest]
    if unknown:
        print(f"Không có trong manifest: {', '.join(unknown)}. Có: {', '.join(manifest)}", file=sys.stderr)
        return 1
    ok = all([pull_one(n, manifest[n], from_file, force) for n in targets])
    return 0 if ok else 1


# ---------- status ----------

def cmd_status() -> int:
    manifest = load_manifest()
    if not manifest:
        print("Manifest trống.")
        return 0
    for name, entry in manifest.items():
        state = "đủ" if files_ok(entry) else "THIẾU / KHÁC"
        drive = "có" if entry.get("gdrive_id") else "CHƯA CÓ"
        print(f"{name:20s} dữ liệu: {state:12s} gdrive_id: {drive:8s} đóng gói: {entry.get('packed_at', '?')}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Đóng gói / tải dữ liệu qua Google Drive.")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("pack", help="Nén file và ghi sha256 vào manifest")
    sp.add_argument("name", help="Tên bộ dữ liệu, ví dụ tiki-csv")
    sp.add_argument("files", nargs="+", type=Path)

    sl = sub.add_parser("pull", help="Tải, kiểm tra sha256 và giải nén")
    sl.add_argument("names", nargs="*", help="Bỏ trống = tất cả")
    sl.add_argument("--from-file", type=Path, default=None, help="Dùng file zip đã tải tay")
    sl.add_argument("--force", action="store_true", help="Tải lại kể cả khi dữ liệu đã khớp")

    sub.add_parser("status", help="Xem bộ dữ liệu nào đã có trên máy")

    args = p.parse_args()
    if args.cmd == "pack":
        return cmd_pack(args.name, args.files)
    if args.cmd == "pull":
        return cmd_pull(args.names, args.from_file, args.force)
    return cmd_status()


if __name__ == "__main__":
    sys.exit(main())
