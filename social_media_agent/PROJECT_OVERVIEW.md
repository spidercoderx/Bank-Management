# Social Media Video Upload Agent - Project Overview

## What This Agent Does

This is a fully automated system that:

1. **Discovers Trending Topics** - Scrapes Google Trends, Reddit, and other sources
2. **Generates High-Quality Videos** - Creates engaging videos with effects and transitions
3. **Uploads to Multiple Platforms** - Posts to YouTube, Instagram, TikTok automatically
4. **Optimizes for Virality** - Analyzes topics and recommends best platforms

## Key Features

### 1. Trending Content Discovery
- Real-time scraping from Google Trends
- Reddit hot posts analysis
- Viral potential scoring
- Content recommendations

### 2. Intelligent Video Generation
- Platform-optimized formats (16:9, 9:16, etc.)
- Multiple video styles (modern, minimal, energetic)
- Automatic text overlays and captions
- Transition effects and animations
- Customizable templates

### 3. Multi-Platform Upload
- **YouTube**: Full API integration with OAuth2
- **Instagram**: Reels, posts, and stories
- **TikTok**: Browser automation or Creator API
- **Twitter**: Video tweets (optional)

### 4. Smart Automation
- Scheduled runs (hourly, daily, etc.)
- Optimal posting time recommendations
- Hashtag generation
- Performance tracking

## Project Structure

```
social_media_agent/
│
├── agent.py                      # Main orchestrator (400+ lines)
│   ├── Discovers trending topics
│   ├── Generates videos
│   ├── Uploads to platforms
│   └── Tracks statistics
│
├── modules/
│   ├── video_generator.py        # Video creation engine (300+ lines)
│   │   ├── Platform-specific formatting
│   │   ├── Text overlays and effects
│   │   ├── Image-to-video conversion
│   │   └── Caption generation
│   │
│   ├── trending_analyzer.py      # Trending discovery (250+ lines)
│   │   ├── Google Trends scraper
│   │   ├── Reddit API integration
│   │   ├── Viral potential scoring
│   │   └── Content idea generation
│   │
│   ├── youtube_uploader.py       # YouTube integration (280+ lines)
│   │   ├── OAuth2 authentication
│   │   ├── Video upload with metadata
│   │   ├── Thumbnail management
│   │   └── Analytics retrieval
│   │
│   ├── instagram_uploader.py     # Instagram integration (280+ lines)
│   │   ├── Session management
│   │   ├── Reels and posts
│   │   ├── Stories
│   │   └── Album/carousel support
│   │
│   └── tiktok_uploader.py        # TikTok integration (250+ lines)
│       ├── Browser automation
│       ├── Creator API support
│       ├── Optimal posting times
│       └── Hashtag optimization
│
├── config/
│   ├── config.py                 # Configuration manager
│   ├── .env.example              # Environment template
│   └── (credentials files)       # API keys and tokens
│
├── output/                       # Generated videos
├── assets/                       # Video assets (images, audio)
├── logs/                         # Application logs
│
└── Documentation
    ├── README.md                 # Complete documentation
    ├── QUICKSTART.md             # 5-minute setup guide
    └── PROJECT_OVERVIEW.md       # This file
```

## Technical Architecture

### Video Generation Pipeline

```
Trending Topic → Analysis → Template Selection → Video Composition → Platform Optimization → Output
```

### Upload Pipeline

```
Video File → Metadata Prep → Authentication → Platform Upload → Verification → Logging
```

### Workflow

```mermaid
graph TD
    A[Start Agent] --> B[Discover Trends]
    B --> C[Analyze Topics]
    C --> D[Select Best Topic]
    D --> E[Generate Videos]
    E --> F{Auto-Post?}
    F -->|Yes| G[Upload to Platforms]
    F -->|No| H[Save to Output]
    G --> I[Log Results]
    H --> I
    I --> J{Continuous Mode?}
    J -->|Yes| K[Wait Interval]
    K --> B
    J -->|No| L[End]
```

## Technologies Used

### Core Libraries
- **MoviePy**: Video editing and composition
- **Pillow**: Image processing
- **NumPy**: Array operations

### API Integration
- **Google API Client**: YouTube Data API v3
- **Instagrapi**: Instagram private API
- **Playwright**: Browser automation for TikTok
- **BeautifulSoup**: Web scraping

### Utilities
- **python-dotenv**: Environment management
- **requests**: HTTP requests
- **feedparser**: RSS feed parsing
- **colorama**: Terminal colors
- **schedule**: Task scheduling

## Capabilities

### Video Generation
- ✅ Text-based videos with effects
- ✅ Image slideshow videos
- ✅ Caption/subtitle overlay
- ✅ Platform-specific formatting
- ✅ Custom templates
- ✅ Transition effects
- ⚠️ AI voice-over (requires OpenAI API)
- ⚠️ Stock footage integration (can be added)

### Platform Support
- ✅ YouTube (full support)
- ✅ Instagram (Reels, posts, stories)
- ⚠️ TikTok (browser automation)
- ⚠️ Twitter (basic support)
- ❌ Facebook (can be added)
- ❌ LinkedIn (can be added)

### Content Discovery
- ✅ Google Trends
- ✅ Reddit trending
- ⚠️ YouTube trending (requires API key)
- ⚠️ Twitter trending (requires API key)

## Use Cases

### 1. Content Creator Automation
Automatically create and post daily content based on trending topics.

### 2. News Channel
Generate quick news videos from trending stories.

### 3. Educational Content
Create explainer videos on trending topics.

### 4. Marketing Campaigns
Automated social media presence for brands.

### 5. Meme/Entertainment
Generate trending meme compilations.

## Performance Metrics

### Video Generation
- Time: ~30-60 seconds per video
- Output: MP4, H.264 codec
- Quality: 1080p or 4K capable

### Upload Speed
- YouTube: ~2-5 minutes (depends on video size)
- Instagram: ~1-2 minutes
- TikTok: ~3-5 minutes (manual approval)

### Resource Usage
- Memory: ~500MB - 2GB (during video generation)
- CPU: High during rendering, low during idle
- Storage: ~100MB per video

## Limitations

1. **TikTok Upload**: Requires browser automation or Creator API approval
2. **Rate Limits**: Instagram has strict rate limits
3. **Content Quality**: Generated videos are template-based (not AI-powered by default)
4. **Music**: No background music included (copyright issues)
5. **API Costs**: YouTube and TikTok APIs have quotas

## Future Enhancements

### High Priority
- [ ] Web dashboard for monitoring
- [ ] GPT-4 integration for better content generation
- [ ] Automated thumbnail generation
- [ ] Voice-over generation

### Medium Priority
- [ ] A/B testing for titles and captions
- [ ] Analytics dashboard
- [ ] Multi-account support per platform
- [ ] Advanced video templates

### Low Priority
- [ ] Facebook integration
- [ ] LinkedIn integration
- [ ] Webhook notifications
- [ ] Mobile app

## Security Considerations

### Credentials Management
- Environment variables for all secrets
- No hardcoded credentials
- Session persistence for re-authentication
- Credential rotation support

### API Safety
- Rate limiting implementation
- Error handling and retries
- Quota monitoring
- Authentication token refresh

### Best Practices
- Use dedicated accounts for automation
- Enable 2FA where supported
- Regular credential rotation
- Monitor for unauthorized access

## Cost Analysis

### Free Tier
- Google Trends: Free
- Reddit API: Free
- Video Generation: Free (local)

### Paid Services
- YouTube API: Free quota (10,000 units/day)
- Instagram: Free (using unofficial API)
- TikTok Creator API: Free (requires approval)
- OpenAI API: $0.002 - $0.03 per request (optional)

### Infrastructure
- Server: $5-20/month (VPS)
- Storage: ~1GB per 10 videos
- Bandwidth: Depends on video size

## Performance Optimization

### Video Generation
```python
# Use lower resolution for testing
specs = {"width": 720, "height": 480}

# Reduce FPS
specs["fps"] = 24  # Instead of 30

# Use simpler templates
style = "minimal"
```

### Parallel Processing
```python
# Generate for multiple platforms simultaneously
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(generate_video, topic, platform)
               for platform in platforms]
```

### Caching
```python
# Cache trending data
trending_cache = {}
cache_duration = 3600  # 1 hour

if time.time() - trending_cache.get('timestamp', 0) < cache_duration:
    trends = trending_cache['data']
else:
    trends = fetch_trending_topics()
    trending_cache = {'data': trends, 'timestamp': time.time()}
```

## Deployment Options

### 1. Local Machine
```bash
python3 agent.py --mode continuous
```

### 2. Cron Job
```bash
0 */6 * * * cd /path/to/agent && python3 agent.py --mode once
```

### 3. Systemd Service
```ini
[Unit]
Description=Social Media Agent

[Service]
ExecStart=/usr/bin/python3 /path/to/agent.py --mode continuous
Restart=always

[Install]
WantedBy=multi-user.target
```

### 4. Docker Container
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python3", "agent.py", "--mode", "continuous"]
```

### 5. Cloud Platforms
- AWS EC2: $5-20/month
- Google Cloud Compute: $5-20/month
- DigitalOcean Droplet: $5-10/month
- Heroku: $7-25/month

## Maintenance

### Daily Tasks
- Check logs for errors
- Monitor upload success rate
- Verify video quality

### Weekly Tasks
- Review trending topics selection
- Update video templates
- Check API quotas

### Monthly Tasks
- Rotate credentials
- Update dependencies
- Review analytics
- Optimize performance

## Support & Resources

### Documentation
- README.md: Complete documentation
- QUICKSTART.md: Quick setup guide
- Code comments: Inline documentation

### Community
- GitHub Issues: Bug reports and features
- Discussions: General questions
- Wiki: Additional guides and tutorials

### External Resources
- [YouTube Data API Docs](https://developers.google.com/youtube/v3)
- [Instagram API Docs](https://developers.facebook.com/docs/instagram)
- [TikTok Developers](https://developers.tiktok.com/)
- [MoviePy Documentation](https://zulko.github.io/moviepy/)

## License

MIT License - Free for personal and commercial use.

## Credits

Built for content creators who want to automate their social media presence while maintaining quality and relevance.

---

**Version**: 1.0.0
**Last Updated**: November 2024
**Author**: Social Media Agent Project
