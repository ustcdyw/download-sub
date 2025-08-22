#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
改进的YouTube字幕下载示例
基于用户原始代码，使用pytubefix库实现
"""

from pytubefix import YouTube
import os

def download_youtube_subtitles(video_url, language_code='zh', output_filename=None, output_dir='output/'):
    """
    下载YouTube视频字幕 - 改进版本
    
    Args:
        video_url (str): YouTube视频URL
        language_code (str): 语言代码，默认为'zh'（中文）
        output_filename (str): 输出文件名，默认为'字幕.srt'
        output_dir (str): 输出目录，默认为'output/'
    
    Returns:
        str: 下载成功返回文件路径，失败返回None
    """
    try:
        # 原始代码示例的改进版本
        video = YouTube(video_url)
        print(f"视频标题: {video.title}")
        
        # 检查可用字幕
        print("可用字幕语言:")
        for caption in video.captions:
            print(f"- {caption.code}: {caption.name}")
        
        # 使用新的推荐方式获取字幕（替代已弃用的get_by_language_code）
        caption = video.captions.get(language_code)
        
        if caption:
            print(f"找到{language_code}字幕: {caption.name}")
        else:
            print(f"未找到{language_code}字幕，尝试英文字幕...")
            caption = video.captions.get('en')
            if not caption:
                print("未找到英文字幕，使用第一个可用字幕...")
                caption = list(video.captions)[0] if video.captions else None
        
        if not caption:
            print("该视频没有可用字幕")
            return None
        
        # 设置输出文件名
        if not output_filename:
            # 使用视频标题作为文件名，清理不安全字符
            safe_title = "".join(c for c in video.title if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_title = safe_title.replace(' ', '_')[:50]  # 限制长度并替换空格
            output_filename = f"{safe_title}_字幕.srt"
        
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        # 构建完整的文件路径
        full_path = os.path.join(output_dir, output_filename)
        
        # 下载并保存字幕（原始代码逻辑）
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(caption.generate_srt_captions())
        
        print(f"✅ 字幕已保存到: {full_path}")
        return full_path
        
    except Exception as e:
        print(f"下载字幕时发生错误: {str(e)}")
        return None

# 用户原始代码示例（使用pytubefix修正版本）
def original_code_example():
    """
    用户提供的原始代码示例 - 修正版本
    """
    print("=== 原始代码示例（修正版本） ===")
    
    try:
        # 原始代码：from pytube import YouTube
        # 修正为：from pytubefix import YouTube
        video = YouTube("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        
        # 原始代码：caption = video.captions.get_by_language_code('zh')
        # 修正为：caption = video.captions.get('zh') 或 caption = video.captions['zh']
        caption = video.captions.get('zh')
        
        if not caption:
            # 如果没有中文字幕，尝试英文
            caption = video.captions.get('en')
        
        if caption:
            # 原始代码保持不变
            with open('字幕.srt', 'w', encoding='utf-8') as f:
                f.write(caption.generate_srt_captions())
            print("✅ 原始代码示例执行成功！")
            return True
        else:
            print("❌ 未找到可用字幕")
            return False
            
    except Exception as e:
        print(f"❌ 原始代码示例执行失败: {str(e)}")
        return False

if __name__ == "__main__":
    print("YouTube字幕下载 - 改进示例")
    print("=" * 40)
    
    # 测试改进版本
    video_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    success1 = download_youtube_subtitles(video_url, 'zh', '改进版字幕.srt')
    
    print("\n" + "=" * 40)
    
    # 测试原始代码示例
    success2 = original_code_example()
    
    print("\n" + "=" * 40)
    print("总结:")
    print(f"改进版本: {'✅ 成功' if success1 else '❌ 失败'}")
    print(f"原始代码: {'✅ 成功' if success2 else '❌ 失败'}")
    
    if success1 or success2:
        print("\n🎉 字幕下载功能验证成功！")
        print("\n主要修改点:")
        print("1. 将 'from pytube import YouTube' 改为 'from pytubefix import YouTube'")
        print("2. 将 'get_by_language_code()' 改为 'get()' 或直接使用字典访问")
        print("3. 其他代码逻辑保持不变")