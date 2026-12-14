# Voice fingerprint

Builds your `voice.md`: one file that teaches any AI to write like you, not like AI.

You upload your own words (WhatsApp chats, call transcripts, voice notes, LinkedIn comments,
posts and DMs, quick emails). The skill keeps only your lines, counts your real habits (which
emoji, where, how often, how long your sentences are, the phrases you repeat, how you laugh
in text, how you open and close), compares how you talk with how you write, and turns all of
it into rules backed by your own quotes.

Then it tests itself: a blind test where you spot which lines are fake, and a test post on a
topic you choose. Whatever gave the fakes away becomes a new rule.

## Install

**claude.ai** (Pro, Max, Team or Enterprise): Settings, Capabilities, turn on Code
execution and Skills. Then Skills, Upload skill, and choose this folder as a `.zip`.

**Claude Code**: unzip this folder to `~/.claude/skills/voice-fingerprint/`. Needs Python 3.

## Use

Start a new chat and say:

> Create my voice file.

Claude asks four quick questions, shows you what to upload and how to export it, then does
the rest. Plan 30 to 45 minutes, most of it Claude working.

## What you get

`voice.md`, with: your voice in one line, core traits with proof, your numbers per channel,
rhythm rules, emoji and punctuation habits, a phrase bank to reuse word for word, a never
list, how you argue and explain, what to carry from your speech into your writing, channel
settings for posts, comments, DMs and email, your stories and opinions, a before/after
example, a pre-publish checklist and a change log.

Add it to a Claude Project (or attach it to any chat) and say "Follow voice.md".

## Good to know

- **Talk more than you type.** Calls and voice notes give the best results. No recordings?
  Claude gives you five prompts for a 10-minute voice memo.
- **Other people's messages are dropped** before analysis and never quoted.
- **Posts written with AI or a ghostwriter are left out.** Claude will ask which ones are
  yours.
- **Best results when you use it**: give the AI a voice note or rough notes on the topic,
  not just a topic. The file shapes your words. It cannot invent your opinions.
- **Update it** every few months with new material. Say "Update my voice file" and upload
  your current `voice.md` with the new material.
