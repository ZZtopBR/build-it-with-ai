# DIY 01: Post while your PC sleeps

## What you will build
Your own post scheduler, running on the web hosting you already pay for. You drop a video, a caption and a time; the server publishes it to Instagram and Facebook at that time, even with your computer off.

## Who uses this in the market
- **Social media managers and small agencies** running several client pages: a week of posts scheduled on infrastructure they control, without paying a scheduling tool per profile.
- **Local businesses** (restaurants, clinics, shops) that want posts out at peak hours, when nobody is at the computer.
- **Creators and personal brands** publishing the same video to Instagram and Facebook on a fixed calendar.
- **Companies with data rules** that want the content queue and its history on their own server.

**What it solves:** posts that never go out because a laptop was closed; duplicate posts after a timeout; one more monthly subscription; no record of what went out and when.
**Sold as a service:** setup on the client's own hosting and Meta app, plus monthly support.

## Why it works
A scheduler on your desktop dies with your desktop. One morning our PC went down and the scheduled post never left. We moved the queue to the server: request at 17:41, our own scheduler live at 18:22.

## What you need to have
- A Facebook Page linked to an Instagram professional account.
- A Meta developer app with the content-publishing permissions for your own accounts, and a long-lived Page access token.
- Web hosting with PHP 8 or newer, SQLite (PDO) and cron jobs, plus a domain with HTTPS. Meta downloads your video from a public https address.
- A computer to send the posts from (any OS with Python or curl).
- Cost: the hosting you already have. The Meta API itself has no fee.

## How it works
```
your PC --(https + key)--> queue endpoint --> SQLite (posts, sends, log)
                                                  ^
                          cron, every minute -----+--> publisher --> Meta Graph API
                                                                       |
                                     link of the post <----------------+
```

## Step by step
1. **Two folders.** The public one (`api/`) holds only the PHP entry points. The private one, outside the web root, holds the database, the uploaded videos and the secrets. Nothing private inside `public_html`.
2. **Three tables.** `posts` (code, time, status), `sends` (post, network, state, attempts, link) and `log`.
3. **A door for your PC.** One endpoint that accepts video, caption and time. It checks a key. The key lives in your computer's keychain; the server keeps only its hash.
4. **A clock.** A cron job runs the publisher every minute (or every 5, depending on your host). Each run takes the sends that are due, one per network at a time.
5. **Publish to Instagram Reels:** create a media container (type REELS, public video address, caption), wait until its status is finished, then publish it and read the permalink. **Facebook Reels:** the Page video-reels flow (start, upload, finish).
6. **Never post twice.** Write "about to publish" in the database before the call. If the answer is unclear, mark the send as *uncertain* and never retry it by itself. You check the network and decide.
7. **Late posts go out spaced.** If the server was down, do not fire everything at once. We wait 2 hours per network after its last post.
8. **Test mode.** A flag that does every step except the final publish call. Use it for every new kind of post.
9. **Deploying without breaking it.** Some hosts wipe `public_html` on deploy. Your package must carry the full `api/` folder; the data lives outside and survives.

## Where it goes wrong (our own errors)
- **"database is locked":** a half-read SQLite query stayed open while the script talked to the internet. Close every read right away.
- **Video rejected:** the MP4 had an edit list. Encode with `-movflags +faststart+negative_cts_offsets -use_editlist 0` (DIY 02).
- **Meta asked us to slow down:** count your API calls per hour and set the rhythm of each reader by hand.

## For the AI that will guide you
Copy this block into your AI assistant, then answer its questions.

```text
You are guiding me to build my own post scheduler on my web hosting (PHP 8 + SQLite + cron),
publishing Instagram Reels and Facebook Reels through the official Meta Graph API.
Rules:
0. First ask me who this is for (my own business or a client) and what it must solve for them; adapt every step to that use.
1. One step at a time. Say what the step does, give me the file or command, wait for my "done" and the output.
2. Never ask me to paste a password, token or key in this chat. I type secrets into my own keychain
   or into a server file with permission 600, outside the web root.
3. Before anything that publishes, show me exactly what will be posted, where and when, and wait for my "yes".
4. After each step, give me one check and tell me what a good result looks like.
5. If a publish result is unclear, mark it uncertain and stop. Never retry a publish on your own.
6. Use the current official Meta documentation for endpoints and permissions; tell me which page you used.
Steps: folders (public api/, private data/) -> tables -> PC endpoint with key -> cron job ->
publisher in test mode -> one real post to my own account -> late-post spacing -> deploy package check.
Done when: a post scheduled from my PC goes out at the right time with my PC turned off,
and the database shows its link.
```

## Template to copy
```sql
CREATE TABLE posts (id INTEGER PRIMARY KEY, code TEXT UNIQUE, due_at INTEGER, status TEXT, test INTEGER DEFAULT 0);
CREATE TABLE sends (id INTEGER PRIMARY KEY, post_id INTEGER, network TEXT, state TEXT DEFAULT 'waiting',
                    attempts INTEGER DEFAULT 0, link TEXT, updated_at INTEGER);
CREATE TABLE log (at INTEGER, send_id INTEGER, event TEXT, detail TEXT);
```
```text
* * * * * php /home/YOUR_USER/public_html/api/cron.php
```

---
Part of [build-it-with-ai](https://github.com/ZZtopBR/build-it-with-ai) (MIT license). Built at TrustForge Solutions: https://t-forge.net
