# stavrobot-plugin-resend

Send outgoing emails via [Resend](https://resend.com).

## What it does

Gives Stavrobot a `send_email` tool so it can compose and send first-reach outbound messages on your behalf.

## Installation

Tell Stavrobot:

> Install the plugin at `https://github.com/stavrobot/plugin-resend`

Then configure it with two values:

| Key | Description |
|-----|-------------|
| `api_key` | Your Resend API key — create one at [resend.com/api-keys](https://resend.com/api-keys) |
| `from_email` | The sender address shown on outgoing mail (e.g. `You <you@yourdomain.com>`). The domain must be verified in your Resend account. |

## Requirements

- A [Resend](https://resend.com) account (free tier works)
- A verified sending domain in Resend
