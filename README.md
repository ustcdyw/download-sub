# YouTube 字幕下载工具

一个基于 pytubefix 库的 YouTube 视频字幕下载工具，支持多种语言字幕的自动下载和保存。

## 项目结构

```
download-sub/
├── src/                    # 核心代码目录
│   ├── download_subtitles.py   # 基础字幕下载功能
│   └── improved_example.py     # 改进版字幕下载示例
├── tests/                  # 测试文件目录
│   ├── test_simple.py          # 简单功能测试
│   ├── test_pytubefix.py       # pytubefix库测试
│   └── test_specific_video.py  # 特定视频测试
├── output/                 # 输出文件目录
│   ├── subtitles/              # 字幕文件夹
│   └── *.srt                   # 下载的字幕文件
├── requirements.txt        # 项目依赖
└── README.md              # 项目说明
```

## 功能特性

- ✅ 支持下载 YouTube 视频字幕
- ✅ 自动检测可用字幕语言
- ✅ 支持中文、英文等多种语言
- ✅ 智能语言回退机制
- ✅ 完整的错误处理
- ✅ SRT 格式字幕输出

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 方法一：命令行下载（推荐）
```bash
# 自动使用视频标题命名
python download.py https://www.youtube.com/watch?v=VIDEO_ID

# 指定文件名
python download.py https://www.youtube.com/watch?v=VIDEO_ID my_subtitle.srt

# 指定完整路径
python download.py https://www.youtube.com/watch?v=VIDEO_ID output/custom_name.srt
```
**特点：**
- 🚀 命令行直接调用，简单高效
- 📝 支持自动视频标题命名或自定义文件名
- 🌐 智能语言检测（中文→英文→第一个可用）
- 📊 显示文件大小和详细信息

### 方法二：一键交互下载
```bash
python one_click_download.py
```
**特点：**
- 🎯 交互式输入，用户友好
- 📁 文件自动保存到output目录

### 方法三：快速交互下载
```bash
python quick_download.py
```

### 方法四：编程方式使用
```python
from src.improved_example import download_youtube_subtitles

# 下载字幕（自动使用视频标题命名）
result = download_youtube_subtitles(
    video_url="https://www.youtube.com/watch?v=VIDEO_ID",
    language_code="zh",  # 中文
    output_filename=None,  # None表示自动使用视频标题
    output_dir="output/"
)

if result:
    print(f"字幕已保存到: {result}")
```

### 运行测试

```bash
# 测试基本功能
python tests/test_pytubefix.py

# 测试特定视频
python tests/test_specific_video.py
```

## 主要依赖

- `pytubefix`: YouTube 视频处理库（pytube 的修复版本）
- `pysrt`: SRT 字幕文件处理库

## 注意事项

1. 本项目使用 `pytubefix` 而非 `pytube`，因为后者存在兼容性问题
2. 字幕语言代码可能因视频而异（如 `zh`、`zh-Hans`、`en` 等）
3. 并非所有视频都有字幕，程序会自动处理这种情况

## 许可证

MIT License