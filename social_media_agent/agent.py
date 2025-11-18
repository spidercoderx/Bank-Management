#!/usr/bin/env python3
"""
Social Media Video Upload Agent
Main orchestrator that coordinates trending analysis, video generation, and uploads
"""

import sys
import time
import logging
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional

# Add modules to path
sys.path.insert(0, str(Path(__file__).parent))

from modules import (
    VideoGenerator,
    TrendingAnalyzer,
    YouTubeUploader,
    InstagramUploader,
    TikTokUploader
)
from config.config import Config


# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(Config.LOGS_DIR / 'agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('SocialMediaAgent')


class SocialMediaAgent:
    """
    Main agent class that orchestrates the entire workflow
    """

    def __init__(self):
        """Initialize the social media agent"""
        logger.info("Initializing Social Media Agent...")

        # Initialize modules
        self.video_generator = VideoGenerator(output_dir=str(Config.OUTPUT_DIR))
        self.trending_analyzer = TrendingAnalyzer()

        # Initialize uploaders
        self.uploaders = {}
        self._init_uploaders()

        # Statistics
        self.stats = {
            'videos_generated': 0,
            'videos_uploaded': 0,
            'failed_uploads': 0,
            'start_time': datetime.now()
        }

        logger.info("Social Media Agent initialized successfully")

    def _init_uploaders(self):
        """Initialize platform uploaders based on configuration"""
        enabled_platforms = Config.get_enabled_platforms()

        if 'youtube' in enabled_platforms:
            self.uploaders['youtube'] = YouTubeUploader(Config.YOUTUBE_CREDENTIALS)
            logger.info("YouTube uploader initialized")

        if 'instagram' in enabled_platforms:
            self.uploaders['instagram'] = InstagramUploader(
                Config.INSTAGRAM_USERNAME,
                Config.INSTAGRAM_PASSWORD
            )
            logger.info("Instagram uploader initialized")

        if 'tiktok' in enabled_platforms:
            self.uploaders['tiktok'] = TikTokUploader(Config.TIKTOK_COOKIES)
            logger.info("TikTok uploader initialized")

    def discover_trending_topics(self, limit: int = 10) -> List[Dict]:
        """
        Discover trending topics from various sources

        Args:
            limit: Maximum number of topics to return

        Returns:
            List of trending topics
        """
        logger.info("Discovering trending topics...")

        sources = []
        if Config.TRENDING_SOURCES.get('google_trends'):
            sources.append('google_trends')
        if Config.TRENDING_SOURCES.get('reddit'):
            sources.append('reddit')

        topics = self.trending_analyzer.get_trending_topics(
            sources=sources,
            limit=limit
        )

        logger.info(f"Found {len(topics)} trending topics")
        return topics

    def select_best_topic(self, topics: List[Dict]) -> Optional[Dict]:
        """
        Select the best topic for video creation

        Args:
            topics: List of trending topics

        Returns:
            Selected topic with analysis
        """
        if not topics:
            logger.warning("No topics available")
            return None

        # Analyze each topic
        best_topic = None
        best_score = 0

        for topic in topics[:5]:  # Analyze top 5
            analysis = self.trending_analyzer.analyze_topic_potential(topic['title'])

            if analysis['viral_score'] > best_score:
                best_score = analysis['viral_score']
                best_topic = {
                    'title': topic['title'],
                    'analysis': analysis,
                    'source': topic.get('source', 'unknown')
                }

        if best_topic:
            logger.info(f"Selected topic: {best_topic['title']} (score: {best_score})")

        return best_topic

    def generate_video(self, topic: Dict, platform: str) -> Optional[str]:
        """
        Generate a video for the given topic and platform

        Args:
            topic: Topic dictionary with title and analysis
            platform: Target platform

        Returns:
            Path to generated video
        """
        logger.info(f"Generating video for {platform}: {topic['title']}")

        try:
            video_path = self.video_generator.generate_trending_video(
                topic=topic['title'],
                platform=platform,
                style=Config.VIDEO_STYLE,
                duration=Config.VIDEO_DURATION
            )

            self.stats['videos_generated'] += 1
            logger.info(f"Video generated successfully: {video_path}")
            return video_path

        except Exception as e:
            logger.error(f"Error generating video: {e}")
            return None

    def prepare_upload_metadata(self, topic: Dict, platform: str) -> Dict:
        """
        Prepare metadata for video upload

        Args:
            topic: Topic information
            platform: Target platform

        Returns:
            Dictionary with upload metadata
        """
        title = topic['title']
        analysis = topic.get('analysis', {})
        hashtags = analysis.get('keywords', [])

        # Generate description
        description = f"""
{title}

{analysis.get('content_suggestions', [''])[0] if analysis.get('content_suggestions') else ''}

Don't forget to LIKE, SHARE, and SUBSCRIBE for more content!

#trending #viral {' '.join(['#' + tag for tag in hashtags[:5]])}
        """.strip()

        metadata = {
            'title': title,
            'description': description,
            'tags': hashtags,
            'hashtags': hashtags
        }

        return metadata

    def upload_to_youtube(self, video_path: str, metadata: Dict) -> bool:
        """Upload video to YouTube"""
        logger.info("Uploading to YouTube...")

        try:
            uploader = self.uploaders.get('youtube')
            if not uploader:
                logger.warning("YouTube uploader not available")
                return False

            if not uploader.authenticated:
                if not uploader.authenticate():
                    logger.error("YouTube authentication failed")
                    return False

            video_id = uploader.upload_video(
                video_path=video_path,
                title=metadata['title'],
                description=metadata['description'],
                tags=metadata['tags'],
                privacy_status='public'
            )

            if video_id:
                logger.info(f"Successfully uploaded to YouTube: {video_id}")
                self.stats['videos_uploaded'] += 1
                return True

        except Exception as e:
            logger.error(f"Error uploading to YouTube: {e}")
            self.stats['failed_uploads'] += 1

        return False

    def upload_to_instagram(self, video_path: str, metadata: Dict) -> bool:
        """Upload video to Instagram"""
        logger.info("Uploading to Instagram...")

        try:
            uploader = self.uploaders.get('instagram')
            if not uploader:
                logger.warning("Instagram uploader not available")
                return False

            if not uploader.authenticated:
                if not uploader.authenticate():
                    logger.error("Instagram authentication failed")
                    return False

            caption = f"{metadata['description']}\n\n" + \
                     " ".join([f"#{tag}" for tag in metadata['hashtags'][:20]])

            media_id = uploader.upload_video(
                video_path=video_path,
                caption=caption
            )

            if media_id:
                logger.info(f"Successfully uploaded to Instagram: {media_id}")
                self.stats['videos_uploaded'] += 1
                return True

        except Exception as e:
            logger.error(f"Error uploading to Instagram: {e}")
            self.stats['failed_uploads'] += 1

        return False

    def upload_to_tiktok(self, video_path: str, metadata: Dict) -> bool:
        """Upload video to TikTok"""
        logger.info("Uploading to TikTok...")

        try:
            uploader = self.uploaders.get('tiktok')
            if not uploader:
                logger.warning("TikTok uploader not available")
                return False

            # TikTok upload requires browser automation
            logger.info("TikTok upload requires manual intervention")
            logger.info(f"Video ready for TikTok: {video_path}")
            logger.info(f"Caption: {metadata['description'][:100]}...")

            # In production, you would implement browser automation here
            return False

        except Exception as e:
            logger.error(f"Error uploading to TikTok: {e}")
            self.stats['failed_uploads'] += 1

        return False

    def process_and_upload(self, topic: Dict, platforms: List[str]) -> Dict[str, bool]:
        """
        Generate and upload video to specified platforms

        Args:
            topic: Topic information
            platforms: List of target platforms

        Returns:
            Dictionary with upload results per platform
        """
        results = {}

        for platform in platforms:
            logger.info(f"\n{'='*60}")
            logger.info(f"Processing for {platform.upper()}")
            logger.info(f"{'='*60}")

            # Generate video
            video_path = self.generate_video(topic, platform)

            if not video_path:
                logger.error(f"Failed to generate video for {platform}")
                results[platform] = False
                continue

            # Prepare metadata
            metadata = self.prepare_upload_metadata(topic, platform)

            # Upload based on platform
            if platform == 'youtube':
                results[platform] = self.upload_to_youtube(video_path, metadata)
            elif platform == 'instagram':
                results[platform] = self.upload_to_instagram(video_path, metadata)
            elif platform == 'tiktok':
                results[platform] = self.upload_to_tiktok(video_path, metadata)
            else:
                logger.warning(f"Unknown platform: {platform}")
                results[platform] = False

        return results

    def run_once(self):
        """Run the agent once"""
        logger.info("\n" + "="*60)
        logger.info("Starting Social Media Agent Run")
        logger.info("="*60)

        # Discover trending topics
        topics = self.discover_trending_topics(limit=10)

        if not topics:
            logger.warning("No trending topics found")
            return

        # Select best topic
        topic = self.select_best_topic(topics)

        if not topic:
            logger.warning("Could not select a suitable topic")
            return

        # Get target platforms
        platforms = Config.get_enabled_platforms()

        if not platforms:
            logger.error("No platforms configured")
            return

        logger.info(f"Target platforms: {', '.join(platforms)}")

        # Process and upload
        if Config.AUTO_POST:
            results = self.process_and_upload(topic, platforms)

            # Print results
            logger.info("\n" + "="*60)
            logger.info("Upload Results:")
            for platform, success in results.items():
                status = "✓ SUCCESS" if success else "✗ FAILED"
                logger.info(f"  {platform.upper()}: {status}")
            logger.info("="*60)
        else:
            logger.info("AUTO_POST is disabled. Generating videos only...")
            for platform in platforms:
                video_path = self.generate_video(topic, platform)
                if video_path:
                    logger.info(f"Video ready for {platform}: {video_path}")

    def run_continuously(self):
        """Run the agent continuously with scheduled intervals"""
        logger.info("Starting continuous mode...")
        logger.info(f"Check interval: {Config.CHECK_INTERVAL} hours")

        while True:
            try:
                self.run_once()

                # Print statistics
                self.print_statistics()

                # Wait for next run
                wait_seconds = Config.CHECK_INTERVAL * 3600
                logger.info(f"\nWaiting {Config.CHECK_INTERVAL} hours until next run...")
                logger.info(f"Next run at: {datetime.now() + timedelta(seconds=wait_seconds)}")

                time.sleep(wait_seconds)

            except KeyboardInterrupt:
                logger.info("\nStopping agent...")
                break
            except Exception as e:
                logger.error(f"Error in continuous run: {e}")
                logger.info("Retrying in 1 hour...")
                time.sleep(3600)

    def print_statistics(self):
        """Print agent statistics"""
        runtime = datetime.now() - self.stats['start_time']

        logger.info("\n" + "="*60)
        logger.info("Agent Statistics")
        logger.info("="*60)
        logger.info(f"Runtime:          {runtime}")
        logger.info(f"Videos Generated: {self.stats['videos_generated']}")
        logger.info(f"Videos Uploaded:  {self.stats['videos_uploaded']}")
        logger.info(f"Failed Uploads:   {self.stats['failed_uploads']}")
        logger.info("="*60 + "\n")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Social Media Video Upload Agent')
    parser.add_argument(
        '--mode',
        choices=['once', 'continuous'],
        default='once',
        help='Run mode: once or continuous'
    )
    parser.add_argument(
        '--config-status',
        action='store_true',
        help='Show configuration status and exit'
    )

    args = parser.parse_args()

    if args.config_status:
        Config.print_status()
        return

    # Initialize agent
    agent = SocialMediaAgent()

    # Run based on mode
    if args.mode == 'once':
        agent.run_once()
    else:
        agent.run_continuously()

    # Print final statistics
    agent.print_statistics()


if __name__ == "__main__":
    main()
