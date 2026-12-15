# DIY 05: The token that dies in silence

## What you will build
One inventory of every key, token, password and certificate your automations depend on: what it does, where the secret lives, when it expires, whether it renews by itself, and who has to click to renew it. Ten days before the end, it turns yellow.

## Who uses this in the market
- **Agencies and dev shops** holding integrations for many clients (Meta, Google, LinkedIn, payment APIs).
- **IT and security teams** that need a secrets inventory for audits and handovers.
- **Software integrators** whose product breaks when a customer's token expires.
- **Any company** whose website certificate or domain renewal is "someone's job".

**What it solves:** outages from expired tokens, certificates and domains; secrets scattered in chats; chaos when the person who set things up leaves.
**Sold as a service:** an access inventory and renewal calendar delivered with every integration.

## Why it works
Integrations do not die on the day you build them. They die 60 days later, at night, when a token expires and nothing warns you. Our LinkedIn posting token lasts 60 days and does not renew by itself. Now it sits on a list with its date.

## What you need to have
- A spreadsheet or a JSON file. That's it to start.
- Later: the health board from DIY 04, so the list shows up next to everything else.

## How it works
```
inventory.json --> today's date --> green / yellow (<= 10 days) / red (expired)
                                      |
                       renewal steps written on the line itself
```

## Step by step
1. **Find every secret:** each API, each login your scripts reuse, each hosting key, the TLS certificate, the domain. Write the name, never the value.
2. **Where it lives:** OS keychain, a server file with permission 600 outside the web root, or the provider's panel. Never in code, logs or chat.
3. **Expiry facts, from the provider, not from memory.** Examples we met: a LinkedIn access token for posting lasts 60 days with no refresh; a TikTok access token lasts 24 hours and renews with a refresh token that has its own end (check `refresh_expires_in`; ours said 180 days in sandbox); a Facebook Page token made from a long-lived user token does not expire while it stays valid; a Google OAuth app left in "Testing" issues refresh tokens that stop after 7 days.
4. **Renewal on the line:** the exact command or page, and who clicks ("owner logs in and presses Allow").
5. **Warn early:** yellow at 10 days, red when expired, push once (DIY 04).
6. **Rules for reading developer portals:** read only the part you need and filter the output before it hits the screen. We once printed a sandbox client secret while reading a whole portal page; filter words like secret, token, key and long runs of letters and digits. If a secret is exposed, rotating it is the owner's call, in the portal.

## Where it goes wrong (our own errors)
- **A date nobody updates:** when you renew, change the date on the list in the same minute.
- **"Revoke it, it's broken":** one failing call is not a dead token. Check before revoking; the same client may serve other tools.
- **Secrets in screenshots and logs:** tools should show "saved", never the value.

## For the AI that will guide you
```text
You are helping me build an inventory of the keys and tokens my automations use, with expiry dates.
Rules:
0. First ask me who this is for (my own business or a client) and what it must solve for them; adapt every step to that use.
1. Never ask me to paste any secret value. We write names, places and dates only.
2. Every expiry rule must come from the provider's current documentation or from the token response
   I read on my own machine; tell me the source of each date.
3. When we read a developer portal, read only the element we need and filter output for secret-looking strings.
4. One line at a time; wait for my "done".
Steps: list every integration -> name each secret and where it lives -> expiry and renewal facts with source ->
renewal steps and who clicks -> yellow at 10 days -> connect to my health board.
Done when: every integration has a line with a date (or "does not expire", with a source) and a renewal step.
```

## Template to copy
```json
[
  {"id": "linkedin_post", "does": "post on my profile", "lives_in": "server file 600",
   "expires": "YYYY-MM-DD", "renews_by_itself": false, "warn_days": 10,
   "renew": "owner logs in to the app page and presses Allow", "source": "token response, expires_in"}
]
```

---
Part of [build-it-with-ai](https://github.com/ZZtopBR/build-it-with-ai) (MIT license). Built at TrustForge Solutions: https://t-forge.net
