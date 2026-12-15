# DIY 04: Know when your automations die

## What you will build
One screen that says, in green, yellow or red, whether each of your automations is alive, plus a push on your phone when something changes. Not every five minutes: only when it matters.

## Who uses this in the market
- **Online stores:** order sync, stock updates and payment notifications that must not stop.
- **Companies running bots and integrations** (CRM to ERP, chatbots, lead forms, RPA).
- **Agencies and freelancers** who maintain automations for clients and need to know before the client does.
- **Small IT teams** that want a heartbeat board without a heavy monitoring stack.

**What it solves:** failures discovered days later by a customer; lost leads and orders; alert fatigue.
**Sold as a service:** a health board added to every automation delivered, with a monthly check.

## Why it works
Automations fail quietly. A script stops, a login drops, a token expires, and you find out days later. A heartbeat flips that: every job says "I'm alive"; the server notices the silence, even when the thing that died is the reporter itself.

## What you need to have
- A server you control (the same one from DIY 01 works).
- A way to push to your phone. We use Firebase Cloud Messaging with a small app; any push service works.
- Your automations, each able to send one small message.

## How it works
```
each job / your PC --(every 5 min: name, status, time)--> server
server: last_seen + thresholds --> green / yellow / red --> screen
                         state changed? --> push to phone (once per issue per day)
```

## Step by step
1. **List what must be alive:** each job, each login, each key, each integration. One line each, with the maximum silence it may have (5 min for a loop, 24 h for a daily job).
2. **Heartbeat:** every job sends name, status and time. The PC sends one bundle every 5 minutes with all its jobs.
3. **The server judges, not the job:** green if seen within the limit, yellow when close, red when the limit passed or the job reported an error. If the PC itself goes quiet, everything it reports turns red.
4. **Push only on change:** green to red, red to green. The same red issue pushes at most once a day.
5. **Groups:** keep lines by area (publishing, readings, keys, PC) so the screen fits a phone.
6. **Every red line says what to do:** "open the browser and log in", "send the key again", "nothing: it retries in 30 min".
7. **Log everything:** each change with its time. A weekly count shows what breaks most.

## Where it goes wrong (our own errors)
- **Alert fatigue:** pushing every check made us ignore the phone. Push only changes.
- **A red line with no action** is noise. Write the action next to it.
- **The reporter can die too:** if only the job says "I failed", a dead job says nothing. Judge by silence on the server.

## For the AI that will guide you
```text
You are guiding me to build a health board with heartbeats and phone pushes for my automations.
Rules:
0. First ask me who this is for (my own business or a client) and what it must solve for them; adapt every step to that use.
1. One step at a time; wait for my "done" and the output.
2. Never ask for keys or service-account files in this chat; I place them on the server myself (permission 600).
3. Start with my list of things that must be alive; do not invent items.
4. Push only on state change, and at most once a day for the same issue.
Steps: list items with max silence -> heartbeat endpoint -> PC bundle every 5 min -> server-side judging
(green/yellow/red) -> push on change -> action text on each red line -> log and weekly count.
Done when: I stop one job on purpose and my phone tells me within the limit, with what to do.
```

## Template to copy
```json
{"from": "pc", "at": 1765800000, "items": [
  {"name": "publisher", "status": "ok"},
  {"name": "inbox-reader", "status": "error", "detail": "login required"}
]}
```
```php
<?php
function color(int $lastSeen, int $maxSilence, string $status): string {
    $age = time() - $lastSeen;
    if ($status === 'error' || $age > $maxSilence) return 'red';
    if ($age > $maxSilence * 0.8) return 'yellow';
    return 'green';
}
```

---
Part of [build-it-with-ai](https://github.com/ZZtopBR/build-it-with-ai) (MIT license). Built at TrustForge Solutions: https://t-forge.net
