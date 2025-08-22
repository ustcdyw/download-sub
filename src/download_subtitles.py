#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube字幕下载工具
使用pytube库下载YouTube视频字幕
"""

from pytube import YouTube
import os
import sys

def download_subtitles(video_url, language_code='zh', output_dir='.'):
    """
    下载YouTube视频字幕
    
    Args:
        video_url (str): YouTube视频URL
        language_code (str): 语言代码，默认为'zh'（中文）
        output_dir (str): 输出目录，默认为当前目录
    
    Returns:
        bool: 下载成功返回True，失败返回False
    """
    try:
        print(f"正在获取视频信息: {video_url}")
        video = YouTube(video_url)
        
        print(f"视频标题: {video.title}")
        print(f"视频长度: {video.length}秒")
        
        # 检查可用字幕
        print("\n可用字幕语言:")
        available_captions = video.captions
        if not available_captions:
            print("该视频没有可用字幕")
            return False
        
        for caption in available_captions:
            print(f"- {caption.code}: {caption.name}")
        
        # 尝试获取指定语言的字幕
        caption = video.captions.get_by_language_code(language_code)
        if not caption:
            print(f"\n未找到语言代码为'{language_code}'的字幕")
            print("请从上述可用语言中选择一个")
            return False
        
        print(f"\n正在下载'{caption.name}'字幕...")
        
        # 生成安全的文件名
        safe_title = "".join(c for c in video.title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        filename = f"{safe_title}_{language_code}.srt"
        filepath = os.path.join(output_dir, filename)
        
        # 下载并保存字幕
        srt_content = caption.generate_srt_captions()
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(srt_content)
        
        print(f"字幕已保存到: {filepath}")
        print(f"字幕文件大小: {len(srt_content)} 字符")
        return True
        
    except Exception as e:
        print(f"下载字幕时发生错误: {str(e)}")
        return False

def main():
    """
    主函数 - 测试字幕下载功能
    """
    print("YouTube字幕下载工具测试")
    print("=" * 40)
    
    # 测试用的YouTube视频URL（可以替换为任何有字幕的视频）
    test_urls = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",  # Rick Astley - Never Gonna Give You Up
        "https://www.youtube.com/watch?v=9bZkp7q19f0",  # PSY - GANGNAM STYLE
    ]
    
    print("请输入YouTube视频URL（或按回车使用测试URL）:")
    user_input = input().strip()
    
    if user_input:
        video_url = user_input
    else:
        video_url = test_urls[0]
        print(f"使用测试URL: {video_url}")
    
    # 创建输出目录
    output_dir = "subtitles"
    os.makedirs(output_dir, exist_ok=True)
    
    # 尝试下载中文字幕
    print("\n尝试下载中文字幕...")
    success = download_subtitles(video_url, 'zh', output_dir)
    
    if not success:
        print("\n尝试下载英文字幕...")
        success = download_subtitles(video_url, 'en', output_dir)
    
    if not success:
        print("\n尝试下载第一个可用字幕...")
        try:
            video = YouTube(video_url)
            if video.captions:
                first_caption = list(video.captions)[0]
                success = download_subtitles(video_url, first_caption.code, output_dir)
        except Exception as e:
            print(f"获取字幕失败: {e}")
    
    if success:
        print("\n✅ 字幕下载测试成功！")
    else:
        print("\n❌ 字幕下载测试失败")

if __name__ == "__main__":
    main()