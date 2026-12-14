#!/usr/bin/env node
// Fetch one person's LinkedIn profile photo with the Apify actor harvestapi/linkedin-profile-scraper
// and save it for the infographic footer.
//
// Usage:
//   node scripts/fetch-avatar.mjs <https://www.linkedin.com/in/slug/> [--out linkedin-brand/avatar.jpg] [--raw <file.json>]
//
// Prints only the saved path on success (avatar.png if LinkedIn serves a PNG). Everything else goes to stderr.
// --raw also writes the actor's output, for debugging the field name.
// Token: the APIFY_TOKEN env var, else ~/.config/icp-profile/apify_token. Never printed.
// Cost: one profile, a fraction of a cent paid to Apify. No dependencies, Node 18+.
// Exit codes: 1 usage, 2 no token, 3 actor failed, 4 no photo on the profile, 5 download failed.

import { existsSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { dirname, extname, join, resolve } from 'node:path'
import { homedir } from 'node:os'

const ACTOR = 'harvestapi~linkedin-profile-scraper'
const TOKEN_FILE = join(homedir(), '.config', 'icp-profile', 'apify_token')

const argv = process.argv.slice(2)
const flag = (name, def) => {
  const i = argv.indexOf(`--${name}`)
  return i === -1 ? def : argv[i + 1]
}
const url = argv.find((a, i) => !a.startsWith('--') && !argv[i - 1]?.startsWith('--'))
if (!url || !/linkedin\.com\/in\//.test(url)) {
  console.error('Usage: node scripts/fetch-avatar.mjs <https://www.linkedin.com/in/slug/> [--out linkedin-brand/avatar.jpg]')
  process.exit(1)
}
let out = resolve(flag('out', 'linkedin-brand/avatar.jpg'))
const raw = flag('raw')

function token() {
  if (process.env.APIFY_TOKEN?.trim()) return process.env.APIFY_TOKEN.trim()
  if (existsSync(TOKEN_FILE)) {
    const t = readFileSync(TOKEN_FILE, 'utf8').trim()
    if (t) return t
  }
  console.error(`No Apify token. Set APIFY_TOKEN or save it as one line in ${TOKEN_FILE}`)
  process.exit(2)
}
const TOKEN = token()

// One profile finishes well inside the 300 second limit of the run-sync endpoint.
let rows
try {
  const res = await fetch(`https://api.apify.com/v2/acts/${ACTOR}/run-sync-get-dataset-items?clean=true`, {
    method: 'POST',
    headers: { 'content-type': 'application/json', authorization: `Bearer ${TOKEN}` },
    body: JSON.stringify({ queries: [url], profileScraperMode: 'Profile details no email ($4 per 1k)' }),
    signal: AbortSignal.timeout(310_000),
  })
  if (!res.ok) throw new Error(`actor returned ${res.status}: ${(await res.text()).slice(0, 200)}`)
  rows = await res.json()
} catch (err) {
  console.error(`Apify run failed: ${err.message}`)
  process.exit(3)
}
if (raw) writeFileSync(raw, JSON.stringify(rows, null, 2))
const p = Array.isArray(rows) ? rows[0] : null
if (!p) {
  console.error('Apify returned no profile. Check the URL is a public profile.')
  process.exit(3)
}

// The actor puts the photo in profilePicture { url, sizes: [{ url, width, height }] }.
// Older outputs used photo or pictureUrl, so check those, then any licdn image URL.
function pick(obj) {
  const pic = obj.profilePicture
  if (pic && typeof pic === 'object') {
    const sizes = Array.isArray(pic.sizes) ? [...pic.sizes].sort((a, b) => (b.width || 0) - (a.width || 0)) : []
    if (sizes[0]?.url) return sizes[0].url
    if (pic.url) return pic.url
  }
  for (const k of ['profilePicture', 'photo', 'pictureUrl', 'profilePictureUrl', 'avatar']) {
    if (typeof obj[k] === 'string' && /^https?:/.test(obj[k])) return obj[k]
  }
  let found = null
  const walk = (v, key = '') => {
    if (found || v == null) return
    if (typeof v === 'string') {
      if (/picture|photo|avatar/i.test(key) && /^https:\/\/media\.licdn\.com\//.test(v)) found = v
    } else if (typeof v === 'object') {
      for (const [k, x] of Object.entries(v)) {
        if (/cover|background|banner/i.test(k)) continue
        walk(x, /picture|photo|avatar/i.test(k) ? k : key)
      }
    }
  }
  walk(obj)
  return found
}
const photoUrl = pick(p)
if (!photoUrl) {
  console.error('No profile photo found on this profile. Ask the person to drop their photo in the chat or folder.')
  process.exit(4)
}

try {
  const img = await fetch(photoUrl, { signal: AbortSignal.timeout(30_000) })
  if (!img.ok) throw new Error(`status ${img.status}`)
  const buf = Buffer.from(await img.arrayBuffer())
  if (buf.length < 500) throw new Error('file too small to be a photo')
  // LinkedIn serves JPEG or PNG. Keep the extension honest so every viewer opens it.
  const ext = buf[0] === 0x89 && buf[1] === 0x50 ? '.png' : buf[0] === 0xff && buf[1] === 0xd8 ? '.jpg' : null
  if (ext && extname(out).toLowerCase() !== ext && !(ext === '.jpg' && /\.jpe?g$/i.test(out))) {
    out = out.slice(0, out.length - extname(out).length) + ext
  }
  mkdirSync(dirname(out), { recursive: true })
  writeFileSync(out, buf)
} catch (err) {
  console.error(`Photo download failed: ${err.message}`)
  process.exit(5)
}
console.log(out)
