#!/usr/bin/env python3
"""GitHub 批量下载：自动加镜像前缀，调用 aria2 下载。

国内直连 github.com 下载 Release/仓库包经常超时或断流，公共加速镜像可显著提速。
本脚本把 github.com 链接自动改写为镜像地址，再交给 aria2c 逐个下载。

用法:
  python ghfast_dl.py <URL|urls.txt> [更多URL...]
  Windows: 把 urls.txt 拖到 ghfast_dl.bat 上
"""
import argparse
import os
import shutil
import subprocess
import sys

DEFAULT_MIRROR = "https://ghfast.top/"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def mirrorize(url, mirror):
    url = url.strip()
    if not url:
        return None
    if url.startswith(("https://github.com/", "http://github.com/")):
        return mirror + url.replace("http://", "https://", 1)
    if mirror and url.startswith(mirror):
        return url
    return None


def main():
    ap = argparse.ArgumentParser(description="GitHub 批量下载（镜像加速 + aria2）")
    ap.add_argument("urls", nargs="*",
                    help="github.com 链接，或包含链接的文本文件（每行一个）")
    ap.add_argument("-d", "--out", default="downloads",
                    help="下载目录（默认 ./downloads）")
    ap.add_argument("--aria2", default=None,
                    help="aria2c 可执行文件路径（默认从 PATH 查找）")
    ap.add_argument("--mirror", default=DEFAULT_MIRROR,
                    help=f"镜像前缀（默认 {DEFAULT_MIRROR}），传空字符串禁用镜像")
    args = ap.parse_args()

    if not args.urls:
        ap.error("至少给一个 URL 或文本文件")
    aria2 = args.aria2 or shutil.which("aria2c")
    if not aria2:
        ap.error("找不到 aria2c：请安装 aria2 并加入 PATH，或用 --aria2 指定路径")

    urls = []
    for arg in args.urls:
        if os.path.isfile(arg):
            with open(arg, encoding="utf-8") as f:
                urls.extend(f.readlines())
        else:
            urls.append(arg)

    os.makedirs(args.out, exist_ok=True)
    ok = 0
    for raw in urls:
        u = mirrorize(raw, args.mirror)
        if not u:
            print(f"跳过: {raw.strip()[:70]}")
            continue
        print(f"下载: {u}")
        result = subprocess.run(
            [aria2, "-x1", "-s1", "--file-allocation=none",
             "--continue=true", "-d", args.out, u]
        )
        if result.returncode == 0:
            ok += 1
    print(f"完成: {ok}/{len(urls)}")


if __name__ == "__main__":
    main()
