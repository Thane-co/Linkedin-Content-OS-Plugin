# Wireframe pool

Ten starter layouts from proven high-engagement LinkedIn infographics. Each one is layout
only: grey boxes, named text slots, and CSS variables for brand. Every file is a locked
1080x1350 (4:5) canvas with the same footer bar (avatar, name, CTA, 110px tall) at the
bottom. The `.png` next to each `.html` is a grey preview.

Conventions in every file:
- Text slots: `data-slot="<name>"` plus `data-max="<max chars>"`. Never exceed `data-max`.
- GIF order: `data-reveal="<n>"`, 1 appears first. The header and footer have no
  `data-reveal` and stay visible in every frame.
- Brand: only `--bg --surface --ink --muted --accent --accent-2 --accent-3 --hairline
  --radius --font --label-font`. Override them in `:root`; do not hardcode colors.
- Flexing a count: delete or duplicate the repeating block and renumber its slots and
  `data-reveal` values so they stay in reading order.

| id | layout name | best for (content shape) | good post types | slots (counts and max chars) |
|---|---|---|---|---|
| `numbered-list-2col` | Numbered list, two columns | 8 to 14 parallel items, optionally split into 2 audience groups | resource-list, tool roundup, free-course list | title 40, subtitle 70, 2 optional group labels 24, items 8 to 14 (default 12): title 28, body 60 |
| `versus-columns` | Versus columns | A vs B, two options judged on the same 3 to 5 criteria | contrarian, explainer, "this not that" | title 30, subtitle 70, per side: name 16, tag 30, rows 3 to 5 (default 4): label 20, body 110 |
| `pipeline-plus-layer` | Pipeline with support layer | numbered steps in a fixed order plus the supporting pieces underneath | how-to, news-breakdown of a process or launch | title 44, panel title 36, panel sub 60, 2 entry boxes (24 / 36), steps 4 to 6 (default 5): title 16, body 40, loop note 40, layer title 50, layer items 3 to 4: title 18, body 44, closing line 44 |
| `swap-rows` | Swap rows (old to new) | 6 to 10 one-for-one replacements, before/after per row | news-breakdown, tool roundup, contrarian | from label 8, to label 8, title 30, rows 6 to 10 (default 10): from 18, category 14, to 18 |
| `components-and-step-grid` | Components row plus step grid | 3 to 5 building blocks, then 6 or 9 numbered build steps | how-to, explainer, complete-guide | eyebrow 30, title 44, 2 section titles 32, components 3 to 5: name 12, tag 14, body 70, steps 6 or 9: title 22, 2 points 32, banner 70 |
| `stack-compare` | Stack compare (short vs tall) | before/after where "after" has many more layers than people expect | surprising-number, contrarian, proof | title 36, left label 14, right label 14, left blocks 2 to 3: 12, right layers 8 to 13 (default 12): 26 |
| `vertical-timeline` | Vertical timeline roadmap | 5 to 8 numbered steps or levels in sequence, with a final payoff step | how-to, roadmap, career path | eyebrow 36, title 30, subtitle 64, steps 5 to 8 (default 7): name 26, keywords 60, outcome 50, final label 36 / title 20 / body 80, strip note 44, 3 chips 10 |
| `nested-layers` | Nested layers | 5 to 8 concepts where each lives inside the previous one | explainer, "X vs Y vs Z are not the same" | title 36, subtitle 64, layers 5 to 8 (default 7): name 30, note 22, 1 to 3 core examples 14 |
| `layer-stack-with-rails` | Layer stack with side rails | 4 to 5 stacked layers of one system, plus inputs and outputs on the sides | explainer, how-to, architecture breakdown | title 34, subtitle 72, layers 4 to 5: name 24, role 20, body 80, note 50, 2 optional rails: title 16, tag 18, 4 items 16, loop steps 5: 12 |
| `bento-explainer` | Bento explainer | one new idea: the old problem, the definition, 3 to 4 steps, why it matters, a quote | explainer, news-breakdown, contrarian | eyebrow 32, title 30, tagline 56, problem heading 30 + 3 to 5 steps 12 + note 90, definition heading 30 + 3 stages 10 + note 90, steps 3 to 4: title 22, 2 points 34, reasons heading 30 + 2 to 3 reasons (18 / 60), quote source 24, quote 80 |

## How to pick

1. Match the content shape first: parallel items, A vs B, sequence, nesting, layers, or one new idea.
2. Then match the item count to the slot range; never cram past the max or pad below the min.
3. Then use post type to break a tie (for example a resource-list favors `numbered-list-2col`).
4. If two layouts still fit, choose the one with fewer words per slot; mobile legibility wins.
5. If nothing fits, pick the closest shape and flex counts rather than inventing a new layout.
