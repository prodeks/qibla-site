---
app: Tariq
bundle_id: com.quranapp.ios
version: 1.53.0 (215)
platform: iOS
observed_on: iPhone 14 Pro, iOS 27.0.1, English UI
observed_date: 2026-12-22
account_state: free plan, no sign-in, fresh install
method: black-box walkthrough (no source code, no network capture)
screenshots: shots/NNN-*.jpg
---

# Tariq app spec (for agents)

## 0. How to read this file

- `[036]` is evidence: open `shots/036-*.jpg`.
- No tag = observed on the device.
- `(inferred)` = a conclusion, not seen directly. Do not treat it as fact.
- `(unknown)` = not tested. Do not guess; see section 12.
- Quoted strings are exact UI copy.
- `screen_id`, placement and entity names are **defined by this file**. The app's internal names are unknown.
- Section 11 lists defects. If you rebuild the app, do not copy them.
- Access: `free`, `premium` (opens a paywall), `partial` (part is free), `starred_free` (shows the Premium star but works on the free plan).

## 1. Summary

Tariq shows one Quran verse at a time on a full-screen root (`home`). Six other areas open from it as cards: tools, reading, daily actions, themes, profile and the paywall. There is no tab bar, no sign-in and no account screen. Revenue is one Premium subscription, sold through 3 paywall designs and 23 placements.

## 2. Navigation graph

```yaml
launch_first: [onboarding, paywall_a, paywall_b, streak_overlay, jasmine_quiz, home]
launch_cold: home            # last verse kept, no paywall in the first 10 s [136]
home:
  mosque_button: tools
  diamond_button: paywall_c
  profile_button: profile
  book_button: reading
  daily_tasks_pill: daily_actions
  palette_button: themes
  swipe_up: next_verse       # swipe left if scroll direction is Horizontal
  share_button: ios_share_sheet
  heart_button_or_double_tap: like_verse
  sparkle_button: verse_explanation
  daily_limit_reached: daily_limit_card
tools: {tasbih: tasbih, qibla: qibla, prayer_tutorial: paywall_c, quiz: quiz, ablutions: paywall_c}
quiz: {play_now: quiz_question, locked_theme: alert_coming_soon}
reading: {quran: surah_list, hadith: paywall_c, tafsir: paywall_c, duas: paywall_c, sirah: paywall_c, islamic_stories: paywall_c}
surah_list: {surah: surah_reader, resume_card: surah_reader}
daily_actions: {adjust_prayer_times: prayer_times, location_banner: EXTERNAL_ios_settings}
themes: {free_theme: apply, locked_theme: paywall_c, unlock_all: paywall_c, gear: appearance_editor}
profile:
  upgrade_now: paywall_c
  liked_ayahs: liked_ayahs
  my_prayer_plan: paywall_c
  scrolling_mode: paywall_c
  reciter: paywall_c
  prayer_times: prayer_times
  reading_topics: reading_topics
  lockscreen_widget: paywall_c
  home_screen_widget: paywall_c
  verse_frequency: paywall_c
  language: language_list
  jasmines_help: jasmine_tour
  contact_us: alert_error    # defect B02
  access_code: access_code
  privacy_policy: EXTERNAL (inferred)
  terms_of_use: EXTERNAL (inferred)
reading_topics: {other_topic: paywall_c, icon_toggle: paywall_c}
```

Closing rules:

| From | Gesture or control | Goes to |
|---|---|---|
| any card | back arrow or pull down | parent |
| `surah_list` | back arrow | `home` (skips `reading`) |
| `surah_reader` | pull down on the title bar only | `surah_list` |
| `paywall_a` | X | `paywall_b` |
| `paywall_b` | X | `streak_overlay`, then `home` |
| `paywall_c` from tools | X | `tools` |
| `paywall_c` from the daily limit card | X | `daily_limit_card` |
| `paywall_c` from anywhere else | X | `home` |

## 3. Onboarding

A progress bar and a back chevron show on most steps. Continue is disabled until a choice is made, unless noted.

| # | Step | Content | Skip | Shot |
|---|---|---|---|---|
| 1 | Welcome | "Start". "By continuing, you agree to our Terms of Use" | no | [001] |
| 2 | Intro | "Your routine, step by step": Discover the daily ayah / Complete your good deeds / Nurture your spirituality | - | [002] |
| 3 | Tracking prompt | iOS ATT prompt, over step 4 | system | [003] |
| 4 | Source | TikTok, Instagram, Facebook, App Store, Friends / Family | no | [004] |
| 5 | Interstitial | "Let's get to know you" | - | [005] |
| 6 | Age | 17 or under, 18–21, 22–24, 25–34, 35–44, 45–54, 55 or over | "I'd rather not say" | [006] |
| 7 | Name | text field | no | [007,008] |
| 8 | Quran familiarity | I know the Quran well / I read it frequently / I read it sometimes / I am just getting started | no | [009] |
| 9 | Faith | I am still finding my path / I am developing my relationship with Allah / I practice my faith regularly / My faith is central to my life | no | [010] |
| 10 | Prayers per day | 0, 1, 2, 3, 4, 5 | no | [011] |
| 11 | Improve (multi-select) | Build the habit of praying / Get closer to Allah / Read the Holy Quran regularly / Be more consistent in my faith / Deepen my knowledge of Islam / Overcome my doubts | no | [012] |
| 12 | Goal (free text) | "Save goal" | "Maybe later" | [013] |
| 13 | Reminders | toggles: Prayer Notifications, Daily Reminders (both off). "Enable notifications" | "Maybe later" | [014,016] |
| 14 | Notification prompt | iOS prompt, only if at least one toggle is on | system | [017] |
| 15 | Verse display | Translation only (default, "Recommended") / Arabic with translation and transliteration / Arabic with translation / Arabic only | - | [015] |
| 16 | Theme | 6 backgrounds, none selected. "Confirm" works with no selection. "Included in your free trial" | - | [018] |
| 17 | Widget promo | Lock Screen widget. No back button | - | [019] |
| 18 | Social proof | "97% of users feel an improvement in just 30 days", reviews. "Start my journey" (not a purchase here) | - | [020] |
| 19 | Transition | "Let's go!", confetti | - | [021] |
| 20 | Loader | percent + 5 checklist items, "Salam Aleykum {name}" | - | [022] |
| 21 | `paywall_a` | section 8 | X (late) | [023-027] |
| 22 | `paywall_b` | section 8 | X (late) | [028,029] |
| 23 | Streak overlay | "First day of your streak" | - | [030] |
| 24 | Jasmine quiz | "Let's go" / "Maybe later" | yes | [031-035] |

The progress bar jumps two steps before 6 and before 11: conditional steps may exist (inferred).

Jasmine quiz: 5 questions, 3 answers each. Wrong = orange on the choice and green on the correct answer. Auto-advances. The result shows "N OUT OF 5". The app says that the answers now select the Home verses.

1. How many obligatory prayers does a Muslim perform each day? Three / **Five** / Seven
2. A wudu question. Correct: **Washing the face**
3. Which prophet raised the Kaaba together with his son Ismail? **Ibrahim** / Nuh / Musa
4. Which prophet is mentioned by name most often in the Quran? Ibrahim / **Musa** / Isa
5. Which prayer is performed just after sunset? Fajr / Isha / **Maghrib**

## 4. Screens

### `home` [036,037]
- Layout: mosque (top left), diamond with red dot and profile (top right); verse, reference, then share / heart / sparkle (centre); book (bottom left), "Daily Tasks" pill with red dot (bottom centre), palette (bottom right).
- Hint "Swipe up for another ayah"; it disappears after several swipes.
- Reference format: `— Al-Baqarah, The Cow 2:152`.
- Swipe down does not go back to an earlier verse.
- Long verses show as an unmarked excerpt unless "Show Full Verses" is on.
- Like: heart turns red, no toast. Share: iOS sheet with a PNG; the title is a UUID [134].

### `daily_limit_card` [137]
- Trigger: free-plan verse quota used. Exact quota `(unknown)`; between about 10 and 22 verses.
- Copy: "Daily limit reached", countdown `HH:MM:SS` to local midnight, "Come back later or go Premium for unlimited access.", "Reading, tools, profile, daily actions & themes are still available.", "Go Premium".
- The six navigation controls stay active. No counter shows before the limit.

### `verse_explanation` [038,039] - partial
- AI text, tag "Premium feature", loads in about 5 s. The free plan sees 2 lines; the rest is blurred under "Go Premium".

### `tools` [044] - free
Tasbih, Qibla, Prayer Tutorial (premium), Quiz, Ablutions (Wudu) (premium).

### `tasbih` [045-050] - free
- Phrases: SubhanAllah (default), Alhamdulillah, Allahu Akbar. Targets: 33 (default), 99, 100. "Reset".
- Tap the ring to count. At the target: "Complete!", confetti, more taps ignored.
- A change of phrase or target, or leaving the screen, resets state with no warning. Nothing persists.

### `qibla` [051,052,139] - free
- First open: iOS location prompt.
- Denied: message only, no Settings link, no manual city.
- Granted: dial N/E/S/W, gold arrow, "Kaaba" label at the top, "Rotate your device until the arrow points up". No degrees, distance, calibration or accuracy hint. Taps do nothing. Bearing checked: correct within 1°.
- Aligned state `(unknown)`.

### `quiz` [055-060] - free, time-gated
- 50 themes, one unlocks each day. Counter "1/50". Theme 2 showed a countdown to about 24 h after install (inferred).
- Theme 1 has 9 questions. Answer state: explanation + "Continue". Results screen `(unknown)`.
- Locked theme alert: "Coming soon", "This theme unlocks on day {n}. A new theme is waiting for you every day.", OK. No upsell.

### `reading` [061,062] - partial
Quran (free); Hadith, Tafsir, Duas, Sirah, Islamic Stories (premium).

### `surah_list` [064-066,071] - free
- 114 rows: number, transliteration, English name, Arabic name, ayah count. Counter "{n} of 114 Surahs".
- Search matches list spelling, English name and number. "cow" = 1 result; "baqarah" = 0 results and a blank screen.
- A bookmark adds a "RESUME" card: surah, ayah, play, trash.

### `rating_card` [067]
Shows once, over the first surah opened: "Do you like the Tariq app?" "Yes, I love it!" (system review, inferred; not tapped) / "Not really" (closes it, no feedback form).

### `surah_reader` [068-070,072] - free
- Header (number, names, ayah count, Meccan/Medinan), basmala banner (none for surah 9), one card for each verse: Arabic, transliteration, translation, bookmark.
- No audio, next-surah control or back button.

### `daily_actions` [073,074,080,125] - free
- Weekly Progress (M-S), "Total: {n}", "Streak: {n}".
- Good Deed for Today: one item, "Hold to complete". Effect `(unknown)`.
- Daily Prayers: Fajr, Dhuhr, Asr, Maghrib, Isha with time and checkbox; "{n}/5 completed". A tick does not change Total or Streak.
- "Tasks reset in" counts down to local midnight.
- No location: Mecca times and the banner "Location unavailable — times shown for Mecca. Tap to enable location." With location: local times, no banner.
- Menstruation Mode on: prayers are grey, "Paused", "Menstruation mode is on: prayers are lifted for now." The good deed stays active.

### `prayer_times` [075-079] - free
- Entry: `daily_actions` > "Adjust prayer times", or `profile` > Prayer times. Changes apply at once.
- Today's times, with `city · method · Asr school` when location is on.
- Asr: Automatic (default) / Standard (shadow = 1x) / Hanafi (shadow = 2x).
- Manual adjustment: ± 1 min for each prayer. No cap found up to +41.
- Calculation method: Automatic (default) or one of 22 (section 6).
- High latitude: Angle based (default, "Recommended") / Middle of the night / One seventh of the night.

### `themes` [081-083] - partial
51 themes in 3 columns: 4 free (white, black = default, green, mosque sunset), 47 premium, 1 of them "ANIMATED". A free theme applies at once [084]. "Unlock all". Gear opens `appearance_editor`.

### `appearance_editor` [087-096] - free
- Live preview. X discards with no confirmation. "Done" saves (inferred; not tapped).
- Text tab: font, size slider, bold / italic / underline, alignment, colour (none + 44 swatches), reset.
- Background tab: Toggle Ayah Card (enables Card Border and Card Shadow), 4 visibility toggles, scroll direction Vertical (default) / Horizontal, reset.

### `profile` [097-100,112,121-127]

| Row | Access | Notes |
|---|---|---|
| Upgrade Now | premium | |
| Liked Ayahs | free | count |
| My Prayer Plan, Scrolling Mode, Reciter | premium | content unknown |
| Prayer times | free | |
| Reading Topics | partial | no star on the row |
| Lockscreen Widget, Home Screen Widget | premium | |
| Verse frequency | premium | value "One verse a day" |
| Your Name + Save | free | Save not tapped |
| Language | free | 13 (section 6) |
| Prayer Notifications, Daily Reminders | free | need the iOS notification permission |
| Show Arabic Text, Show Transliteration, Show Translation, Show Verse Name, Show Full Verses | free | default: off, off, on, on, off |
| Toggle Ayah Card (+ Card Border, Card Shadow) | starred_free | default off |
| Text Style, Alignment, Scroll Direction | starred_free | default regular, centre, vertical |
| Font, Text Size, Text Color | starred, lists open | value change not tested here |
| Menstruation Mode (women) | free | default off |
| Privacy Policy, Terms of Use | external (inferred) | not opened |
| Jasmine's Help | free | 7-step tour over `home` |
| Contact Us | broken | B02 |
| I have an access code | free | |

### `liked_ayahs` [109,131] - free
"{n} ayahs saved". Card: Arabic, transliteration, full translation, X (removes at once, no undo). Empty state: "No liked ayahs yet".

### `reading_topics` [114] - partial
Wheel. "Basic" is free and selected. "Guidance" and "Faith" are the only other names seen. Tap, swipe or the toggle "Show the selected topic icon on the main screen" opens `paywall_c`.

### `access_code` [128]
"Access my account", "Enter the code from the email you received after subscribing.", format `TQ-XXXX-XXXX`. Continue is disabled while empty. Validation `(unknown)`.

### `jasmine_tour` [101-108]
Bee mascot. Yes / No, then 7 tips; tap anywhere to continue: explanations, reading menu, customise, prayer tools, teaser, Lock Screen widget, where to find help.

## 5. Entities (inferred from the UI)

```yaml
Verse: {surah: 1..114, ayah: int, arabic, transliteration, translation, excerpt, liked: bool, bookmarked: bool}
Surah: {number, name_transliterated, name_english, name_arabic, ayah_count, revelation: Meccan|Medinan}
UserProfile: {name, age_range?, source, familiarity, faith, prayers_per_day: 0..5, improve_goals: [], goal_text?}
DisplaySettings: {show_arabic, show_transliteration, show_translation, show_verse_name, show_full_verses, card, card_border, card_shadow, font, text_size, bold, italic, underline, alignment, scroll_direction, text_color, theme_id}
PrayerSettings: {asr: automatic|standard|hanafi, method, high_latitude, offsets_min: {fajr, dhuhr, asr, maghrib, isha}, menstruation_mode: bool}
DailyState: {date, prayers_done: [], good_deed_done: bool, verses_seen: int, streak: int, total: int}
QuizTheme: {day: 1..50, title, question_count, unlocked: bool}
Entitlement: {premium: bool, plan?: annual|monthly|weekly, exit_offer_seen: bool}
```

## 6. Fixed lists

**Calculation methods** (Fajr / Isha): Muslim World League 18°/17°; Islamic Society of North America 15°/15°; Musulmans de France (ex-UOIF) 12°/12°; Moonsighting Committee Worldwide (no angles shown); University of Islamic Sciences, Karachi 18°/18°; Diyanet İşleri Başkanlığı 18°/17°; Egyptian General Authority of Survey 19.5°/17.5°; Umm Al-Qura, Makkah 18.5°/90 min; Kementerian Agama Republik Indonesia 20°/18°; Jabatan Kemajuan Islam Malaysia 20°/18°; Majlis Ugama Islam Singapura 20°/18°; Spiritual Administration of Muslims of Russia 16°/15°; Morocco 19°/17°; Algeria 18°/17°; Tunisia 18°/18°; Ministry of Awqaf, Jordan 18°/18°; Dubai 18.2°/18.2°; Kuwait 18°/17.5°; Qatar 18°/90 min; Gulf Region 19.5°/90 min; Comunidade Islâmica de Lisboa 18°/77 min; Institute of Geophysics, Tehran 17.7°/14°.

The app adds about 3 min to Dhuhr and 2 to 3 min to Maghrib compared with solar noon and sunset (inferred).

**Languages (13)** [119]**:** English, French, German, Arabic, Indonesian, Malay, Dutch, Spanish, Turkish, Italian, Russian, Swedish, Danish.

**Fonts (18):** System, Times New Roman, Georgia, Palatino (default), Courier New, Menlo, Futura, Gill Sans, Helvetica Neue, Baskerville, Didot, Optima, Verdana, Trebuchet MS, American Typewriter, Noteworthy, Chalkboard SE, Marker Felt.

**Text sizes:** Small 14, Normal 16 (default), Large 18, Very Large 20, Huge 24.

**Quiz themes by day:** 1 The Five Prayers, 2 Purity and Ablutions, 3 The Pillars of Islam, 4 The Prophets, 5 The Life of the Prophet, 6 Knowing the Quran, 7 Ramadan and Fasting, 8 The Pillars of Faith, 9 The Companions, 10 Women of Islam, 11 The pilgrimage, 12 Zakat and charity, 13 Everyday remembrance, 14 The names of Allah, 15 The angels, 16 The short surahs, 17 The holy places, 18 Good character, 19 Family and parents, 20 Lawful and unlawful, 21 The hijri calendar, 22 The Last Day, 23 Paradise and Hell, 24 The great battles, 25 Sunnah and hadith, 26 Sciences of the Quran, 27 Friday, 28 Travel and prayer, 29 Creation and animals, 30 Everyday Arabic words, 31 Ibrahim, 32 Musa and Pharaoh, 33 The story of Yusuf, 34 Isa and Maryam, 35 Supplications of the Quran, 36 The art of recitation, 37 Names of the surahs, 38 The four caliphs, 39 The great scholars, 40 Seeking knowledge, 41 Patience and trial, 42 Repentance, 43 Gratitude, 44 Diseases of the heart, 45 The tongue and speech, 46 Neighbours and community, 47 Work and trade, 48 The body and health, 49 Dress and modesty, 50 Raising children.

**Colours** (sampled from screenshots, approximate): background `#191A2E`, accent gold `#D4AF37`.

## 7. System permissions

| Permission | Trigger | If denied |
|---|---|---|
| Tracking (ATT) | onboarding step 3 | no visible effect |
| Notifications | onboarding step 14 | profile toggles show "Failed to schedule … Please check permissions.", OK only |
| Location | first open of `qibla` | `qibla` shows a message; prayer times use Mecca |

## 8. Paywalls

| ID | Plan | Price | Trial | Button | Default |
|---|---|---|---|---|---|
| `paywall_a` | Annual, labelled "Free / 7 Days" | $4.17/month, billed annually; no yearly total | 7 days | "Try for $0.00" | yes |
| `paywall_a` | Monthly | $9.99/month | none shown | "Start my journey" | |
| `paywall_b` | Annual, one-time offer | $2.08/month, billed annually; "-79% OFF"; no yearly total | none shown | "Start my journey" | yes |
| `paywall_c` | Annual | $49.99/year = $4.17/month; struck $119.88; "-80% OFF" | 7 days | "Start my free trial" | yes |
| `paywall_c` | Monthly | $9.99/month | none shown | "Continue" [041] | |
| `paywall_c` | Weekly | $6.99/week | none shown | "Continue" [042] | |

- `paywall_a`: trial-reminder toggle (default on), timeline (reminder one day before the charge), Free/Premium table, "4.8", "70,000+ members", Restore / Terms / Privacy. X absent at first, present about 50 s later.
- `paywall_b`: "One last offer, just for you", "You will not see this offer again." Not seen again after one cold launch. X appears within about 15 s.
- `paywall_c`: headline v1 "Want full access? Unlock Premium now"; v2 "Tired of reading the same verses? Unlock premium now." A spinner replaces X for about 4 to 5 s. No second offer after closing.
- `paywall_c` benefits: 5000+ exclusive Quranic verses, premium themes, reading mode, new lock screen widgets weekly, 100% ad-free experience. No ads were seen on the free plan.

## 9. Paywall placements (23)

| Placement | Trigger | Paywall | X returns to | Shot |
|---|---|---|---|---|
| `onboarding_complete` | loader ends | A | `paywall_b` | [023] |
| `onboarding_exit_offer` | X on paywall A | B | `home` | [028] |
| `home_diamond` | diamond | C v1 | `home` | [043] |
| `home_verse_explanation` | explanation > Go Premium | C v1 | `home` | [039,040] |
| `home_daily_limit` | limit card > Go Premium | C v1 | `daily_limit_card` | [137,138] |
| `tools_prayer_tutorial` | Prayer Tutorial | C v1 | `tools` | [053] |
| `tools_ablutions` | Ablutions (Wudu) | C v1 | `tools` | [054] |
| `reading_hadith` | Hadith | C v1 | `home` | [061] |
| `reading_tafsir` | Tafsir | C v1 | `home` | [061] |
| `reading_duas` | Duas | C v1 | `home` | [061] |
| `reading_sirah` | Sirah | C v1 | `home` | [062] |
| `reading_islamic_stories` | Islamic Stories | C v1 | `home` | [063] |
| `themes_locked_theme` | any locked theme | C v1 | `home` | [085] |
| `themes_unlock_all` | Unlock all | C v1 | `home` | [086] |
| `profile_upgrade_now` | Upgrade Now | C v1 | `home` | [097] |
| `profile_prayer_plan` | My Prayer Plan | C v1 | `home` | [110] |
| `profile_scrolling_mode` | Scrolling Mode | C v2 | `home` | [111] |
| `profile_reciter` | Reciter | C v1 | `home` | [097] |
| `profile_lockscreen_widget` | Lockscreen Widget | C v1 | `home` | [113] |
| `profile_homescreen_widget` | Home Screen Widget | C v1 | `home` | [112] |
| `profile_verse_frequency` | Verse frequency | C v1 | `home` | [112] |
| `topics_locked_topic` | tap or swipe to another topic | C v1 | `home` | [115] |
| `topics_icon_toggle` | topic icon toggle | C v2 | `home` | [116] |

Checked, no paywall: `app_launch` [136], `main_paywall_close` [138], `quiz_locked_theme` [058], `profile_style_settings` [122,123].

## 10. UI automation notes

- Coordinates are fractions of the screen (x, y) on an iPhone 14 Pro. Other devices differ.
- Icon buttons on `home` have no accessibility labels. The mosque button is not in the accessibility tree.

| Target on `home` | x | y |
|---|---|---|
| mosque | 0.097 | 0.105 |
| diamond | 0.771 | 0.105 |
| profile | 0.903 | 0.105 |
| book | 0.097 | 0.925 |
| Daily Tasks | 0.500 | 0.925 |
| palette | 0.903 | 0.925 |
| share / heart / sparkle | 0.348 / 0.500 / 0.653 | varies with verse length |

- The Jasmine overlay is one accessibility element; Yes and No are not separate.
- With the keyboard open, the first tap outside only closes it.
- Wait about 5 s for X on `paywall_c` before you close it.
- A pull-down on `home` level closes cards; a repeated pull-down can close more than one.
- **Never tap these without the user's approval:** "Try for $0.00", "Start my free trial", "Continue" on a paywall, "Start my journey" on `paywall_a` or `paywall_b`, Restore. "Start my journey" is safe only on onboarding step 18.

## 11. Known defects

Severity: H = blocks a task or misleads about money, M = wrong or confusing behaviour, L = polish.

| ID | Sev | Screen | Observed | Expected | Shot |
|---|---|---|---|---|---|
| B01 | H | `paywall_c` | "-80% OFF" on $49.99 vs $119.88 | 58% | [040] |
| B02 | H | `profile` | Contact Us: "Unable to open this link", no address | open mail or show the address | [129] |
| B03 | M | `home` | heart stays red after removal from Liked; double-tap then does not save | heart follows the liked state | [132,133] |
| B04 | M | `home` | excerpt of 2:186 has no ellipsis; other screens use another translation | mark excerpts, use one translation | [130,131,135] |
| B05 | M | `profile` | starred style rows work on the free plan | remove the star or gate them | [121-123] |
| B06 | M | `paywall_a` | table lists Daily actions and Custom themes as Premium only | match real access | [024,073,081] |
| B07 | M | `reading_topics` | no lock mark; a swipe opens the paywall | mark premium topics | [114-116] |
| B08 | M | `home` | no notice before the daily limit; earlier verses are lost | show the remaining count | [137] |
| B09 | M | `paywall_c` | X goes to `home` from reading, themes, profile, topics | return to the origin | [063,085,110] |
| B10 | M | all paywalls | X appears late | show X at once | [023,026,028,040] |
| B11 | H | `paywall_a`, `paywall_b` | "Start my journey" is also a free step in onboarding; no price beside it on A | clear purchase label with the price | [020,027,028] |
| B12 | H | `paywall_a` | no yearly total; trial timeline stays when Monthly is selected | show $49.99/year; hide the timeline | [023,027] |
| B13 | M | `profile` | permission error has only OK; A promises a reminder notification even if refused | link to Settings | [024,117,118] |
| B14 | M | `qibla` | dead end without location | Settings link or manual city | [052] |
| B15 | L | `qibla` | Kaaba image is a plain white square | show the Kaaba icon | [139] |
| B16 | M | `verse_explanation` | locked text is complete in the accessibility tree | do not expose locked text | [039] |
| B17 | M | `surah_list` | spelling used on Home gives 0 results; blank empty state | match spelling variants; add an empty state | [065] |
| B18 | L | onboarding 13 | Enable notifications with both toggles off continues silently | disable it or explain | [014] |
| B19 | M | `tasbih` | count lost on exit or change | persist or confirm | [047,048] |
| B20 | L | `home`, `appearance_editor` | all four text parts can be off | keep at least one on | [096,120] |
| B21 | L | `home` | buttons cover the hint on long verses; hint says "Swipe up" in horizontal mode | adapt layout and copy | [124,135] |
| B22 | M | `surah_reader` | basmala twice in surah 1, two translations | show it once | [068] |
| B23 | M | `surah_reader` | ignores "Translation only" | apply display settings | [015,068] |
| B24 | M | `surah_reader`, `surah_list` | no back button; list back arrow skips `reading` | standard back behaviour | [068,071] |
| B25 | L | `rating_card` | asks before the user reads anything | ask later | [067] |
| B26 | M | `home`, `jasmine_tour` | controls have no accessibility labels | label all controls | [036,101] |
| B27 | L | `access_code` | does not request a Latin keyboard | ASCII keyboard | [128] |
| B28 | L | onboarding 7 | Continue needs two taps with the keyboard open | one tap | [008] |
| B29 | L | `profile` | dark icons on dark rows | sufficient contrast | [097] |

## 12. Unknown

- All premium content, purchase, restore and Premium state.
- Exact daily verse quota and how verses are selected.
- `qibla` in the aligned state; notification content and delivery; widgets.
- Quiz results, good deed completion, streak and Total rules.
- Other reading topic names; result of "Yes, I love it!".
- Name Save, empty-name handling, access code validation, `appearance_editor` Done.
- UI in the 12 other languages, iPad, light mode, offline behaviour.
- Backend, analytics events, internal names.
