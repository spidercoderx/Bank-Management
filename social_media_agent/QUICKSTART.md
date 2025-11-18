# Quick Start Guide

Get your Social Media Agent up and running in 5 minutes!

## Step 1: Run Setup Script

```bash
cd social_media_agent
chmod +x setup.sh
./setup.sh
```

## Step 2: Configure Credentials

Edit `config/.env`:

```bash
nano config/.env
```

Minimum configuration for testing:

```env
# Leave these empty for basic testing
OPENAI_API_KEY=

# For Instagram (optional)
INSTAGRAM_USERNAME=your_username
INSTAGRAM_PASSWORD=your_password

# For YouTube (requires setup)
# Download credentials from Google Cloud Console
# and save as config/youtube_credentials.json

# Agent settings
AUTO_POST=false  # Set to false for testing
TARGET_PLATFORMS=youtube
VIDEO_DURATION=30
```

## Step 3: Test Configuration

```bash
python3 agent.py --config-status
```

You should see which platforms are configured.

## Step 4: Generate Your First Video

```bash
python3 agent.py --mode once
```

This will:
1. Find trending topics
2. Generate a video
3. Save it to `output/` directory

## Step 5: Upload to Social Media

Once you're happy with the generated videos, enable auto-posting:

1. Edit `config/.env`:
   ```env
   AUTO_POST=true
   ```

2. Run again:
   ```bash
   python3 agent.py --mode once
   ```

## Example Output

```
============================================================
SOCIAL MEDIA AGENT - Configuration Status
============================================================

API Keys & Credentials:
  OpenAI API:        ✗ Missing
  YouTube:           ✓ Configured
  Instagram:         ✓ Configured
  TikTok:            ✗ Missing
  Twitter:           ✗ Missing

Agent Settings:
  Check Interval:    Every 6 hours
  Videos Per Run:    1
  Video Style:       modern
  Video Duration:    60 seconds
  Auto Post:         Disabled

Target Platforms:
  ✓ YouTube
  ✓ Instagram
  ✗ TikTok

============================================================

Discovering trending topics...
Found 10 trending topics
Selected topic: AI Technology Trends 2024 (score: 75)

============================================================
Processing for YOUTUBE
============================================================
Generating video for youtube: AI Technology Trends 2024
Video generated successfully: output/AI_Technology_Trends_2024_youtube_modern.mp4

============================================================
Upload Results:
  YOUTUBE: ✓ SUCCESS
  INSTAGRAM: ✓ SUCCESS
============================================================
```

## Common Commands

```bash
# Check configuration
python3 agent.py --config-status

# Run once
python3 agent.py --mode once

# Run continuously (every N hours)
python3 agent.py --mode continuous

# Test video generation module
python3 modules/video_generator.py

# Test trending analyzer
python3 modules/trending_analyzer.py
```

## Quick Tips

1. **Start Simple**: Test with AUTO_POST=false first
2. **One Platform**: Configure one platform at a time
3. **Short Videos**: Start with 30-second videos for testing
4. **Monitor Logs**: Check `logs/agent.log` for issues
5. **Test Uploads**: Manually verify videos before enabling auto-post

## Platform-Specific Quick Setup

### YouTube (Easiest)

1. Go to https://console.cloud.google.com/
2. Create project → Enable YouTube Data API v3
3. Create OAuth2 credentials → Download JSON
4. Save as `config/youtube_credentials.json`
5. Run agent - it will open browser for authorization

### Instagram (Medium)

1. Create a dedicated Instagram account (recommended)
2. Add credentials to `.env`
3. First run will save session
4. Be careful with rate limits

### TikTok (Advanced)

1. Browser automation approach:
   - Add credentials to `.env`
   - Agent will open browser for login
   - Manual approval required for uploads

2. API approach (business accounts only):
   - Apply at https://developers.tiktok.com/
   - Wait for approval
   - Add API credentials to `.env`

## Troubleshooting

### "FFmpeg not found"
```bash
# Ubuntu/Debian
sudo apt-get install ffmpeg

# macOS
brew install ffmpeg
```

### "No module named 'moviepy'"
```bash
pip3 install -r requirements.txt
```

### "YouTube authentication failed"
- Delete `config/youtube_token.pickle`
- Re-run the agent
- Complete OAuth flow in browser

### "Instagram login error"
- Disable 2FA temporarily
- Use app-specific password if 2FA is required
- Don't run too frequently

## Next Steps

1. Read the full [README.md](README.md)
2. Customize video templates in `modules/video_generator.py`
3. Add your own assets to `assets/` directory
4. Set up cron job for automatic runs
5. Monitor performance in `logs/agent.log`

## Need Help?

- Check [README.md](README.md) for detailed documentation
- Review logs in `logs/agent.log`
- Test individual modules to isolate issues

Happy content creating! 🎥
