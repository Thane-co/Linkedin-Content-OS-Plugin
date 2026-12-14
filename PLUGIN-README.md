# LinkedIn Content Kit

Write LinkedIn posts that sound like you, aimed at the buyer you want, built on your own
stories and numbers. Version 0.3.0.

## Start here

1. In Cowork, work in the LinkedIn folder this plugin came in (the LinkedIn folder on your
   Desktop). Select the same folder every time; your brand profile is saved inside it.
2. Say: **"Set up my LinkedIn brand."**
3. Claude shows you what's ready and what's missing, reads your LinkedIn and website, then
   interviews you one question at a time. Say "what's missing?" or "what can I do?" any time
   to see where you are.

Setup goes in this order: your profile, a few of your own posts, your voice, your ideal
buyer, your positioning, then your stories. **Your voice is the only must-have.** If you
want to post this week, do the 10 minute quick voice first and fill in the rest later.

## What each piece unlocks

| Once you have | You can |
|---|---|
| Your voice | Write the 8 reach post types, Perspective, Edutainment and One-liner posts |
| + your ideal buyer (ICP) | Write Proof (trust) posts about your own work |
| + your offer | Write Promo posts (including client results) and Roast offer posts |
| + a free resource you can send | Write Lead magnet posts |
| + positioning and stories | Get post ideas planned across every stage |
| Profile, ICP, positioning, voice | Rewrite your LinkedIn profile and company Page |

If a skill needs something you haven't set up, it tells you in one line, builds just that
piece with you, then goes back to your post.

## Then write

Just say what you want. Claude picks the right kind of post:

- **Reach new people (top of funnel):** contrarian, explainer, how-to, meme, news breakdown,
  relatable mirror, resource list, surprising number.
- **Middle of funnel, two goals.** Pick the goal first.
  - **Make them relate to you:** **Perspective**, a real moment and what it says about what
    you value: the Rebuild, the Confession or the Stance. **Edutainment**, a bad habit taught
    as a playful mock diagnosis. **One-liner**, a single deadpan line.
  - **Make them trust you:** **Proof**, your own work: the Post-Mortem (a mistake, then the
    fix), the Playbook (the framework you run) or the Mirror (the cycle your reader is stuck
    in, decoded).
  - Every middle-of-funnel post runs on the **Story Spine**: Moment, Mess, Real Block, Turn,
    Callback. It ends with a statement or one question, never an ask.
- **Bottom of funnel, one goal: the next step.** One question decides it: when they say yes,
  what do they get?
  - **Something free:** **Lead magnet** (a resource for a comment keyword) or **Roast offer**
    (a free critique of their own work).
  - **Your offer:** **Promo**, opened with a result (a client's win), the doubt (the
    objection you always hear) or the news (a launch or opening).
  - Every bottom-of-funnel post runs on the **Result Spine**: Result, Before, Fix, Receipts,
    Door. It has exactly one door.
- **Visuals:** **Infographic**, turns a post into a 4:5 graphic in your colors and font,
  picked from 10 proven layouts (or built from a sample you like), saved as a PNG ready to
  post, and as a GIF if you want one.

Try: "Give me 10 post ideas." "Write a post about <idea>." "I have a client story." "Help me
sell my program." "Give me hooks for this post." "Grade this post."

## Every draft, checked before you see it

You don't have to ask. Every post goes through the same finish line:

1. It's cleaned of AI-sounding words and patterns (your own words in your voice file stay).
2. You get **5 hooks**, and each one passes the hook rules for that kind of post.
3. A checker counts the hard limits (line lengths, length, formatting).
4. It's graded check by check, fixed and graded again, up to 3 rounds.
5. Anything new and real you mentioned (a moment, a number, a quote) is offered for your
   story bank, so your material keeps growing.

Then tell Claude what you liked or didn't. It goes into your feedback log, and the next
drafts get closer to your taste.

## What's inside

| Skill | What it does | Needs |
|---|---|---|
| linkedin-setup | Builds your brand profile, shows what's unlocked | Nothing |
| voice-fingerprint | Builds a detailed voice file from your chats, comments and transcripts | Nothing |
| icp-profile | Studies real buyers on LinkedIn to build your ICP | An Apify account |
| buyer-language-miner | Pulls your buyers' exact words from calls, proposals and reviews | Your buyer material |
| linkedin-post-orchestrator | The front door: picks the right post type, plans ideas | Voice |
| linkedin-tofu-* (8 skills) | Writes one reach post type each | Voice |
| linkedin-mofu-perspective | Writes a Perspective (relate) post | Voice |
| linkedin-mofu-proof | Writes a Proof (trust) post about your own work | Voice, ICP |
| linkedin-bofu-promo | Writes a Promo (your offer) post, including client results | Voice, ICP, offer |
| linkedin-mofu-edutainment | Writes an Edutainment (mock diagnosis) post | Voice |
| linkedin-mofu-oneliner | Writes a One-liner post | Voice |
| linkedin-bofu-roast-offer | Writes a Roast offer post | Voice, ICP, offer |
| linkedin-bofu-lead-magnet | Writes a Lead magnet post | Voice, profile, a free resource |
| linkedin-infographic | Makes an infographic in your brand, exports a PNG | Nothing (asks for your brand once) |
| linkedin-hook-writer | Writes and judges hooks | Voice |
| linkedin-anti-ai-pass | Removes AI-sounding words and patterns | Nothing |
| linkedin-post-grader | Grades a post check by check | Nothing (voice for the voice check) |
| linkedin-profile-audit | Scores your LinkedIn profile and lists what to fix | Profile |
| linkedin-profile-optimizer | Rewrites your profile around your goal | Profile, ICP, positioning, voice |
| linkedin-company-page-optimizer | Rewrites your company Page | Profile, ICP, positioning |
| templatizing-content-patterns | Turns posts you admire into reusable templates | Nothing |

## Your files

Your brand profile is a folder called `linkedin-brand` with plain text files you can open and
edit: profile, voice, ICP, positioning, story bank, writing samples and feedback. Nothing is
invented: if a fact isn't in your story bank, Claude leaves a placeholder for you to fill.
