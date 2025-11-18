"""
Instagram Upload Module
Handles video and photo uploads to Instagram
"""

import os
import time
from typing import Optional, List, Dict
from pathlib import Path
from instagrapi import Client
from instagrapi.exceptions import LoginRequired


class InstagramUploader:
    """
    Upload videos and photos to Instagram using instagrapi
    """

    def __init__(self, username: Optional[str] = None, password: Optional[str] = None):
        """
        Initialize Instagram uploader

        Args:
            username: Instagram username
            password: Instagram password
        """
        self.username = username
        self.password = password
        self.client = Client()
        self.session_file = "config/instagram_session.json"
        self.authenticated = False

    def authenticate(self, username: Optional[str] = None, password: Optional[str] = None) -> bool:
        """
        Authenticate with Instagram

        Args:
            username: Instagram username (optional if set in __init__)
            password: Instagram password (optional if set in __init__)

        Returns:
            True if authentication successful
        """
        username = username or self.username
        password = password or self.password

        if not username or not password:
            print("Username and password required for Instagram authentication")
            return False

        try:
            # Try to load existing session
            if os.path.exists(self.session_file):
                print("Loading saved Instagram session...")
                self.client.load_settings(self.session_file)
                self.client.login(username, password)

                # Check if session is valid
                try:
                    self.client.get_timeline_feed()
                    print("Successfully authenticated with saved session")
                    self.authenticated = True
                    return True
                except LoginRequired:
                    print("Saved session expired, logging in again...")

            # Fresh login
            print("Logging in to Instagram...")
            self.client.login(username, password)

            # Save session
            self.client.dump_settings(self.session_file)
            print("Successfully authenticated and saved session")
            self.authenticated = True
            return True

        except Exception as e:
            print(f"Error authenticating with Instagram: {e}")
            return False

    def upload_video(
        self,
        video_path: str,
        caption: str = "",
        thumbnail_path: Optional[str] = None,
        location: Optional[str] = None,
        extra_data: Optional[Dict] = None
    ) -> Optional[str]:
        """
        Upload a video to Instagram (Reels or Feed)

        Args:
            video_path: Path to video file
            caption: Video caption
            thumbnail_path: Optional custom thumbnail path
            location: Optional location tag
            extra_data: Additional metadata

        Returns:
            Media ID if successful
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return None

        if not os.path.exists(video_path):
            print(f"Video file not found: {video_path}")
            return None

        try:
            print(f"Uploading video to Instagram: {caption[:50]}...")

            # Upload as Reel (vertical video) or regular video
            media = self.client.clip_upload(
                video_path,
                caption=caption,
                extra_data=extra_data or {}
            )

            print(f"Video uploaded successfully! Media ID: {media.pk}")
            print(f"Video URL: https://www.instagram.com/p/{media.code}/")

            return media.pk

        except Exception as e:
            print(f"Error uploading video to Instagram: {e}")
            return None

    def upload_photo(
        self,
        photo_path: str,
        caption: str = "",
        location: Optional[str] = None,
        extra_data: Optional[Dict] = None
    ) -> Optional[str]:
        """
        Upload a photo to Instagram

        Args:
            photo_path: Path to photo file
            caption: Photo caption
            location: Optional location tag
            extra_data: Additional metadata

        Returns:
            Media ID if successful
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return None

        if not os.path.exists(photo_path):
            print(f"Photo file not found: {photo_path}")
            return None

        try:
            print(f"Uploading photo to Instagram: {caption[:50]}...")

            media = self.client.photo_upload(
                photo_path,
                caption=caption,
                extra_data=extra_data or {}
            )

            print(f"Photo uploaded successfully! Media ID: {media.pk}")
            print(f"Photo URL: https://www.instagram.com/p/{media.code}/")

            return media.pk

        except Exception as e:
            print(f"Error uploading photo to Instagram: {e}")
            return None

    def upload_album(
        self,
        media_paths: List[str],
        caption: str = "",
        location: Optional[str] = None
    ) -> Optional[str]:
        """
        Upload multiple photos/videos as an album (carousel)

        Args:
            media_paths: List of paths to media files
            caption: Album caption
            location: Optional location tag

        Returns:
            Media ID if successful
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return None

        if not media_paths:
            print("No media files provided")
            return None

        try:
            print(f"Uploading album with {len(media_paths)} items...")

            media = self.client.album_upload(
                media_paths,
                caption=caption
            )

            print(f"Album uploaded successfully! Media ID: {media.pk}")
            print(f"Album URL: https://www.instagram.com/p/{media.code}/")

            return media.pk

        except Exception as e:
            print(f"Error uploading album to Instagram: {e}")
            return None

    def upload_story(
        self,
        media_path: str,
        caption: Optional[str] = None,
        mentions: Optional[List[str]] = None,
        links: Optional[List[str]] = None
    ) -> Optional[str]:
        """
        Upload a photo or video to Instagram Story

        Args:
            media_path: Path to media file
            caption: Optional story caption/text
            mentions: List of usernames to mention
            links: List of URLs to add (requires business account)

        Returns:
            Media ID if successful
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return None

        if not os.path.exists(media_path):
            print(f"Media file not found: {media_path}")
            return None

        try:
            print(f"Uploading story to Instagram...")

            # Determine if it's a photo or video
            if media_path.lower().endswith(('.mp4', '.mov', '.avi')):
                media = self.client.video_upload_to_story(media_path)
            else:
                media = self.client.photo_upload_to_story(media_path)

            print(f"Story uploaded successfully! Media ID: {media.pk}")

            return media.pk

        except Exception as e:
            print(f"Error uploading story to Instagram: {e}")
            return None

    def get_media_info(self, media_id: str) -> Optional[Dict]:
        """
        Get information about a media post

        Args:
            media_id: Instagram media ID

        Returns:
            Dictionary with media information
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return None

        try:
            media = self.client.media_info(media_id)

            info = {
                'id': media.pk,
                'code': media.code,
                'url': f"https://www.instagram.com/p/{media.code}/",
                'caption': media.caption_text,
                'likes': media.like_count,
                'comments': media.comment_count,
                'views': getattr(media, 'view_count', 0),
                'created': media.taken_at
            }

            return info

        except Exception as e:
            print(f"Error getting media info: {e}")
            return None

    def delete_media(self, media_id: str) -> bool:
        """
        Delete a media post

        Args:
            media_id: Instagram media ID

        Returns:
            True if successful
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return False

        try:
            self.client.media_delete(media_id)
            print(f"Media {media_id} deleted successfully")
            return True

        except Exception as e:
            print(f"Error deleting media: {e}")
            return False

    def get_user_info(self, username: Optional[str] = None) -> Optional[Dict]:
        """
        Get information about a user

        Args:
            username: Instagram username (uses authenticated user if not provided)

        Returns:
            Dictionary with user information
        """
        if not self.authenticated:
            print("Not authenticated. Please call authenticate() first.")
            return None

        try:
            if username:
                user = self.client.user_info_by_username(username)
            else:
                user = self.client.user_info(self.client.user_id)

            info = {
                'username': user.username,
                'full_name': user.full_name,
                'biography': user.biography,
                'followers': user.follower_count,
                'following': user.following_count,
                'media_count': user.media_count,
                'is_verified': user.is_verified,
                'is_business': user.is_business
            }

            return info

        except Exception as e:
            print(f"Error getting user info: {e}")
            return None

    def schedule_post(self, media_path: str, caption: str, scheduled_time: int) -> bool:
        """
        Schedule a post for later (Note: Instagram API doesn't support native scheduling,
        this would need to be implemented with a task scheduler)

        Args:
            media_path: Path to media file
            caption: Post caption
            scheduled_time: Unix timestamp for scheduled post

        Returns:
            True if scheduling successful
        """
        print("Note: Instagram doesn't support native post scheduling via API")
        print("You would need to implement this using a task scheduler (cron, celery, etc.)")
        print(f"Scheduled post details saved:")
        print(f"  Media: {media_path}")
        print(f"  Caption: {caption}")
        print(f"  Time: {time.ctime(scheduled_time)}")

        return False


if __name__ == "__main__":
    # Test the uploader
    print("Instagram Uploader initialized")
    print("\nTo use this module:")
    print("1. Provide your Instagram username and password")
    print("2. Call authenticate() method")
    print("3. Use upload_video(), upload_photo(), or upload_story() methods")
    print("\nNote: Instagram may require 2FA or additional verification")
    print("Consider using Instagram's official API for business accounts")
