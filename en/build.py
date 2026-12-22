import glob,os,re,html
from PIL import Image
F={os.path.basename(p)[:3]:os.path.basename(p) for p in glob.glob('shots/*.jpg')}
e=html.escape
def S(ids):  # "041,042" -> links
    return ' '.join(f'<a class="s" href="#g{i}" data-s="{ids}">{i}</a>' for i in ids.split(','))
def rich(t): return re.sub(r'\[([\d,]+)\]',lambda m:S(m[1]),e(t,quote=False)).replace('**','')
# ---------- gallery ----------
G=[("Onboarding","From first launch to the first paywall. 18 screens, two system prompts.","""001|Welcome|One Start button. "By continuing, you agree to our Terms of Use".
002|Routine intro|Three value rows, Continue.
003|Tracking prompt|System prompt over the next question. Refused.
004|Where did you hear about us|Five sources. Continue is off until you choose.
005|Let's get to know you|Interstitial.
006|Age|Seven ranges, plus "I'd rather not say".
007|Name, empty|No skip option seen.
008|Name, filled|The first tap on Continue only closes the keyboard.
009|Quran familiarity|Four levels.
010|Faith|Four answers, no skip.
011|Prayers per day|0 to 5.
012|Goals|Six checkboxes. The progress bar jumps two steps.
013|Goal in your words|"Save goal" looks active while the field is empty.
014|Reminders, both off|Two toggles, Enable notifications, Maybe later.
015|Verse display|Four modes. "Translation only" is the default.
016|Reminders, one on|No system prompt at the toggle.
017|Notification prompt|Appears after Enable notifications. Refused.
018|Theme|Six backgrounds, no default. "Included in your free trial".
019|Lock Screen widget promo|No back button.
020|Social proof|"97% of users feel an improvement in just 30 days", no source.
021|Let's go|Transition with confetti.
022|Plan loader|Percentage and five steps."""),
("Paywalls","Three designs. The third one has 21 entry points.","""023|Paywall A, top|After onboarding. No X at first.
024|Paywall A, comparison|Trial dates, free and Premium table, 4.8 rating.
025|Paywall A, end|Reviews, Restore, Terms, Privacy.
026|Paywall A with X|The X is there about 50 seconds later.
027|Paywall A, monthly|"Start my journey". No price near the button.
028|Paywall B, last offer|Opens when A closes. $2.08 a month.
029|Paywall B with X|The X appears within about 15 seconds.
040|Paywall C, annual|Default plan. A spinner takes the place of the X.
041|Paywall C, monthly|The button changes to Continue.
042|Paywall C, weekly|$6.99 a week.
043|Paywall C, footer|Billing line, Restore, Terms, Privacy.
053|C from Prayer Tutorial|Tools hub.
054|C from Ablutions|Tools hub.
063|C from Islamic Stories|Reading hub.
085|C from a locked theme|Themes grid.
086|C from Unlock all|Themes grid.
110|C from My Prayer Plan|Profile.
111|C, second headline|"Tired of reading the same verses?" From Scrolling Mode.
113|C from Lockscreen Widget|Profile.
115|C from a reading topic|Reading Topics.
116|C from the topic icon toggle|Second headline again.
138|C from the daily limit|The X returns to the limit card."""),
("Home","One verse for each screen, five round buttons, one pill.","""030|First streak day|Animation over Home.
031|Jasmine says hello|Offer of five quick questions.
032|Intro quiz, question 1|Three answers.
033|Intro quiz, wrong|Orange on your choice, green on the correct one.
034|Intro quiz, right|Moves on automatically.
035|Intro quiz, result|4 out of 5. Correct count.
036|Home|The root screen.
037|Second verse|After a swipe up.
038|Explanation, loading|AI text, marked as a Premium feature.
039|Explanation, locked|Two lines, then blur.
084|Home, sunset theme|One of the four free themes.
120|Home, all text off|No verse and no warning.
124|Home, styled|Card, bold, right alignment, horizontal scroll.
130|Verse liked|Red heart, no message.
132|Heart out of date|The verse is no longer in Liked Ayahs.
134|Share|A PNG image with a UUID as its name.
135|Full verse|The buttons cover the swipe hint.
136|Cold launch|Home at once, no paywall.
137|Daily limit reached|Countdown to midnight, Go Premium."""),
("Tools for Prayer","Home, mosque button.","""044|Tools hub|Five tools, two with a star.
045|Tasbih|Three phrases, targets 33, 99 and 100.
046|Tasbih, complete|33 of 33. More taps do nothing.
047|Tasbih, target 99|The change sets the count to 0.
048|Tasbih, Alhamdulillah|The change sets the count to 0.
049|Tasbih, Allahu Akbar|Target 100.
050|Tasbih, fast taps|Six automated taps counted as three.
051|Location prompt|Refused. The map is covered on purpose.
052|Qibla without location|A message and no next step.
055|Quran Quiz|1 of 50 themes open.
056|Quiz themes, middle|Days 16 to 24.
057|Quiz themes, end|Days 44 to 50.
058|Locked quiz theme|"This theme unlocks on day 47."
059|Quiz question|Question 1 of 9.
060|Quiz answer|Explanation and Continue."""),
("Reading","Home, book button.","""061|Reading hub|Quran is free. The other tiles are Premium.
062|Reading hub, end|Six tiles in total.
064|Surah list|114 surahs, search, ayah counts.
065|Search with no result|"baqarah" finds nothing.
066|Search by English name|"cow" finds one surah.
067|Rating question|Covers the first surah you open.
068|Surah reader|The basmala shows twice in surah 1.
069|Surah reader, end|No next-surah control, no audio.
070|Bookmark on|Gold icon. Removed later.
071|Resume card|In the surah list, from the bookmark.
072|Surah 9|Correctly has no basmala banner."""),
("Daily Actions and prayer times","Home, Daily Tasks.","""073|Daily Actions|Week, totals, good deed, five prayers.
074|Prayers of the day|Mecca times. Reset at midnight.
080|One prayer done|1 of 5. Total and Streak stay 0.
125|Menstruation Mode on|"Prayers are lifted for now."
075|Prayer times|Today's times and Asr method.
076|Asr, Hanafi|16:08, correct.
077|Calculation methods|22 named methods and Automatic.
078|High latitude|Three rules.
079|Manual adjustment|+41 minutes gives 19:55, correct."""),
("Themes and appearance","Home, palette button.","""081|Themes|Four free themes.
082|Themes, middle|Locked photo themes.
083|Themes, end|51 in total, one animated.
087|Appearance, fonts|Live preview and size slider.
088|Appearance, style|Bold, italic, underline, alignment.
089|Appearance, color|None and 44 swatches.
090|Appearance, largest size|Preview only. Reset later.
091|Appearance, background|Card, visibility, scroll direction.
092|Appearance, card on|Border and shadow become active.
093|Appearance, visible parts|Four toggles.
094|Appearance, direction|Vertical or horizontal.
095|Appearance, all parts on|No paywall.
096|Appearance, empty card|No warning. Done stays active."""),
("Profile","Home, person button.","""097|Profile|Upgrade card and Your Content.
098|Preferences|Name, language, notifications, display.
099|Style rows with a star|End of Display Settings.
100|Profile, end|Legal, Support, About.
112|Widget rows|Three rows with a star.
117|Prayer Notifications error|Only an OK button.
118|Daily Reminders error|Only an OK button.
119|Language|13 languages. The current one has no mark.
121|More style rows with a star|Card, font, size, style, alignment.
122|Card on, free plan|Works with no paywall.
123|Bold, right, horizontal|All work with no paywall.
126|Text color|Default and swatches.
127|Font list|18 fonts.
128|Access code|For people who already have a subscription.
129|Contact Us error|"Unable to open this link".
133|Liked count 0|Evidence for the heart error.
109|Liked Ayahs, empty|"Double-tap or tap the heart".
131|Liked Ayahs, one verse|Full text and an X.
114|Reading Topics|Wheel with Basic selected.
101|Jasmine's Help|Yes or No, over Home.
102|Tour 1|Explanations.
103|Tour 2|Reading.
104|Tour 3|Customise.
105|Tour 4|Prayer tools.
106|Tour 5|Suspense.
107|Tour 6|Lock Screen widget. Does not say it is Premium.
108|Tour 7|"Find me in the menu".""")]
T={}
gal=''
for name,sub,rows in G:
    it=''
    for r in rows.split('\n'):
        i,t,n=r.split('|'); T[i]=(t,n); it+=f'<figure id="g{i}"><a href="shots/{F[i]}" data-s="{i}" aria-label="Enlarge {e(t)}"><img data-t="{i}" width="260" height="{round(260*Image.open("shots/"+F[i]).height/Image.open("shots/"+F[i]).width)}" alt="{e(t)}"></a><figcaption><b>{e(t)}</b>{e(n,quote=False)}<small>{F[i]}</small></figcaption></figure>'
    gal+=f'<h3>{name} <span>{len(rows.splitlines())}</span></h3><p>{sub}</p><div class="grid">{it}</div>'
assert set(T)==set(F),set(F)^set(T)
# ---------- flow ----------
W,H=1171,1130;o=[];ed=[]
def R(i):return 26+i*36
def node(x,y,w,label,shots,k=''):
    st=' ★' if 'g' in k.split() else ''
    inner=f'<rect x="{x}" y="{y-14}" width="{w}" height="28" rx="7"/><text x="{x+10}" y="{y+4.5}">{e(label)}</text>'+(f'<text class="st" x="{x+w-10}" y="{y+4.5}" text-anchor="end">Premium</text>' if st else '')
    if shots:o.append(f'<a class="n {k}" href="#g{shots[:3]}" data-s="{shots}" aria-label="{e(label)}, screenshots {shots}">{inner}</a>')
    else:o.append(f'<g class="n x">{inner}</g>')
def link(x1,y1,x2,y2,c=''):
    m=x2-16;ed.append(f'<path class="{c}" d="M{x1} {y1}'+(f'H{x2}' if y1==y2 else f'H{m}V{y2}H{x2}')+'"/>')
on=[("Launch and welcome","001",''),("Intro + tracking prompt","002,003",''),("8 questions","004,005,006,007,008,009,010,011,012,013",''),("Reminders + prompt","014,016,017",''),("Display and theme","015,018",''),("Promos and loader","019,020,021,022",''),("Paywall A","023,024,025,026,027",'pay'),("Paywall B, last offer","028,029",'pay'),("Streak + Jasmine quiz","030,031,032,033,034,035",'')]
for k,(l,s,c) in enumerate(on):
    y=R(2+k*2); node(10,y,190,l,s,c)
    if k<len(on)-1: ed.append(f'<path d="M105 {y+14}V{y+58}"/>')
yh=R(18);node(240,yh,110,"Home","036,037,084,136",'hub');link(200,yh,240,yh)
X2,X3,X4,X5=395,635,870,1090
def c2(r,l,s,k='',w=200):
    node(X2,R(r),w,l,s,k);link(350,yh,X2,R(r))
    if 'g' in k.split(): link(X2+w,R(r),X5,R(r),'ac')
def c3(p,r,l,s,k=''):
    node(X3,R(r),200,l,s,k);link(X2+200,R(p),X3,R(r))
    if 'g' in k.split(): link(X3+200,R(r),X5,R(r),'ac')
def c4(r,l,s,k=''):
    node(X4,R(r),185,l,s,k);link(X3+200,R(r),X4,R(r))
c2(0,"Diamond button","043",'g');c2(1,"Verse explanation","038,039",'g');c2(2,"Daily limit card","137,138",'g');c2(3,"Like and share","130,134")
c2(5,"Tools for Prayer","044",'hub')
c3(5,4,"Prayer Tutorial","053",'g');c3(5,5,"Ablutions (Wudu)","054",'g');c3(5,6,"Tasbih counter","045,046,047,048,049,050");c3(5,7,"Qibla","052");c4(7,"Location prompt","051");c3(5,8,"Quran Quiz","055,056,057,058");c4(8,"Theme quiz","059,060")
c2(10,"Reading","061,062",'hub')
c3(10,9,"Hadith, Tafsir, Duas","061",'g');c3(10,10,"Sirah, Stories","063",'g');c3(10,11,"Surah list","064,065,066,071");c4(11,"Reader + rating card","067,068,069,070,072")
c2(13,"Daily Actions","073,074,080,125");c3(13,13,"Prayer times","075,076,077,078,079");c3(13,14,"Location banner: iOS Settings",'')
c2(16,"Themes","081,082,083");c3(16,15,"47 themes, Unlock all","085,086",'g');c3(16,16,"Appearance editor","087,088,089,090,091,092,093,094,095,096")
c2(22,"Profile","097,098,099,100",'hub')
c3(22,17,"Upgrade Now","097",'g');c3(22,18,"Prayer Plan, Scrolling","110,111",'g');c3(22,19,"Reciter","097",'g');c3(22,20,"3 widget rows","112,113",'g');c3(22,21,"Liked Ayahs","109,131,132,133");c3(22,22,"Reading Topics","114,115,116",'g')
c3(22,23,"Name, language, alerts","098,117,118,119");c3(22,24,"Display and text style","099,120,121,122,123,126,127");c3(22,25,"Jasmine's Help tour","101,102,103,104,105,106,107,108");c3(22,26,"Access code","128");c3(22,27,"Contact Us (error)","129");c3(22,28,"Privacy, Terms: not opened",'')
o.append(f'<a class="n pay" href="#g040" data-s="040,041,042,043" aria-label="Paywall C"><rect x="{X5}" y="{R(0)-14}" width="80" height="{R(22)-R(0)+28}" rx="7"/><text x="{X5+40}" y="{R(9)}" text-anchor="middle">Paywall C</text><text class="st2" x="{X5+40}" y="{R(9)+22}" text-anchor="middle">21 entry</text><text class="st2" x="{X5+40}" y="{R(9)+38}" text-anchor="middle">points</text></a>')
H=R(28)+30
flow=f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="group" aria-label="Flow map from launch to Home, to each destination and to the paywalls"><g class="e">{"".join(ed)}</g>{"".join(o)}</svg>'
# ---------- text data ----------
BUG=[("The \"-80% OFF\" label is not correct","$49.99 against the struck price of $119.88 is 58.3% less. Against 52 weeks at $6.99 ($363.48) it is 86.2% less. No price on the screen gives 80%. [040,041]"),
("Contact Us does not open","The row shows \"Error: Unable to open this link\" with only OK. The app does not show an address, so the user has no way to write. A mail link is inferred. [129]"),
("The heart on Home does not follow Liked Ayahs","I liked a verse and removed it in Liked Ayahs. The count was 0, but the heart on Home stayed red. A double-tap then saved nothing, and a tap on the red heart added the verse again. [132,133]"),
("Home shows part of a verse as if it were complete","Verse 2:186 stops after \"indeed I am near\", with no ellipsis or note. Liked Ayahs shows the full verse in a different translation. Show Full Verses corrects it but is off by default. [130,131,135]"),
("A star does not mean Premium in Display Settings","Seven style rows have the Premium star. The card, bold, alignment and scroll direction all worked on the free plan. Font, size and color lists opened, but I changed no value there. [121,122,123]"),
("Paywall A says Daily actions are Premium only","The free plan opens Daily Actions, all prayers and all prayer settings. The same table shows no free custom themes, but four are free. [024,073,081]"),
("Reading Topics hides its lock","The row, the wheel and the icon toggle have no star. Each topic other than Basic opens the paywall, also when you only turn the wheel. [114,115,116]"),
("The daily verse limit comes with no notice","I saw no counter before the lock. The card also covers the last verse, and a swipe down does not bring back earlier ones. [137]"),
("Closing a paywall loses your place","From Reading, Themes, Profile and Reading Topics, the X goes to Home. From Tools it correctly returns to Tools. [063,085,110]"),
("The X on each paywall comes late","On C a spinner runs for about 4 to 5 seconds. On B the X came within about 15 seconds. On A it was absent at first and present about 50 seconds later. The exact time is not measured. [023,026,029,040]"),
("One button text for a free step and for a purchase","\"Start my journey\" continues the onboarding. It is also the purchase button on A with the monthly plan, and on B. On A there is no price next to it. [020,027,028]"),
("Paywall A does not show the yearly total","The annual plan has the name \"Free, 7 Days\". The small text gives $4.17 a month, billed annually, but not $49.99. With the monthly plan selected, the trial reminder and dates stay on the screen. [023,027]"),
("Refused notifications give a dead end","Both toggles show \"Please check permissions\" with only OK and no link to Settings. Paywall A still promises a reminder by notification. [024,117,118]"),
("Qibla without location is a dead end","There is a message, but no link to Settings and no manual city. [052]"),
("The locked explanation is readable by VoiceOver","The text is blurred on the screen, but the full text is in the accessibility tree. [039]"),
("Search does not know the spelling that Home uses","Home shows Al-Baqarah, the list shows Al-Baqara. A search for \"baqarah\" gives 0 of 114 and an empty screen. [036,065]"),
("Enable notifications does nothing with both toggles off","The onboarding continues with no prompt and no message. [014,015]"),
("Tasbih loses the count","A new phrase, a new target or an exit from the screen sets the count to 0, with no warning. [047,048]"),
("You can hide the complete verse","With all four text parts off, Home shows only buttons. The Appearance editor also permits an empty card. [096,120]"),
("The buttons cover the swipe hint","This occurs with a long full verse. With horizontal scroll, the hint still says \"Swipe up\". [124,135]"),
("The basmala shows twice in surah 1","It is in the banner and in verse 1, with two different translations. Surah 9 is correct. [068,072]"),
("The reader ignores the display choice","\"Translation only\" was the choice, but the reader shows Arabic, transliteration and translation. [015,068]"),
("The reader has no back button","Only a pull-down closes it. A swipe from the edge does nothing. The back arrow in the surah list goes to Home, not to Reading. [068,071]"),
("The rating question comes too early","It covers the first surah you open, before you read it. [067]"),
("Some controls have no accessible name","The icon buttons on Home have no labels. The mosque button is not in the tree. The Jasmine panel is one element, so Yes and No are not separate. [036,101]"),
("The access code field does not ask for Latin keys","The code has the form TQ-XXXX-XXXX, but a non-Latin keyboard stays open. [128]"),
("The name step needs two taps","With the keyboard open, the first tap on Continue only closes it. [008]"),
("Dark icons on dark rows","The black and dark green icons in Profile are almost invisible. [097]")]
OBS=[("The yearly price is different on the last offer","Paywall B sells a year at $2.08 a month, about $24.96. Paywall C shows $49.99. Paywall A shows the same $4.17 a month as C. [023,028,040]"),
("The 97% claim has no source","\"97% of users feel an improvement in just 30 days\". [020]"),
("Premium lists a reading mode that is free","Paywall C sells \"Choose your reading mode\". The free plan has all four text toggles. [040,095]"),
("Ads","Paywall C sells a \"100% ad-free experience\". I saw no ads on the free plan. [040]"),
("X actions have no undo","The X in Liked Ayahs removes a verse at once. The X in Appearance discards changes at once. [096,131]"),
("Locked quiz themes are a time gate","The alert says \"Coming soon\" and gives a day. It sells nothing. [058]"),
("The two quizzes share a first question","Jasmine's quiz and theme quiz 1 start with the same question. [032,059]"),
("Prayer ticks do not change the totals","One prayer gives 1 of 5. Total and Streak stay 0. [080]"),
("The tour promotes a Premium feature","It presents the Lock Screen widget and does not say that it is Premium. [107]"),
("The language list has no mark","The current language is not shown in the list. [119]"),
("Shared images have a UUID as their name","The share sheet shows it as the title. [134]"),
("Low contrast","The teal transliteration in the reader and \"Hold to complete\" are difficult to read. [068,073]")]
CHK=[("Annual price per month","49.99 ÷ 12 = 4.17","Correct"),("Struck annual price","9.99 × 12 = 119.88","Correct"),("\"-80% OFF\"","1 − 49.99 ÷ 119.88 = 58.3%","Wrong"),("\"-79% OFF\" on the last offer","1 − 2.08 ÷ 9.99 = 79.2%","Correct"),("Fajr, Asr and Hanafi Asr for Mecca","05:33, 15:23, 16:08 from sun angles","Correct"),("Isha for Mecca","Sunset 17:44 + 90 min = 19:14","Correct"),("Dhuhr and Maghrib","12:19 and 17:44; the app adds 3 and 2 min","Margin, inferred"),("Manual adjustment","19:14 + 41 min = 19:55","Correct"),("Task and verse countdowns","Both end at 24:00","Correct"),("Jasmine quiz score","One wrong answer of five = 4","Correct"),("Tasbih","33 taps = 33, stops at the target","Correct"),("Ayah counts","First nine surahs and Ya-Sin","Correct"),("Themes","17 rows × 3 = 51; 4 free, 47 locked","Counted")]
SPEC=[("Navigation model",["Home is the only root. There is no tab bar. Five round buttons and one pill open full-height cards.","A back arrow or a pull-down closes a card. The surah reader closes only with a pull-down. [068]","Red dots mark the diamond and Daily Tasks. [036]","A cold launch opens Home at once, with the last verse. No paywall appeared in the first 10 seconds. [136]","Paywall C returns to Home, to Tools, or to the limit card."]),
("Onboarding",["Order: welcome, intro, source, age, name, familiarity, faith, prayers, goals, goal text, reminders, display, theme, widget promo, social proof, loader, paywall A, paywall B, Home.","Tracking prompt: over the source question. Notification prompt: after Enable notifications, if a toggle is on. [003,017]","Age and goal text have a way to skip. Name and faith do not.","The progress bar jumps two steps before age and before goals. Conditional steps are inferred. [006,012]"]),
("Home",["Swipe up: next verse. The Swipe up hint goes away after some swipes.","Share: iOS share sheet with a PNG. Heart or double-tap: like. Sparkle: AI explanation, two lines free. [039,134]","Mosque: Tools. Diamond: paywall C. Person: Profile. Book: Reading. Daily Tasks: Daily Actions. Palette: Themes.","Daily limit: a lock card with a countdown to midnight. The exact number is not measured: between about 10 and 22 verses. [137]","First visit: streak animation, then an optional five-question quiz. The app says that the answers select your verses. [030,035]"]),
("Tools for Prayer",["Tasbih: SubhanAllah, Alhamdulillah, Allahu Akbar; targets 33, 99, 100; Reset. The count stops at the target. [045]","Qibla: location prompt. Compass not seen. [051,052]","Quiz: 50 themes, one more each day. The first has 9 questions. The second unlocks about 24 hours after installation (inferred). [055]","Prayer Tutorial and Ablutions (Wudu): Premium. [053,054]"]),
("Reading",["Quran: 114 surahs. Search by list spelling, English name or number. [064]","Reader: Arabic, transliteration, translation, bookmark for each verse. No audio seen. [068]","A bookmark adds a Resume card with play and delete. [071]","First surah: rating question. \"Not really\" closes it. \"Yes, I love it!\" not tapped; a system review is inferred. [067]","Hadith, Tafsir, Duas, Sirah, Islamic Stories: Premium. [061,062]"]),
("Daily Actions and prayer times",["Weekly Progress, Total, Streak, one good deed (hold to complete), five prayers with checkboxes. [073]","Without location, the app uses Mecca times. The banner opens iOS Settings.","Asr: Automatic, Standard, Hanafi. Manual adjustment: ± 1 minute for each prayer; no limit found up to +41. [075,079]","Methods: Automatic and 22 named methods. High latitude: angle based (default), middle of the night, one seventh. [077,078]","Menstruation Mode (Profile) pauses the prayers. The good deed stays. [125]"]),
("Themes and appearance",["51 backgrounds: 4 free, 47 locked, 1 of them animated. A free theme applies at once. [081,083]","Gear: Appearance editor with live preview, X and Done. I did not tap Done. [087]","Text: font, size, bold, italic, underline, alignment, 44 colors, reset.","Background: card, border, shadow, four visible parts, vertical or horizontal scroll, reset. [091,093,094]"]),
("Profile: content",["Upgrade Now, Liked Ayahs with a count, Prayer times, Reading Topics.","Premium: My Prayer Plan, Scrolling Mode, Reciter, Lockscreen Widget, Home Screen Widget, Verse frequency (\"One verse a day\"). [097,112]","Reading Topics: a wheel. Basic is free. Guidance and Faith are the only other names I saw. [114]"]),
("Profile: settings",["Name with Save. 13 languages: English, French, German, Arabic, Indonesian, Malay, Dutch, Spanish, Turkish, Italian, Russian, Swedish, Danish. [119]","Prayer Notifications, Daily Reminders: need permission. [117,118]","Show Arabic, Transliteration, Translation, Verse Name, Full Verses: free. [098]","Card, font (18), size (14, 16, 18, 20, 24), style, alignment, scroll direction, color: marked Premium. [121,127]","Jasmine's Help: a seven-step tour over Home. [101]","Access code: for a subscription bought elsewhere (inferred). Contact Us: error. Privacy and Terms: external, inferred. [128,129]"])]
TIER=[("Daily verses on Home","Yes, with a daily limit","Unlimited"),("AI verse explanation","First two lines","Full text"),("Quran, 114 surahs","Yes","Yes"),("Hadith, Tafsir, Duas, Sirah, Stories","No","Yes"),("Tasbih, Qibla, Quiz","Yes","Yes"),("Prayer and Wudu tutorials","No","Yes"),("Daily Actions, prayer times","Yes","Yes"),("Themes","4","51"),("Text style and card","Works, but has a star","Yes"),("Reading topics","Basic only","All"),("Prayer plan, Scrolling Mode, Reciter","No","Yes"),("Widgets and verse frequency","No","Yes")]
PLAN=[("A, after onboarding","Annual (default)","$4.17 a month, billed annually","7 days","Try for $0.00"),("A, after onboarding","Monthly","$9.99 a month","None shown","Start my journey"),("B, when A closes","Annual, one-time offer","$2.08 a month, billed annually","None shown","Start my journey"),("C, all other places","Annual (default)","$49.99 a year, $4.17 a month","7 days","Start my free trial"),("C, all other places","Monthly","$9.99 a month","None shown","Continue"),("C, all other places","Weekly","$6.99 a week","None shown","Continue")]
ENT=[("Onboarding","Paywall A after the loader; paywall B when A closes","023,028"),("Home","Diamond; verse explanation; daily limit card","043,039,138"),("Tools","Prayer Tutorial; Ablutions (Wudu)","053,054"),("Reading","Hadith; Tafsir; Duas; Sirah; Islamic Stories","061,063"),("Themes","A locked theme; Unlock all","085,086"),("Profile","Upgrade Now; My Prayer Plan; Scrolling Mode; Reciter; Lockscreen Widget; Home Screen Widget; Verse frequency","097,110,111,113"),("Reading Topics","Another topic; the icon toggle","115,116")]
NOT=[("Premium content","The test used the free plan and started no trial."),("Qibla compass, local prayer times","I refused location, as the task required."),("Notification delivery, trial reminder","I refused notifications."),("Full quiz, good deed, streak growth","These need test data, and none was permitted."),("Exact daily verse limit","I found it during a group of 12 fast swipes. A count needs a new day."),("Other topic names","I tried a tap and a swipe. Both opened the paywall."),("Appearance: Done","I did not save from the editor. The same settings worked from Profile."),("Name: Save","The task did not permit a rename."),("Privacy Policy, Terms of Use, \"Yes, I love it!\", Restore","These can leave the app, open a system review or start a store action."),("Hadith, Tafsir, Duas, Sirah and some Profile paywalls","I opened and checked them, but the screen was the same, so there is no separate screenshot.")]
CHG=["The Terms of Use are accepted, with the owner's approval.","The profile name is \"Guest\". The onboarding answers are placeholders.","Tracking, notifications and location are refused.","The one-time $2.08 offer is used. The app says that it will not return.","Jasmine's first quiz, the first streak day and the rating question are done.","One question of theme quiz 1 has an answer.","The verse limit for 22 December is used. It resets at midnight."]
UND="Undone and checked: bookmark, liked verse, prayer tick, Isha adjustment, Asr method, theme, card, bold, alignment, scroll direction, display toggles and Menstruation Mode."
li=lambda a:''.join(f'<li><b>{e(t,quote=False)}</b><span>{rich(d)}</span></li>' for t,d in a)
tb=lambda h,rows,c='':f'<table class="stack {c}"><thead><tr>'+''.join(f'<th>{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table>'
esc=lambda rows:[[e(x,quote=False) for x in r] for r in rows]
def hero(i,c):return f'<a class="ph {c}" href="#g{i}" data-s="{i}"><img src="shots/{F[i]}" alt="{e(T[i][0])}" width="885" height="1918"></a>'
import json
D=dict(F=F,T=T)
t=open('template.html').read()
for k,v in dict(GAL=gal,FLOW=flow,BUGS=li(BUG),NB=str(len(BUG)),OBS=li(OBS),NO=str(len(OBS)),CHK=tb(["What the app shows","My calculation","Result"],esc(CHK),'chk').replace('<td>Wrong','<td class="bad">Wrong'),SPEC=''.join(f'<section><h3>{n}</h3><ul>'+''.join(f'<li>{rich(x)}</li>' for x in L)+'</ul></section>' for n,L in SPEC),TIER=tb(["Feature","Free","Premium"],esc(TIER)),PLAN=tb(["Paywall","Plan","Price","Trial","Button"],esc(PLAN)),ENT=tb(["Where","What opens it","Screenshots"],[(a,e(b),S(c)) for a,b,c in ENT]),NOT=li(NOT),CHG=''.join(f'<li>{e(x,quote=False)}</li>' for x in CHG),UND=UND,HERO=hero('036','a')+hero('137','b'),DATA=json.dumps(D,ensure_ascii=False).replace('<','\\u003c')).items(): t=t.replace('{{'+k+'}}',v)
assert '{{' not in t,re.findall(r'{{\w+}}',t)
import base64
open('thumbs.js','w').write('{const T={\n'+',\n'.join(f'"{i}":"data:image/jpeg;base64,'+base64.b64encode(open('thumbs/'+F[i],'rb').read()).decode()+'"' for i in sorted(F))+'};for(const m of document.querySelectorAll("[data-t]"))m.src=T[m.dataset.t]}')
open('index.html','w').write(t);print(len(t),len(F),len(BUG),len(OBS))
