# John Color Reset Portal – Telegram Bot

A simple Telegram bot that greets the user by name and offers 5 menu
options. Every option — Reset, Travel, Migration, Other Issues, and Other
Process — leads into the same flow: pick a color, watch a short loading
animation, then tap **Shop Now** to open the website as a Mini App.

**The destination website URL is not in this code, in `.env`, or anywhere
in Python. It lives entirely in BotFather.** To change which site opens,
you edit it in BotFather — no code change, no redeploy, no restart.

## How this works: Direct Mini App Links

Telegram has a feature called a **Direct Mini App Link**:
`https://t.me/<your_bot_username>/<short_name>`. When a Telegram client
sees a link in this exact shape — including inside an ordinary inline
button, which is what this bot sends — it opens it as a Mini App, loading
whatever "Web App URL" is currently configured for that app in BotFather.

So the bot only ever needs to know two things, neither of which is a
website address:
- its own username (it asks Telegram for this automatically at startup)
- the app's **Short name** you chose in BotFather (`MINI_APP_SHORT_NAME` in `.env`)

The real destination — the actual website — is configured entirely on
Telegram's side.

**Trade-off to know about:** this uses a plain URL button (`url=...`),
not Telegram's `web_app=WebAppInfo(url=...)` field, because `WebAppInfo`
would require the destination URL to be written directly into the code —
exactly what we're avoiding. Telegram still opens the page as a full Mini
App experience either way; the difference is only in which API field
carries the link, not in what the user sees.

## One-time BotFather setup

1. Open **@BotFather** → `/newapp`.
2. Select your bot.
3. Fill in:
   - **Title** — shown above the Mini App (e.g. "Shop")
   - **Description** — short, one line
   - **Photo** — a 640×360 image (required)
   - **Web App URL** — **this is the actual destination website** — e.g.
     `https://www.mcttechnigeria.com.ng`. This is the one place the real
     URL lives.
   - **Short name** — a short slug, e.g. `shop`. Put this exact value in
     `.env` as `MINI_APP_SHORT_NAME`.

That's it — no domain allowlisting or `/setdomain` is needed for this.

## Changing the destination later

Go to **BotFather** → `/myapps` → select your bot → select the app →
edit **Web App URL**. The bot doesn't need to be restarted, redeployed, or
touched in any way — the next tap on "Shop Now" uses the new URL
immediately.

## Flow

```
/start
 └─ Hello {name}, Welcome to John Color Reset Portal
    ├─ Reset         ─┐
    ├─ Travel         │
    ├─ Migration       ├─→ Select your color (8 popular, 2/row,
    ├─ Other Issues    │     "Show all colors") [Cancel]
    └─ Other Process  ─┘       └─ tap a color →
                                   ▰▱▱▱▱▱▱▱▱▱ 0% → … → ▰▰▰▰▰▰▰▰▰▰ 100%  (~6s) [Cancel]
                                       └─ 🎉 Congratulations! → Shop Now
                                          (https://t.me/<bot>/<short_name>)
                                          [Back to Main Menu]
```

Cancel is available at every step (including mid-animation) and returns to
the main menu. Every menu option and every color lead to the exact same
Mini App link — whatever page BotFather currently points it at.

**Note on the loading bar:** it's a visual pause for pacing, not a claim
that anything is being verified or analyzed — it always completes and
always leads to the same "Congratulations" screen and shop link.

## Project structure

```
john_color_bot/
├── bot.py            # handlers, loading-bar animation + entry point
├── config.py         # loads/validates .env
├── keyboards.py      # inline keyboards + the Direct Mini App Link builder
├── colors.py         # the color catalog (edit here to add/remove colors)
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. **Create the bot** in Telegram via **@BotFather** → `/newbot` → copy the token.
2. **Create the Mini App** — see "One-time BotFather setup" above.
3. **Install**
   ```bash
   cd john_color_bot
   python -m venv .venv
   # Windows:  .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. **Configure**
   ```bash
   cp .env.example .env
   ```
   Set `BOT_TOKEN` and `MINI_APP_SHORT_NAME` (matching what you chose in
   BotFather). No website URL goes in this file.
5. **Run** — `python bot.py`, then open the bot in Telegram and press Start.

## Customising

- **Menu option labels**: edit `MAIN_OPTIONS` in `keyboards.py`. All five
  currently lead into the identical color-pick flow by design.
- **Colors**: edit the `COLORS` dict in `colors.py`. Set the second value to
  `True` for colors that should appear in the initial "Popular colors" screen.
- **Loading bar timing**: `LOADING_STEPS` and `LOADING_STEP_DELAY` in
  `bot.py` control the animation (default: 7 frames, 1 second apart, ~6
  seconds total).
- **Passing the picked color to the website**: Direct Mini App Links
  support `?startapp=<value>`, e.g.
  `https://t.me/<bot>/<short_name>?startapp=color_red`. Telegram passes
  that value to the page as `Telegram.WebApp.initDataUnsafe.start_param` —
  it does not change the Web App URL itself in BotFather, so the base
  destination still lives there. This isn't wired up yet (every color
  currently produces the same link with no parameter); ask if you want it
  added.

## Running in production

Long polling is used, so no webhook or open port is required. Keep it alive
with a process manager, e.g. systemd:

```ini
[Service]
WorkingDirectory=/opt/john_color_bot
ExecStart=/opt/john_color_bot/.venv/bin/python bot.py
Restart=always
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `Missing required environment variable: MINI_APP_SHORT_NAME` | Create `.env` from `.env.example` and set it to match the Short name you gave the app in BotFather. |
| `MINI_APP_SHORT_NAME must match...` | Short name must be lowercase letters/digits/underscores only, 3-32 characters — same rule BotFather enforces. |
| Shop Now button does nothing / blank page | The Web App URL set in BotFather (`/myapps`) needs a valid HTTPS cert and must not block iframe embedding (no `X-Frame-Options: DENY`, no `Content-Security-Policy: frame-ancestors` that excludes `https://web.telegram.org`). |
| Button opens Telegram but not the site | Double check `MINI_APP_SHORT_NAME` in `.env` exactly matches the Short name in BotFather — a mismatch sends people to a link that doesn't resolve to your app. |
| Cancel doesn't stop the loading bar | Make sure `concurrent_updates(True)` wasn't removed from `build_application()` in `bot.py` — it's what lets a Cancel tap interrupt an in-progress animation. |
