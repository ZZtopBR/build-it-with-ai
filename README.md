# Build it with your AI: business automations, do it yourself

Five automations we run every day at [TrustForge](https://t-forge.net), written so that you can build them for your business or for your clients, with your own AI assistant guiding you step by step.

Each guide answers four questions before any code:
1. **Who uses this in the market** and what it solves for the business.
2. **What you need to have** (accounts, hosting, cost).
3. **Step by step**, with the mistakes we made so you don't.
4. **A block for your AI:** paste it into your assistant and it walks you through, one step at a time, never asking for your passwords in the chat.

| # | Guide | Who it is for | What it solves |
|---|---|---|---|
| 01 | [Post while your PC sleeps](guides/diy-01-post-while-your-pc-sleeps.md) | Agencies, social media managers, local businesses, creators | Scheduled posts that go out with the computer off, on hosting you already pay for, never twice |
| 02 | [One video, five networks, zero rejects](guides/diy-02-one-video-five-networks.md) | Marketing teams, agencies, e-commerce, video editors | One export standard and a checker that refuses the file before Instagram, Facebook, LinkedIn, X or TikTok do |
| 03 | [Your bills, read by a robot](guides/diy-03-bills-read-by-a-robot.md) | Small business back office, accountants, property managers | Due dates and amounts read from invoices in your inbox, locked PDFs included, with a fake-invoice check |
| 04 | [Know when your automations die](guides/diy-04-know-when-automations-die.md) | Online stores, teams running bots and integrations, agencies | A heartbeat board and one push when something stops, before your customer notices |
| 05 | [The token that dies in silence](guides/diy-05-the-token-that-dies-in-silence.md) | Agencies, dev shops, IT and security teams | An inventory of keys, tokens, certificates and domains with dates, so nothing expires unnoticed |

**Em português:**

| # | Guia | Para quem | O que resolve |
|---|---|---|---|
| 06 | [Um estúdio de vídeo grátis no seu PC](guides/pt/diy-06-estudio-de-video-gratis.md) | Pequenas empresas, agências, social medias, criadores que não querem aparecer | Cinco ferramentas grátis e de código aberto (Stable Diffusion XL, WanGP, Chatterbox pt-BR, Whisper, FFmpeg) fazendo vídeo curto animado e narrado no seu Windows |
| 07 | [Servidor do Google para o seu app, sem susto na fatura](guides/pt/diy-07-servidor-google.md) | Pequenas empresas, consultorias e freelancers que entregam app para cliente | Firebase em quatro passos: plano sem custo, login e banco de dados, regras para cada usuário ver só o que é dele, e teto de gasto com corte automático antes do plano pago |
| 08 | [O ambiente para entregar app Android, no seu PC](guides/pt/diy-08-ambiente-app-android.md) | Consultorias, freelancers e pequenas empresas que querem app próprio | Git, Android Studio, Flutter e uma IA que roda comandos, conferidos pelo flutter doctor, num Windows que compila de primeira |

## Start here
1. Read [docs/SETUP.md](docs/SETUP.md): what to have on your machine before any guide (about 15 minutes).
2. Pick the guide whose "Who uses this in the market" matches your business or your client.
3. Read it once, top to bottom.
4. Copy the block under "For the AI that will guide you" into your assistant (Claude, ChatGPT, Gemini or a coding agent).
5. Answer its first question: who this is for and what it must solve.
6. Go one step at a time. Secrets stay in your keychain or on your server, typed by you.

Using a coding agent that reads the repository? Point it at [AGENTS.md](AGENTS.md).

## Rules we follow (and you should too)
- Nothing posts, pays, sends or deletes without your explicit "yes".
- Secrets are names on a list, never values in a chat, a log or a screenshot.
- A result that is unclear is checked by a person, never retried by a robot.
- Every number in these guides comes from our own runs or from the provider's documentation. Providers change their rules: each guide tells your AI to check the current official page.

## Repository layout
```
guides/     the guides in English (DIY 01 to 05)
guides/pt/  guides in Portuguese (DIY 06 to 08)
docs/       SETUP.md: what to install before you start
AGENTS.md   instructions for an AI agent that guides a person through a guide
scripts/    check_guides.py: checks that every guide keeps the required sections
```

## License
MIT. See [LICENSE](LICENSE). Use the guides for your own business or for paying clients.

---
Built at TrustForge Solutions: https://t-forge.net · Instagram [@tforge.solutions](https://www.instagram.com/tforge.solutions/) · TikTok [@trustforge.solutions](https://www.tiktok.com/@trustforge.solutions) · X [@trustforgesol](https://x.com/trustforgesol)
