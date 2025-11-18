# Social Media Video Upload Agent

An intelligent agent that automatically discovers trending topics, generates high-quality videos, and uploads them to multiple social media platforms including YouTube, Instagram, TikTok, and more.

## Features

- **Automatic Trending Topic Discovery**: Scrapes trending topics from Google Trends, Reddit, and other sources
- **AI-Powered Video Generation**: Creates engaging videos with custom templates, effects, and transitions
- **Multi-Platform Support**: Upload to YouTube, Instagram, TikTok, Twitter/X
- **Smart Content Analysis**: Analyzes viral potential of topics and recommends optimal platforms
- **Automated Scheduling**: Run continuously with configurable intervals
- **Customizable Video Styles**: Modern, minimal, energetic, professional styles
- **Platform-Optimized Output**: Automatically adjusts video format for each platform

## Architecture

```
social_media_agent/
├── agent.py                    # Main orchestrator
├── requirements.txt            # Python dependencies
├── config/
│   ├── config.py              # Configuration management
│   └── .env.example           # Environment variables template
├── modules/
│   ├── video_generator.py     # Video creation engine
│   ├── trending_analyzer.py   # Trending topic discovery
│   ├── youtube_uploader.py    # YouTube integration
│   ├── instagram_uploader.py  # Instagram integration
│   └── tiktok_uploader.py     # TikTok integration
├── output/                     # Generated videos
├── assets/                     # Video assets (images, audio)
└── logs/                       # Application logs
```

## Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager
- FFmpeg (for video processing)

### Step 1: Clone the Repository

```bash
cd social_media_agent
```

### Step 2: Install Dependencies

```bash
# Install pip if not already installed
python3 -m pip install --upgrade pip

# Install required packages
pip install -r requirements.txt
```

### Step 3: Install FFmpeg

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html)

### Step 4: Configure Environment

```bash
# Copy example environment file
cp config/.env.example config/.env

# Edit with your credentials
nano config/.env
```

## Configuration

### Platform Setup

#### YouTube Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable **YouTube Data API v3**
4. Create OAuth2 credentials
5. Download credentials JSON file
6. Save as `config/youtube_credentials.json`

#### Instagram Setup

1. Get your Instagram username and password
2. Add to `config/.env`:
   ```env
   INSTAGRAM_USERNAME=your_username
   INSTAGRAM_PASSWORD=your_password
   ```

#### TikTok Setup

**Option 1: Browser Automation** (Recommended for personal accounts)
- Add credentials to `.env`
- Agent will use browser automation for uploads

**Option 2: TikTok Creator API** (For business accounts)
1. Apply for [TikTok Developer account](https://developers.tiktok.com/)
2. Create an app
3. Get API credentials
4. Add to `.env`

### Environment Variables

Edit `config/.env`:

```env
# OpenAI API (for AI-generated content)
OPENAI_API_KEY=your_openai_api_key

# Instagram
INSTAGRAM_USERNAME=your_instagram_username
INSTAGRAM_PASSWORD=your_instagram_password

# TikTok
TIKTOK_USERNAME=your_tiktok_username
TIKTOK_PASSWORD=your_tiktok_password

# Agent Configuration
CHECK_INTERVAL=6                                    # Hours between runs
VIDEOS_PER_RUN=1                                   # Videos to generate per run
TARGET_PLATFORMS=youtube,instagram,tiktok          # Comma-separated platforms
VIDEO_STYLE=modern                                  # Video style
VIDEO_DURATION=60                                   # Duration in seconds
AUTO_POST=false                                     # Auto-upload (true/false)
CONTENT_CATEGORIES=technology,entertainment,news   # Content categories
```

## Usage

### Check Configuration Status

```bash
python3 agent.py --config-status
```

This will show which platforms are properly configured.

### Run Once (Generate and Upload)

```bash
python3 agent.py --mode once
```

This will:
1. Discover trending topics
2. Select the best topic
3. Generate videos for configured platforms
4. Upload videos (if AUTO_POST=true)

### Run Continuously

```bash
python3 agent.py --mode continuous
```

Runs the agent continuously with the configured check interval.

### Generate Videos Only (No Upload)

Set in `.env`:
```env
AUTO_POST=false
```

Then run:
```bash
python3 agent.py --mode once
```

Videos will be saved in the `output/` directory.

## Module Usage Examples

### Video Generator

```python
from modules import VideoGenerator

generator = VideoGenerator(output_dir="output")

# Generate a trending video
video_path = generator.generate_trending_video(
    topic="AI Technology Trends 2024",
    platform="youtube",
    style="modern",
    duration=60
)

# Create video from images
video_path = generator.create_from_images(
    images=["img1.jpg", "img2.jpg", "img3.jpg"],
    platform="instagram",
    duration_per_image=3
)

# Add captions
captioned_video = generator.add_captions(
    video_path="video.mp4",
    captions=[
        {"text": "Hello World", "start": 0, "end": 3},
        {"text": "Welcome!", "start": 3, "end": 6}
    ]
)
```

### Trending Analyzer

```python
from modules import TrendingAnalyzer

analyzer = TrendingAnalyzer()

# Get trending topics
trends = analyzer.get_trending_topics(
    sources=["google_trends", "reddit"],
    limit=10
)

# Analyze topic potential
analysis = analyzer.analyze_topic_potential("AI Revolution")
print(f"Viral Score: {analysis['viral_score']}/100")
print(f"Recommended Platforms: {analysis['recommended_platforms']}")

# Get optimal posting schedule
schedule = analyzer.get_optimal_posting_schedule()
```

### YouTube Uploader

```python
from modules import YouTubeUploader

uploader = YouTubeUploader("config/youtube_credentials.json")

# Authenticate
uploader.authenticate()

# Upload video
video_id = uploader.upload_video(
    video_path="output/video.mp4",
    title="Amazing AI Technology",
    description="Check out this amazing AI technology!",
    tags=["ai", "technology", "trending"],
    privacy_status="public"
)

# Get video statistics
stats = uploader.get_video_stats(video_id)
print(f"Views: {stats['views']}, Likes: {stats['likes']}")
```

### Instagram Uploader

```python
from modules import InstagramUploader

uploader = InstagramUploader()

# Authenticate
uploader.authenticate(username="your_username", password="your_password")

# Upload video (Reel)
media_id = uploader.upload_video(
    video_path="output/video.mp4",
    caption="Amazing content! #viral #trending"
)

# Upload photo
media_id = uploader.upload_photo(
    photo_path="image.jpg",
    caption="Check this out! #instagram"
)

# Upload story
media_id = uploader.upload_story(
    media_path="story.mp4",
    caption="New story!"
)
```

### TikTok Uploader

```python
from modules import TikTokUploader, TikTokScheduler

uploader = TikTokUploader()

# Get best posting times
scheduler = TikTokScheduler()
best_times = scheduler.get_best_posting_times()

# Optimize hashtags
hashtags = scheduler.optimize_hashtags("AI Technology")

# Upload video (requires browser automation)
# This is typically run through the main agent
```

## Advanced Features

### Custom Video Templates

Create custom video templates by modifying `modules/video_generator.py`:

```python
def create_custom_template(self, topic, specs):
    # Your custom video creation logic
    pass
```

### Multiple Account Support

Manage multiple accounts per platform:

```python
# In agent.py
instagram_accounts = [
    {"username": "account1", "password": "pass1"},
    {"username": "account2", "password": "pass2"}
]

for account in instagram_accounts:
    uploader = InstagramUploader(**account)
    uploader.authenticate()
    uploader.upload_video(video_path, caption)
```

### Webhook Notifications

Add webhooks to get notified when videos are uploaded:

```python
import requests

def send_webhook(platform, video_url):
    requests.post("https://your-webhook-url.com", json={
        "platform": platform,
        "video_url": video_url,
        "timestamp": datetime.now().isoformat()
    })
```

## Scheduling with Cron

Run the agent automatically using cron:

```bash
# Edit crontab
crontab -e

# Run every 6 hours
0 */6 * * * cd /path/to/social_media_agent && python3 agent.py --mode once

# Run daily at 9 AM
0 9 * * * cd /path/to/social_media_agent && python3 agent.py --mode once
```

## Troubleshooting

### FFmpeg Errors

If you get FFmpeg errors:
```bash
# Check FFmpeg installation
ffmpeg -version

# Install/reinstall FFmpeg
# Ubuntu: sudo apt-get install ffmpeg
# macOS: brew install ffmpeg
```

### YouTube Authentication Failed

1. Ensure `youtube_credentials.json` is in `config/` directory
2. Delete `config/youtube_token.pickle` and re-authenticate
3. Check OAuth2 consent screen is configured in Google Cloud Console

### Instagram Login Issues

1. Instagram may require 2FA - disable temporarily or use app password
2. Use a dedicated account for automation
3. Don't run too frequently to avoid rate limits

### TikTok Upload Not Working

1. TikTok doesn't provide official upload API for regular accounts
2. Use browser automation (Playwright)
3. Consider TikTok Creator API for business accounts

### Module Import Errors

```bash
# Ensure you're in the correct directory
cd social_media_agent

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Best Practices

1. **Start with AUTO_POST=false**: Test video generation before auto-uploading
2. **Use Dedicated Accounts**: Create separate accounts for automation
3. **Respect Rate Limits**: Don't post too frequently
4. **Monitor Performance**: Check logs regularly in `logs/agent.log`
5. **Quality Over Quantity**: Focus on creating engaging content
6. **Follow Platform Guidelines**: Respect each platform's terms of service
7. **Use High-Quality Assets**: Provide good images and audio in `assets/` directory

## Performance Tips

1. **Optimize Video Generation**: Use lower resolution for testing
2. **Parallel Processing**: Process multiple platforms in parallel
3. **Cache Trending Data**: Avoid fetching trends too frequently
4. **Use CDN for Assets**: Store large assets on CDN
5. **Batch Processing**: Generate multiple videos at once

## Security Considerations

1. **Never commit .env file**: Add to `.gitignore`
2. **Use environment variables**: Don't hardcode credentials
3. **Rotate credentials regularly**: Change passwords periodically
4. **Limit API permissions**: Use least privilege principle
5. **Monitor for breaches**: Check for unauthorized access

## Contributing

Contributions are welcome! Areas for improvement:

- Additional platform integrations (LinkedIn, Facebook, etc.)
- More video templates and styles
- AI-powered content generation with GPT-4
- Advanced analytics and reporting
- Web dashboard for monitoring

## License

MIT License - feel free to use for personal or commercial projects.

## Disclaimer

This tool is for educational purposes. Always:
- Comply with platform terms of service
- Respect copyright and intellectual property
- Follow local laws and regulations
- Use responsibly and ethically

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review logs in `logs/agent.log`
3. Open an issue on GitHub

## Roadmap

- [ ] Web dashboard for monitoring
- [ ] Advanced AI video generation with GPT-4 Vision
- [ ] Automated thumbnail generation
- [ ] A/B testing for captions
- [ ] Analytics and performance tracking
- [ ] Multi-language support
- [ ] Voice-over generation
- [ ] Automated editing based on engagement metrics

## Acknowledgments

Built with:
- MoviePy for video processing
- Instagrapi for Instagram automation
- Google API for YouTube integration
- Playwright for browser automation
- BeautifulSoup for web scraping

---

Made with ❤️ for content creators
