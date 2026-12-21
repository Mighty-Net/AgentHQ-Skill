"""Rebuild and verify the shareable AgentHQ files without network access."""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
import re
from zipfile import ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text().strip()
BASE = f"AgentHQ-v{VERSION}"
SOURCE = ROOT / "agent-hq"
HISTORY = ROOT / "archive"
TARGET = ROOT / "releases" / ("v" + VERSION)
PICTURE = "00-快速上手.png"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def manifest(files):
    return "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n"
                   for name, data in sorted(files.items())).encode()


def check_history():
    for tag in ("v1.0", "v1.1"):
        folder = HISTORY / tag
        files = {p.name: p.read_bytes() for p in folder.iterdir()
                 if p.name != "SHA256SUMS"}
        require(manifest(files) == (folder / "SHA256SUMS").read_bytes(),
                f"歷史檔案或清單不符 {tag}")
        with ZipFile(folder / f"AgentHQ-{tag}.zip") as z:
            require(z.testzip() is None, f"歷史封裝損壞 {tag}")


def assemble():
    require(re.fullmatch(r"\d+\.\d+\.\d+", VERSION), "VERSION 須為三段數字")
    files = {name: (SOURCE / name).read_bytes()
             for name in (PICTURE, "SKILL.md", "agents/openai.yaml")}
    files["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    text = files["SKILL.md"].decode()
    require(text.startswith("---\nname: agent-hq\ndescription: "), "Skill 標頭錯誤")
    require(f"# AgentHQ {VERSION}｜" in text, "Skill 與 VERSION 不一致")
    require("LicenseRef-MITNC-1.0" in files["LICENSE"].decode()
            and files["LICENSE"] in files["SKILL.md"], "授權缺漏或不一致")
    require("$agent-hq" in files["agents/openai.yaml"].decode(), "啟動提示缺漏")
    require(files[PICTURE][:8] == b"\x89PNG\r\n\x1a\n", "說明圖格式錯誤")
    require(not re.search(r"(/home/|BEGIN [A-Z ]*PRIVATE KEY|AKIA[A-Z0-9]{16})",
                          text + files["agents/openai.yaml"].decode()), "檢查敏感字串")
    buffer = BytesIO()
    with ZipFile(buffer, "w") as z:
        for name, data in files.items():
            item = ZipInfo("agent-hq/" + name, (2026, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            z.writestr(item, data, compress_type=ZIP_STORED)
    with ZipFile(buffer) as z:
        require(z.testzip() is None, "ZIP 校驗失敗")
        require(z.namelist() == ["agent-hq/" + n for n in files], "檔案清單錯誤")
        for name, data in files.items():
            require(z.read("agent-hq/" + name) == data, f"封裝內容錯誤 {name}")
    result = {BASE + ".zip": buffer.getvalue(), BASE + ".md": files["SKILL.md"],
              BASE + ".png": files[PICTURE], "LICENSE": files["LICENSE"]}
    result["SHA256SUMS"] = manifest(result)
    return result


def verify(folder, expected):
    require(folder.is_dir(), f"找不到版本目錄 {folder}")
    require({p.name for p in folder.iterdir()} == set(expected), f"檔案清單不符 {folder}")
    for name, data in expected.items():
        path = folder / name
        require(not path.is_symlink() and path.read_bytes() == data, f"內容不符 {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "build"))
    parser.add_argument("--dir", type=Path, default=TARGET)
    args = parser.parse_args()
    check_history()
    expected = assemble()
    if args.action == "build":
        require(not args.dir.exists(), "輸出目錄已存在，請換用新的版本或暫存目錄")
        args.dir.mkdir(parents=True)
        for name, data in expected.items():
            (args.dir / name).write_bytes(data)
    verify(args.dir, expected)
    print(f"已核對歷史檔案與 {BASE} 的 {len(expected)} 個發布檔案")
