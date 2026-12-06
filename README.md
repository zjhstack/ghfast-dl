# ghfast-dl

GitHub 批量下载工具：自动把 `github.com` 链接改写为镜像加速地址（默认 [ghfast.top](https://ghfast.top)），交给 aria2 逐个下载，解决国内直连 GitHub 下载 Release/仓库包慢或断流的问题。

A batch downloader that rewrites github.com URLs to a speed-mirror prefix and fetches them with aria2 — for environments where direct GitHub downloads stall or reset.

## 特性

- 接受任意个 URL，或一个 `urls.txt` 文本文件（每行一个链接，Windows 下可直接拖到 bat 上）
- 只处理 GitHub 链接，其他链接自动跳过；已带镜像前缀的链接不会重复改写
- 断点续传（aria2 `--continue`），下载完成后汇总成功数
- 下载目录、aria2 路径、镜像前缀均可自定义（镜像传空字符串即禁用）

## 使用

```bash
# 命令行：单个或多个链接
python ghfast_dl.py https://github.com/aria2/aria2/releases/download/release-1.37.0/aria2-1.37.0-win-64bit-build1.zip

# 从文本文件批量下载
python ghfast_dl.py urls.txt

# 自定义下载目录 / aria2 路径 / 镜像
python ghfast_dl.py urls.txt -d D:\Downloads
python ghfast_dl.py urls.txt --aria2 "C:\Tools\aria2c.exe"
python ghfast_dl.py urls.txt --mirror ""            # 禁用镜像，直连
```

Windows 拖拽：把装满链接的 `urls.txt` 拖到 `ghfast_dl.bat` 上即可。

## 依赖

- Python 3.8+
- [aria2](https://github.com/aria2/aria2/releases)（加入 PATH，或用 `--aria2` 指定路径）

## 说明

- 默认镜像 ghfast.top 为第三方公共服务，稳定性不归本项目管；可用 `--mirror` 更换或禁用。
- 请遵守当地法律法规，仅用于加速获取你有权获取的内容。
- The default mirror is a third-party public service, not affiliated with this project. Use responsibly and in accordance with local laws.

## License

[MIT](LICENSE)
