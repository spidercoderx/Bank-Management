"""
Video Generator Module
Creates high-quality videos using templates, AI-generated content, and effects
"""

import os
import random
from typing import Dict, List, Optional
from moviepy.editor import (
    VideoFileClip, ImageClip, TextClip, CompositeVideoClip,
    AudioFileClip, concatenate_videoclips, ColorClip
)
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from pathlib import Path


class VideoGenerator:
    """
    Generates high-quality videos for social media platforms
    """

    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        # Video specifications for different platforms
        self.platform_specs = {
            "youtube": {"width": 1920, "height": 1080, "fps": 30, "duration": 60},
            "instagram": {"width": 1080, "height": 1920, "fps": 30, "duration": 60},
            "tiktok": {"width": 1080, "height": 1920, "fps": 30, "duration": 60},
            "twitter": {"width": 1280, "height": 720, "fps": 30, "duration": 60},
        }

    def generate_trending_video(
        self,
        topic: str,
        platform: str = "youtube",
        style: str = "modern",
        duration: Optional[int] = None,
        include_audio: bool = True
    ) -> str:
        """
        Generate a trending video based on topic and platform

        Args:
            topic: The video topic/theme
            platform: Target platform (youtube, instagram, tiktok, etc.)
            style: Video style (modern, minimal, energetic, etc.)
            duration: Video duration in seconds
            include_audio: Whether to include background music

        Returns:
            Path to generated video file
        """
        specs = self.platform_specs.get(platform, self.platform_specs["youtube"])
        duration = duration or specs["duration"]

        print(f"Generating {platform} video on topic: {topic}")

        # Generate video clips
        clips = []

        # 1. Create intro clip with text
        intro_clip = self._create_intro_clip(topic, specs, duration=3)
        clips.append(intro_clip)

        # 2. Create main content clips
        main_clips = self._create_content_clips(topic, specs, duration - 6)
        clips.extend(main_clips)

        # 3. Create outro clip
        outro_clip = self._create_outro_clip(specs, duration=3)
        clips.append(outro_clip)

        # Concatenate all clips
        final_video = concatenate_videoclips(clips, method="compose")

        # Add audio if requested
        if include_audio:
            final_video = self._add_background_music(final_video)

        # Export video
        output_filename = f"{topic.replace(' ', '_')}_{platform}_{style}.mp4"
        output_path = self.output_dir / output_filename

        final_video.write_videofile(
            str(output_path),
            fps=specs["fps"],
            codec="libx264",
            audio_codec="aac"
        )

        print(f"Video generated successfully: {output_path}")
        return str(output_path)

    def _create_intro_clip(self, topic: str, specs: Dict, duration: int = 3) -> VideoFileClip:
        """Create an engaging intro clip with animated text"""
        width, height = specs["width"], specs["height"]

        # Create background
        bg = ColorClip(size=(width, height), color=(0, 0, 0), duration=duration)

        # Create title text
        title = TextClip(
            topic.upper(),
            fontsize=80,
            color='white',
            font='Arial-Bold',
            stroke_color='red',
            stroke_width=2,
            method='caption',
            size=(width - 100, None)
        ).set_position('center').set_duration(duration)

        # Fade in effect
        title = title.crossfadein(0.5)

        # Composite
        intro = CompositeVideoClip([bg, title])

        return intro

    def _create_content_clips(self, topic: str, specs: Dict, total_duration: int) -> List[VideoFileClip]:
        """Create main content clips"""
        width, height = specs["width"], specs["height"]
        clips = []

        # Create multiple scenes
        num_scenes = 3
        scene_duration = total_duration / num_scenes

        colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255)]

        for i in range(num_scenes):
            # Create background with gradient effect
            color = colors[i % len(colors)]
            bg = ColorClip(size=(width, height), color=color, duration=scene_duration)

            # Add text overlay
            text = f"Scene {i+1}: {topic}"
            text_clip = TextClip(
                text,
                fontsize=60,
                color='white',
                font='Arial-Bold',
                method='caption',
                size=(width - 200, None)
            ).set_position('center').set_duration(scene_duration)

            # Composite scene
            scene = CompositeVideoClip([bg, text_clip])

            # Add transition
            if i > 0:
                scene = scene.crossfadein(0.5)

            clips.append(scene)

        return clips

    def _create_outro_clip(self, specs: Dict, duration: int = 3) -> VideoFileClip:
        """Create outro clip with call-to-action"""
        width, height = specs["width"], specs["height"]

        # Create background
        bg = ColorClip(size=(width, height), color=(0, 0, 0), duration=duration)

        # Create CTA text
        cta_text = "LIKE, SHARE & SUBSCRIBE!"
        cta = TextClip(
            cta_text,
            fontsize=70,
            color='white',
            font='Arial-Bold',
            stroke_color='gold',
            stroke_width=3,
            method='caption',
            size=(width - 100, None)
        ).set_position('center').set_duration(duration)

        # Fade out effect
        cta = cta.crossfadeout(0.5)

        # Composite
        outro = CompositeVideoClip([bg, cta])

        return outro

    def _add_background_music(self, video: VideoFileClip, music_file: Optional[str] = None) -> VideoFileClip:
        """Add background music to video"""
        # Note: You would need to provide your own royalty-free music files
        # For now, we'll return the video as-is
        # In production, you'd add: video = video.set_audio(AudioFileClip(music_file))
        return video

    def create_from_images(
        self,
        images: List[str],
        platform: str = "youtube",
        transition: str = "fade",
        duration_per_image: int = 3
    ) -> str:
        """
        Create video from a list of images

        Args:
            images: List of image file paths
            platform: Target platform
            transition: Transition effect between images
            duration_per_image: Duration for each image in seconds

        Returns:
            Path to generated video file
        """
        specs = self.platform_specs.get(platform, self.platform_specs["youtube"])

        clips = []
        for img_path in images:
            clip = ImageClip(img_path, duration=duration_per_image)
            clip = clip.resize((specs["width"], specs["height"]))

            if transition == "fade" and len(clips) > 0:
                clip = clip.crossfadein(0.5)

            clips.append(clip)

        final_video = concatenate_videoclips(clips, method="compose")

        output_filename = f"slideshow_{platform}.mp4"
        output_path = self.output_dir / output_filename

        final_video.write_videofile(
            str(output_path),
            fps=specs["fps"],
            codec="libx264"
        )

        return str(output_path)

    def add_captions(
        self,
        video_path: str,
        captions: List[Dict[str, any]],
        output_path: Optional[str] = None
    ) -> str:
        """
        Add captions/subtitles to a video

        Args:
            video_path: Path to input video
            captions: List of dicts with 'text', 'start', and 'end' keys
            output_path: Optional output path

        Returns:
            Path to video with captions
        """
        video = VideoFileClip(video_path)

        caption_clips = []
        for caption in captions:
            txt_clip = TextClip(
                caption['text'],
                fontsize=40,
                color='white',
                font='Arial-Bold',
                stroke_color='black',
                stroke_width=2,
                method='caption',
                size=(video.w - 100, None)
            ).set_position(('center', 'bottom')).set_start(caption['start']).set_end(caption['end'])

            caption_clips.append(txt_clip)

        final_video = CompositeVideoClip([video] + caption_clips)

        if not output_path:
            output_path = video_path.replace('.mp4', '_captioned.mp4')

        final_video.write_videofile(output_path, codec="libx264", audio_codec="aac")

        return output_path


if __name__ == "__main__":
    # Test the video generator
    generator = VideoGenerator()

    # Generate a test video
    video_path = generator.generate_trending_video(
        topic="AI Technology Trends 2024",
        platform="youtube",
        style="modern",
        duration=30
    )

    print(f"Test video created: {video_path}")
