#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube字幕命令行下载工具
用法: python download.py <YouTube_URL> [输出文件路径]
"""

import sys
import os
sys.path.append('src')
from improved_example import download_youtube_subtitles

def main():
    # 检查命令行参数
    if len(sys.argv) < 2:
        print("❌ 用法错误！")
        print("正确用法: python download.py <YouTube_URL> [输出文件路径]")
        print("")
        print("示例:")
        print("  python download.py https://www.youtube.com/watch?v=VIDEO_ID")
        print("  python download.py https://www.youtube.com/watch?v=VIDEO_ID my_subtitle.srt")
        print("  python download.py https://www.youtube.com/watch?v=VIDEO_ID output/custom_name.srt")
        print("")
        print("💡 提示:")
        print("  • 如果不指定文件路径，将自动使用视频标题命名")
        print("  • 文件将保存到 output/ 目录")
        sys.exit(1)
    
    # 获取命令行参数
    video_url = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    # 验证URL
    if 'youtube.com' not in video_url and 'youtu.be' not in video_url:
        print("❌ 请输入有效的YouTube URL")
        sys.exit(1)
    
    print("🎬 YouTube字幕下载工具")
    print("=" * 50)
    print(f"📺 视频URL: {video_url}")
    
    # 处理输出文件路径
    output_dir = 'output/'
    output_filename = None
    
    if output_file:
        # 如果用户指定了完整路径
        if '/' in output_file:
            output_dir = os.path.dirname(output_file) + '/'
            output_filename = os.path.basename(output_file)
        else:
            # 只指定了文件名
            output_filename = output_file
        print(f"📁 输出文件: {output_file}")
    else:
        print(f"📁 输出目录: {output_dir} (自动使用视频标题命名)")
    
    print("🌐 语言优先级: 中文 → 英文 → 第一个可用")
    print("-" * 50)
    
    try:
        # 下载字幕
        result = download_youtube_subtitles(
            video_url=video_url,
            language_code='zh',  # 优先中文
            output_filename=output_filename,
            output_dir=output_dir
        )
        
        if result:
            print("\n✅ 字幕下载成功！")
            print(f"📁 文件位置: {result}")
            
            # 显示文件大小
            try:
                file_size = os.path.getsize(result)
                if file_size > 1024:
                    size_str = f"{file_size/1024:.1f} KB"
                else:
                    size_str = f"{file_size} bytes"
                print(f"📊 文件大小: {size_str}")
            except:
                pass
                
        else:
            print("\n❌ 字幕下载失败！")
            print("可能原因:")
            print("  • 视频没有可用字幕")
            print("  • 网络连接问题")
            print("  • 视频URL无效")
            sys.exit(1)
            
    except Exception as e:
        print(f"\n❌ 发生错误: {str(e)}")
        sys.exit(1)
    
    print("\n🎉 下载完成！")

if __name__ == "__main__":
    main()