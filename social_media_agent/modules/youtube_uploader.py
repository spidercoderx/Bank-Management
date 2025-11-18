"""
YouTube Upload Module
Handles video uploads to YouTube using the YouTube Data API v3
"""

import os
import pickle
from typing import Optional, Dict, List
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError


class YouTubeUploader:
    """
    Upload videos to YouTube using the YouTube Data API
    """

    # YouTube API scopes
    SCOPES = ['https://www.googleapis.com/auth/youtube.upload']

    def __init__(self, credentials_file: str = "config/youtube_credentials.json"):
        """
        Initialize YouTube uploader

        Args:
            credentials_file: Path to OAuth2 credentials JSON file
        """
        self.credentials_file = credentials_file
        self.token_file = "config/youtube_token.pickle"
        self.youtube = None
        self.authenticated = False

    def authenticate(self) -> bool:
        """
        Authenticate with YouTube API using OAuth2

        Returns:
            True if authentication successful
        """
        creds = None

        # Load saved credentials if available
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)

        # If no valid credentials, get new ones
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                try:
                    creds.refresh(Request())
                except Exception as e:
                    print(f"Error refreshing token: {e}")
                    creds = None

            if not creds:
                if not os.path.exists(self.credentials_file):
                    print(f"Credentials file not found: {self.credentials_file}")
                    print("Please download OAuth2 credentials from Google Cloud Console")
                    return False

                try:
                    flow = InstalledAppFlow.from_client_secrets_file(
                        self.credentials_file, self.SCOPES)
                    creds = flow.run_local_server(port=0)
                except Exception as e:
                    print(f"Error during authentication: {e}")
                    return False

            # Save credentials for next run
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)

        try:
            self.youtube = build('youtube', 'v3', credentials=creds)
            self.authenticated = True
            print("Successfully authenticated with YouTube")
            return True
        except Exception as e:
            print(f"Error building YouTube service: {e}")
            return False

    def upload_video(
        self,
        video_path: str,
        title: str,
        description: str = "",
        tags: Optional[List[str]] = None,
        category_id: str = "22",  # People & Blogs
        privacy_status: str = "public",
        thumbnail_path: Optional[str] = None
    ) -> Optional[str]:
        """
        Upload a video to YouTube

        Args:
            video_path: Path to video file
            title: Video title
            description: Video description
            tags: List of tags/keywords
            category_id: YouTube category ID (22=People & Blogs, 28=Science & Tech, etc.)
            privacy_status: 'public', 'private', or 'unlisted'
            thumbnail_path: Optional path to custom thumbnail

        Returns:
            Video ID if successful, None otherwise
        """
        if not self.authenticated:
            if not self.authenticate():
                return None

        if not os.path.exists(video_path):
            print(f"Video file not found: {video_path}")
            return None

        body = {
            'snippet': {
                'title': title,
                'description': description,
                'tags': tags or [],
                'categoryId': category_id
            },
            'status': {
                'privacyStatus': privacy_status,
                'selfDeclaredMadeForKids': False
            }
        }

        try:
            print(f"Uploading video: {title}")

            # Create MediaFileUpload object
            media = MediaFileUpload(
                video_path,
                chunksize=-1,
                resumable=True,
                mimetype='video/mp4'
            )

            # Call the API's videos.insert method
            request = self.youtube.videos().insert(
                part=','.join(body.keys()),
                body=body,
                media_body=media
            )

            response = None
            while response is None:
                status, response = request.next_chunk()
                if status:
                    progress = int(status.progress() * 100)
                    print(f"Upload progress: {progress}%")

            video_id = response['id']
            print(f"Video uploaded successfully! Video ID: {video_id}")
            print(f"Video URL: https://www.youtube.com/watch?v={video_id}")

            # Upload thumbnail if provided
            if thumbnail_path and os.path.exists(thumbnail_path):
                self._upload_thumbnail(video_id, thumbnail_path)

            return video_id

        except HttpError as e:
            print(f"An HTTP error occurred: {e.resp.status} {e.content}")
            return None
        except Exception as e:
            print(f"An error occurred: {e}")
            return None

    def _upload_thumbnail(self, video_id: str, thumbnail_path: str) -> bool:
        """
        Upload a custom thumbnail for a video

        Args:
            video_id: YouTube video ID
            thumbnail_path: Path to thumbnail image

        Returns:
            True if successful
        """
        try:
            self.youtube.thumbnails().set(
                videoId=video_id,
                media_body=MediaFileUpload(thumbnail_path)
            ).execute()

            print(f"Thumbnail uploaded successfully for video {video_id}")
            return True

        except HttpError as e:
            print(f"Error uploading thumbnail: {e}")
            return False

    def update_video(
        self,
        video_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        privacy_status: Optional[str] = None
    ) -> bool:
        """
        Update video metadata

        Args:
            video_id: YouTube video ID
            title: New title (optional)
            description: New description (optional)
            tags: New tags (optional)
            privacy_status: New privacy status (optional)

        Returns:
            True if successful
        """
        if not self.authenticated:
            if not self.authenticate():
                return False

        try:
            # Get current video details
            response = self.youtube.videos().list(
                part='snippet,status',
                id=video_id
            ).execute()

            if not response['items']:
                print(f"Video not found: {video_id}")
                return False

            video = response['items'][0]

            # Update only provided fields
            if title:
                video['snippet']['title'] = title
            if description:
                video['snippet']['description'] = description
            if tags:
                video['snippet']['tags'] = tags
            if privacy_status:
                video['status']['privacyStatus'] = privacy_status

            # Update video
            self.youtube.videos().update(
                part='snippet,status',
                body=video
            ).execute()

            print(f"Video {video_id} updated successfully")
            return True

        except HttpError as e:
            print(f"Error updating video: {e}")
            return False

    def get_video_stats(self, video_id: str) -> Optional[Dict]:
        """
        Get statistics for a video

        Args:
            video_id: YouTube video ID

        Returns:
            Dictionary with video statistics
        """
        if not self.authenticated:
            if not self.authenticate():
                return None

        try:
            response = self.youtube.videos().list(
                part='statistics,snippet',
                id=video_id
            ).execute()

            if not response['items']:
                return None

            video = response['items'][0]
            stats = {
                'title': video['snippet']['title'],
                'views': video['statistics'].get('viewCount', 0),
                'likes': video['statistics'].get('likeCount', 0),
                'comments': video['statistics'].get('commentCount', 0),
                'published_at': video['snippet']['publishedAt']
            }

            return stats

        except HttpError as e:
            print(f"Error getting video stats: {e}")
            return None

    def create_playlist(self, title: str, description: str = "") -> Optional[str]:
        """
        Create a new playlist

        Args:
            title: Playlist title
            description: Playlist description

        Returns:
            Playlist ID if successful
        """
        if not self.authenticated:
            if not self.authenticate():
                return None

        try:
            response = self.youtube.playlists().insert(
                part='snippet,status',
                body={
                    'snippet': {
                        'title': title,
                        'description': description
                    },
                    'status': {
                        'privacyStatus': 'public'
                    }
                }
            ).execute()

            playlist_id = response['id']
            print(f"Playlist created: {playlist_id}")
            return playlist_id

        except HttpError as e:
            print(f"Error creating playlist: {e}")
            return None

    def add_video_to_playlist(self, video_id: str, playlist_id: str) -> bool:
        """
        Add a video to a playlist

        Args:
            video_id: YouTube video ID
            playlist_id: Playlist ID

        Returns:
            True if successful
        """
        if not self.authenticated:
            if not self.authenticate():
                return False

        try:
            self.youtube.playlistItems().insert(
                part='snippet',
                body={
                    'snippet': {
                        'playlistId': playlist_id,
                        'resourceId': {
                            'kind': 'youtube#video',
                            'videoId': video_id
                        }
                    }
                }
            ).execute()

            print(f"Video {video_id} added to playlist {playlist_id}")
            return True

        except HttpError as e:
            print(f"Error adding video to playlist: {e}")
            return False


if __name__ == "__main__":
    # Test the uploader
    uploader = YouTubeUploader()

    # Note: You need to set up OAuth2 credentials first
    print("YouTube Uploader initialized")
    print("To use this module, you need to:")
    print("1. Create a project in Google Cloud Console")
    print("2. Enable YouTube Data API v3")
    print("3. Create OAuth2 credentials")
    print("4. Download credentials and save as config/youtube_credentials.json")
