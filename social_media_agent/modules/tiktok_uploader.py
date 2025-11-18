"""
TikTok Upload Module
Handles video uploads to TikTok using unofficial API and Playwright automation
"""

import os
import asyncio
from typing import Optional, List, Dict
from pathlib import Path
import json
import time


class TikTokUploader:
    """
    Upload videos to TikTok using browser automation
    Note: TikTok doesn't provide an official upload API for regular accounts
    """

    def __init__(self, cookies_file: Optional[str] = "config/tiktok_cookies.json"):
        """
        Initialize TikTok uploader

        Args:
            cookies_file: Path to saved browser cookies
        """
        self.cookies_file = cookies_file
        self.authenticated = False
        self.browser = None
        self.page = None

    async def authenticate_with_browser(self) -> bool:
        """
        Authenticate using browser automation (Playwright)
        This method will open a browser for manual login

        Returns:
            True if authentication successful
        """
        try:
            from playwright.async_api import async_playwright

            print("Starting browser for TikTok authentication...")

            self.playwright = await async_playwright().start()
            self.browser = await self.playwright.chromium.launch(headless=False)

            context = await self.browser.new_context()

            # Load saved cookies if available
            if os.path.exists(self.cookies_file):
                print("Loading saved cookies...")
                with open(self.cookies_file, 'r') as f:
                    cookies = json.load(f)
                    await context.add_cookies(cookies)

            self.page = await context.new_page()
            await self.page.goto('https://www.tiktok.com/login')

            print("\nPlease log in to TikTok in the browser window...")
            print("Once logged in, press Enter here to continue...")
            input()

            # Save cookies for future use
            cookies = await context.cookies()
            os.makedirs(os.path.dirname(self.cookies_file), exist_ok=True)
            with open(self.cookies_file, 'w') as f:
                json.dump(cookies, f)

            print("Cookies saved successfully")
            self.authenticated = True
            return True

        except Exception as e:
            print(f"Error during authentication: {e}")
            return False

    async def upload_video(
        self,
        video_path: str,
        caption: str = "",
        hashtags: Optional[List[str]] = None,
        privacy: str = "public",
        allow_comments: bool = True,
        allow_duet: bool = True,
        allow_stitch: bool = True
    ) -> Optional[str]:
        """
        Upload a video to TikTok using browser automation

        Args:
            video_path: Path to video file
            caption: Video caption/description
            hashtags: List of hashtags (without #)
            privacy: 'public', 'friends', or 'private'
            allow_comments: Allow comments on video
            allow_duet: Allow duets
            allow_stitch: Allow stitches

        Returns:
            Video URL if successful
        """
        if not self.authenticated or not self.page:
            print("Not authenticated. Please call authenticate_with_browser() first.")
            return None

        if not os.path.exists(video_path):
            print(f"Video file not found: {video_path}")
            return None

        try:
            print(f"Uploading video to TikTok: {caption[:50]}...")

            # Navigate to upload page
            await self.page.goto('https://www.tiktok.com/upload')
            await asyncio.sleep(2)

            # Upload video file
            file_input = await self.page.query_selector('input[type="file"]')
            if file_input:
                await file_input.set_input_files(video_path)
                print("Video file uploaded, waiting for processing...")
                await asyncio.sleep(10)  # Wait for video to process

            # Add caption with hashtags
            full_caption = caption
            if hashtags:
                full_caption += " " + " ".join([f"#{tag}" for tag in hashtags])

            caption_input = await self.page.query_selector('div[contenteditable="true"]')
            if caption_input:
                await caption_input.fill(full_caption)
                print("Caption added")

            # Set privacy settings
            # Note: Selectors may change, this is a simplified version
            # In production, use more robust selector strategies

            # Post the video
            post_button = await self.page.query_selector('button:has-text("Post")')
            if post_button:
                await post_button.click()
                print("Video posted successfully!")
                await asyncio.sleep(5)

                # Get the video URL from the success page
                current_url = self.page.url
                print(f"Video URL: {current_url}")
                return current_url

            return None

        except Exception as e:
            print(f"Error uploading video to TikTok: {e}")
            return None

    async def close(self):
        """Close the browser"""
        if self.browser:
            await self.browser.close()
        if hasattr(self, 'playwright'):
            await self.playwright.stop()

    def upload_video_sync(
        self,
        video_path: str,
        caption: str = "",
        hashtags: Optional[List[str]] = None,
        **kwargs
    ) -> Optional[str]:
        """
        Synchronous wrapper for upload_video

        Args:
            video_path: Path to video file
            caption: Video caption
            hashtags: List of hashtags
            **kwargs: Additional upload options

        Returns:
            Video URL if successful
        """
        return asyncio.run(self.upload_video(video_path, caption, hashtags, **kwargs))


class TikTokUploaderAPI:
    """
    Alternative TikTok uploader using TikTok Creator API
    Note: Requires business account and API access approval
    """

    def __init__(self, access_token: Optional[str] = None):
        """
        Initialize TikTok API uploader

        Args:
            access_token: TikTok API access token
        """
        self.access_token = access_token
        self.base_url = "https://open.tiktokapis.com/v2"

    def check_api_availability(self) -> bool:
        """
        Check if TikTok API is available and credentials are valid

        Returns:
            True if API is available
        """
        if not self.access_token:
            print("TikTok API access token not provided")
            print("To use TikTok Creator API:")
            print("1. Apply for TikTok Developer account")
            print("2. Create an app and get API credentials")
            print("3. Get user authorization and access token")
            return False

        return True

    def upload_video_api(
        self,
        video_path: str,
        title: str,
        privacy_level: str = "PUBLIC_TO_EVERYONE"
    ) -> Optional[Dict]:
        """
        Upload video using TikTok Creator API

        Args:
            video_path: Path to video file
            title: Video title
            privacy_level: Privacy setting

        Returns:
            Upload response if successful
        """
        if not self.check_api_availability():
            return None

        print("TikTok Creator API upload not fully implemented")
        print("This requires proper API credentials and approval from TikTok")

        return None


# Helper function for scheduling uploads
class TikTokScheduler:
    """
    Schedule TikTok uploads for optimal engagement times
    """

    @staticmethod
    def get_best_posting_times() -> List[str]:
        """
        Get optimal posting times for TikTok

        Returns:
            List of recommended posting times
        """
        best_times = [
            "Monday: 6 AM, 10 AM, 10 PM",
            "Tuesday: 2 AM, 4 AM, 9 AM",
            "Wednesday: 7 AM, 8 AM, 11 PM",
            "Thursday: 9 AM, 12 AM, 7 PM",
            "Friday: 5 AM, 1 PM, 3 PM",
            "Saturday: 11 AM, 7 PM, 8 PM",
            "Sunday: 7 AM, 8 AM, 4 PM"
        ]
        return best_times

    @staticmethod
    def optimize_hashtags(topic: str) -> List[str]:
        """
        Generate optimized hashtags for a topic

        Args:
            topic: Video topic

        Returns:
            List of recommended hashtags
        """
        # Common viral TikTok hashtags
        viral_hashtags = [
            "fyp", "foryou", "foryoupage", "viral", "trending",
            "tiktok", "explore"
        ]

        # Topic-specific hashtags
        topic_hashtags = topic.lower().replace(' ', '').split()[:3]

        return viral_hashtags[:5] + topic_hashtags


if __name__ == "__main__":
    print("TikTok Uploader initialized")
    print("\nUpload Methods:")
    print("1. Browser Automation (TikTokUploader)")
    print("   - Uses Playwright to automate browser")
    print("   - Requires manual login once")
    print("   - Works with regular TikTok accounts")
    print("\n2. TikTok Creator API (TikTokUploaderAPI)")
    print("   - Official API for business accounts")
    print("   - Requires API approval from TikTok")
    print("   - More reliable and feature-rich")
    print("\nBest Posting Times:")
    scheduler = TikTokScheduler()
    for time_slot in scheduler.get_best_posting_times():
        print(f"  {time_slot}")
