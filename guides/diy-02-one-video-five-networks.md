# DIY 02: One video, five networks, zero rejects

## What you will build
A pre-flight check for every post: one encoding profile, one cover, one caption per network, and a script that refuses the file before the network does.

## Who uses this in the market
- **Marketing teams** turning one video into a post for every channel.
- **Agencies delivering content packs:** one master file, five exports, same day.
- **E-commerce and product teams** posting product clips on several networks at once.
- **Video editors and freelancers** paid per delivery, who lose hours to re-uploads.

**What it solves:** rejected uploads, cropped edges, blank thumbnails, broken captions and rework after posting.
**Sold as a service:** a delivery standard (profile, cover, captions, checker) installed in the client's content workflow.

## Why it works
Each network breaks in its own way. Facebook Reels stop at 90 seconds. Instagram photos want 4:5. On the X API, a post with a link costs about 13 times a post without one. We wrote every rule down once and let a script check them.

## What you need to have
- FFmpeg and FFprobe installed.
- Python 3 with Pillow (for images).
- Your accounts on the networks you use.

## The rules (what we use today)
| Network | Video | Photo / carousel | Caption | Do not |
|---|---|---|---|---|
| Instagram | Reels 9:16; Meta accepts 3 s to 15 min (we keep 20 to 60 s) | 4:5, 1080x1350, JPEG; carousel 2 to 10 | up to 2,200 characters, 30 hashtags | expect links in captions to be clickable |
| Facebook Page | Reels 9:16, 3 to 90 s | 4:5 to 1.91:1; up to 10 in one post | no practical limit | post a 2-minute video as a Reel |
| LinkedIn | vertical or horizontal 16:9; a light copy if the file is big | 3:4 to 1.91:1; carousel up to 20 | up to 3,000; hook in the first 3 lines | use Unicode bold; write file names ending in ".md" (they turn into links) |
| X | 9:16; we keep it under 140 s (the usual cap without a subscription; check yours) | 16:9, 1600x900; up to 4 per post | 280; a link counts as 23 | reply to yourself with the link (cost and reach) |
| TikTok | 9:16, 1080p | video only (in our flow) | up to 2,200; no "@" in automated captions | try more than once a day after a failure |

Always check the network's current help page; these change.

## Step by step
1. **One encoding profile, never changed:** 1080x1920, H.264 High, yuv420p, 30 fps constant, AAC 48 kHz stereo (a silent track if there is no sound), index at the front, no edit list.
2. **Cover:** a 1080x1920 PNG named `cover_<topic>_<lang>.png`. Burn it into the first 6 frames (0.2 s at 30 fps), because TikTok, X and LinkedIn show the start of the video. On Instagram and Facebook, also send it as the official cover.
3. **Check frame by frame:** a contact sheet with one frame every 10. Nothing cut at the edges; nothing important in the top or bottom 250 px.
4. **One caption file per network** (`caption_instagram.txt`, `caption_x.txt` and so on), UTF-8.
5. **Pre-flight:** run the checker on the video and on each caption. If it says no, fix the file, not the rule.
6. **Post everything at the same time** from one queue (DIY 01), so all networks share the same code and time.

## Where it goes wrong (our own errors)
- **Two edit lists** after burning the cover: the fix was ending the FFmpeg command with `-use_editlist 0`.
- **LinkedIn refused an 18 MB single upload;** a 6.4 MB copy went through.
- **"@" in a TikTok caption** confused the upload screen. Write the handle without it.

## For the AI that will guide you
```text
You are helping me prepare one video for Instagram, Facebook, LinkedIn, X and TikTok without rejects.
Rules:
0. First ask me who this is for (my own business or a client) and what it must solve for them; adapt every step to that use.
1. One step at a time; wait for my "done" and the command output.
2. Use FFmpeg/FFprobe and Python only on my machine; nothing is uploaded until I say "post".
3. Check every rule against the network's current official help page and tell me if a number changed.
4. Show me the contact sheet and each caption before we move on.
Steps: encode with the fixed profile -> burn the cover into the first 6 frames -> verify zero edit lists ->
contact sheet -> captions per network -> run the pre-flight checker -> fix what it refuses.
Done when: the checker passes for all five networks and I have approved the sheet and the captions.
```

## Template to copy
```text
ffmpeg -i in.mp4 -loop 1 -t 1 -i cover.png -filter_complex "[1:v]scale=1080:1920,format=yuv420p[c];[0:v][c]overlay=0:0:enable='lt(t,0.2)'[v]" -map "[v]" -map 0:a -c:a copy -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -r 30 -movflags +faststart+negative_cts_offsets -use_editlist 0 out.mp4
```
```python
import json, subprocess
def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)
v = next(s for s in probe("out.mp4")["streams"] if s["codec_type"] == "video")
assert (v["width"], v["height"]) == (1080, 1920), "not 9:16 1080x1920"
```

---
Part of [build-it-with-ai](https://github.com/ZZtopBR/build-it-with-ai) (MIT license). Built at TrustForge Solutions: https://t-forge.net
