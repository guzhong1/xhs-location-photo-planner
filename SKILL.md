---
name: xhs-location-photo-planner
description: Create reusable location-based photography planning guides from Xiaohongshu and public sources. Use when the user asks for a 拍摄策划, 拍照攻略, 约拍攻略, 公园/地点怎么拍, 小红书参考图, 打卡点位, 人像约拍策划, or wants a 3:4 vertical phone-readable guide with text notes, categorized portrait reference images, PDF output, page-image export, equipment/styling plans, social publishing copy, and optional cloud archiving.
---

# XHS Location Photo Planner

## Goal

Produce a complete, phone-friendly shooting guide for a real location. The guide must combine two layers:

1. **Research extraction**: what Xiaohongshu notes say others are shooting, including point locations, route, image effects, timing, and reminders.
2. **Practical planning**: what the user should actually bring and do, including model styling, props, camera/lens/flash checklist, route order, and a 3:4 vertical mobile PDF with categorized portrait reference images.

## Default Deliverables

Unless the user asks otherwise, deliver all of these:

- A local folder named `YYYY-MM-DD 地点名拍摄攻略`.
- A text note named `YYYY-MM-DD 地点名文字版摘抄.md`.
- A 3:4 vertical phone-readable PDF named `YYYY-MM-DD 地点名拍摄攻略.pdf`.
- A `PDF逐页图片/` folder that exports every PDF page as a separate image.
- A `参考图/` folder with 12-15 representative portrait-focused images and a clear thumbnail/contact sheet by default, unless the user asks for more.
- A `参考图/00-完整攻略逐页图片/` folder that duplicates the complete final guide page images, including the cover, overview, compressed text-planning pages, all one-image reference pages, and final notice page. This folder is for direct platform publishing/preview and must not contain only the later reference-image pages.
- A publishing copy section in the text note: three title options and one polished summary/caption for posting.
- Optional cloud archiving only when the user provides a Feishu/Lark/other destination or has configured one locally.
- Do not upload the PDF to any cloud service by default. Only upload PDF files if the user explicitly asks.

Use a 3:4 vertical PDF format by default. Keep the final PDF within 18 pages by default. Only exceed 18 pages if the user explicitly asks for more reference images or the location genuinely requires extra route explanation. Page order is important:

1. Cover page: visually clear, Xiaohongshu-friendly, location/theme as the main signal, with a clear notice that reference images and text are both included.
2. Reference image overview/contact sheet: readers should immediately see that there are categorized reference images.
3. Text planning pages: route, priority points, outfits, props, equipment, and caveats, concentrated into as few pages as practical.
4. One-image reference pages. Prefer fewer, stronger images over many repetitive examples.
5. Final copyright/removal page.

Do not put all text before the reference overview. The second page should be the reference overview by default, then the text guide.

## Workflow

### 1. Confirm Inputs

If missing, ask briefly for:

- Exact location name and city.
- Main subject: female solo, couple, family, outfit theme, or general.
- Approximate shooting date/month.
- User gear inventory: camera body, lenses, lights/flash, phone, tripod.
- Cloud archive target folder, if the user wants cloud archiving.

If the user does not want to answer, proceed with reasonable assumptions and include a gear checklist with options.

### 2. Research Sources

For location shooting guides, Xiaohongshu research through Chrome is mandatory and must be the first real research action after any brief input confirmation. Do not start by using generic web search or public travel pages to infer the shooting plan.

Use Chrome to open Xiaohongshu search results and inspect notes in the user's logged-in browser session. Search multiple focused queries:

- `地点名 人像`
- `地点名 约拍`
- `地点名 拍照 机位`
- `地点名 路线`
- `地点名 门/入口/导航`
- seasonal terms such as `月季`, `蔷薇`, `秋天`, `雪景`, etc. when relevant.

Minimum Xiaohongshu pass:

- Open a Xiaohongshu search page in Chrome, not only a general web search result.
- Read the visible search-result grid first to identify current dominant themes, recent dates, repeated point names, and high-engagement notes.
- Open at least 6 useful notes when available; for seasonal or fast-changing locations, prioritize recent notes from the last 30 days.
- Capture concrete note-derived evidence: title, author, date, route/entrance clue, named point, timing, styling, action/pose, and useful caveat.
- If direct note URLs show "open app to view", open notes from the search-result grid or modal inside Chrome instead of treating the note as unavailable.
- If Chrome, login, captcha, risk-control, or Xiaohongshu access blocks extraction, stop and report the blocker clearly before falling back. Do not silently replace the Xiaohongshu pass with public web sources.

Public authoritative sources are a secondary supplement only. Use them for stable facts such as address, opening hours, ticket rules, and official park names after the Xiaohongshu pass has started. If facts are temporally unstable, verify them.

Prioritize recent notes for seasonal state and older notes only for stable route/architectural point information.

Common failure mode to avoid: gathering address, ticket, or official scenic-area descriptions first, then writing a plausible route from those facts. That produces a travel guide, not a Xiaohongshu-based shooting plan. The plan must be driven by note-extracted point names, visual themes, and actual creator route clues.

### 3. Extract Notes

For each useful note, capture:

- Title, author, date, URL.
- Body text or visible summary.
- Mentioned entrance, navigation target, route, or landmark.
- Named point locations.
- Shooting time, season, crowd, ticket, reservation, transport.
- Styling, outfit, props, and equipment details.
- Image URLs or screenshots for candidate references.

Avoid long verbatim copying. Summarize the note's practical value.

### 4. Build The Guide

The text guide must include these sections:

- **先看结论**: one-screen summary.
- **导航关键词**: exact entrance, gate, shop, landmark, or map keyword.
- **推荐入口和动线**: step-by-step route in walking order.
- **当下优先级**: what to shoot first based on season/date.
- **点位摘抄**: each point with location clue, shot ideas, clothing, lens/phone suggestion, and caveats.
- **模特服装风格**: 3-5 outfit directions tied to point types.
- **道具准备**: props that suit the location, not generic props.
- **设备清单**: user's gear choice, recommended lenses, lighting, batteries/cards, and what can be left behind.
- **时间和避坑**: light, crowd, ticket, weather, access, etiquette.
- **参考图索引**: image number, category, point/effect, source author, replication tip.
- **参考来源**: source list with author/title/URL.
- **平台发布文案**: three title options and one summary/caption for posting the guide.

### 5. Practical Planning Rules

The guide must not stop at "others shot this." Convert research into actionable choices:

- Recommend what to shoot first and what can be skipped.
- For parks, gardens, campuses, temples, museums, commercial spaces, or large venues, specify entrance/gate and route order.
- Tie outfits to point types: flower wall, Japanese garden, cafe window, wooden bridge, lawn, water, architecture, playground, indoor corridor.
- Tie props to shots: hat, umbrella, tote, camera, book, drink, bouquet, folding fan, picnic cloth, etc.
- Tie gear to constraints:
  - Phone: 1x for environment, 2x/3x for portraits and compression.
  - 35mm: environmental portraits, cafe, architecture.
  - 50mm: full body and half body in narrow spaces.
  - 85mm/telephoto: flowers, background compression, clean portraits.
  - Wide angle: only when architecture or route context matters; warn about edge distortion.
  - Flash: bring only for strong backlight, night, indoor fill, or planned stylized look; otherwise prefer reflector/natural light for park portraits.
- Include a "轻装版" and "完整创作版" equipment checklist when gear is uncertain.

### 6. Reference Images

The reference images are for portrait replication, not scenery archiving. Prioritize images that show a model's action, pose, body position, facial direction, hand placement, distance from background, or interaction with props. Avoid empty landscapes unless one is needed to explain the route or a key point.

Select 12-15 representative portrait images by default so the full PDF can stay within 18 pages. If the user explicitly asks for 20-30 images, or the useful pose/action variation is unusually high, use more images and explain that the page count will exceed 18.

Prioritize images that teach reusable visual strategy, especially:

- **远景**: environment portrait that shows the full point, route clue, body placement, and scale.
- **中景**: full body or knee-up image that clearly shows pose, walking direction, hand placement, and outfit.
- **近景**: half-body or face/upper-body image that teaches expression, hand movement, prop use, and background distance.
- **特写**: detail image for hands, props, flowers, signs, texture, light/shadow, or face close-up when it helps replication.
- **动作**: walking, turning back, leaning, sitting, reaching, hair movement, holding props, couple interaction, or other non-static poses.
- **奇怪构图**: deliberately unusual but reusable compositions such as foreground occlusion, low/high angle, frame-within-frame, partial body crop, reflection, shadow, compression, sign blocking, motion blur, or off-center negative space.

Do not choose 12 similar front-facing standing portraits just to fill the reference section. A smaller set that covers 远/中/近/特,动作,奇怪构图 is better than a large repetitive set.

Cover different reusable point types/effects:

- Main seasonal portrait feature.
- Main seasonal feature.
- Main portrait point.
- Secondary point.
- Indoor or bad-weather fallback.
- Wide environment portrait shot.
- Close portrait/pose shot.
- Outfit or prop example.
- Entrance/route clue only if it directly helps navigation or prevents confusion.

Organize reference images by practical categories. Use the categories that fit the location, such as:

- 花墙/花海人像动作
- 咖啡窗边/室内互动
- 木屋/木栏/桥边动作
- 树林/长椅/绿荫动作
- 建筑/台阶/回廊动作
- 情侣或双人互动
- 雨天/阴天/夜景备选

Do not let empty scenery crowd out portrait examples. If a pretty scenery image does not teach a pose, model placement, interaction, or route decision, skip it.

Save images with numbered filenames:

`01-分类或点位-作者.webp`

If direct download fails, use screenshots or browser-accessible page assets. Keep a local contact sheet named `00-参考图总览.jpg`, or include the count in the name such as `00-20张参考图总览.jpg` / `00-30张参考图总览.jpg`.

Source attribution must be visible and practical:

- On every image page, show `图片来源：作者/账号名` in an obvious label, not tiny footer text.
- On the contact sheet, show image number, category/title, and source author.
- Use this copyright/removal wording in the PDF and text note, replacing the contact method when the user provides one: `参考图仅供学习，著作权归原作者所有，如需删除请联系报告制作者。`

Public-facing reports must not expose collection workflow or platform mechanics. In the final PDF, text note, page images, and publishing copy, do not write wording such as `Chrome`, `小红书笔记`, `笔记截图`, `XHS截图`, `搜索结果`, or `研究版`. Use neutral reader-facing wording instead, such as `参考资料整理版`, `参考图`, `图片来源：作者/账号名`, `参考来源`, and `资料整理`.

### 7. 3:4 PDF And Page Images

Use the bundled script `scripts/build_mobile_photo_pdf.py` when convenient. Create a JSON spec with text pages and image items, then run:

```bash
python3 scripts/build_mobile_photo_pdf.py spec.json --out output.pdf
```

PDF requirements:

- 3:4 vertical pages by default.
- Keep the PDF within 18 pages by default. Recommended structure: 1 cover + 1 reference overview + 2-3 text pages + 12-13 one-image pages + 1 final notice page.
- If the user asks for 20-30 reference images, exceeding 18 pages is acceptable, but state that this is because the user asked for more images.
- The cover page must be visually clear and attractive, with the location name/theme as the main signal. Do not make the first page look like a dense text page.
- The cover page title must use the first publishing title option generated in the text note, not a generic title such as `地点名手机拍摄攻略`.
- Public-facing titles, PDF filenames, exported page image title text, and text-note H1 should not include the wording `手机拍摄攻略`. Use `拍摄攻略`, `拍摄策划`, or the first publishing title option instead.
- Design the cover as a Xiaohongshu-style cover, not a plain document cover:
  - Keep cover text short. Preserve only strong keywords such as location, season/feature, `拍摄策划`, `拍照姿势`, `人像`, or the main visual point.
  - Do not put a long title on the cover even if the first publishing title is long. Use the first publishing title as the source, then shorten it for cover display while keeping the same core keywords.
  - Make the main cover text large and legible. Secondary text should be minimal.
  - Prefer a strong visual cover image over abstract decoration. The cover may use an AI-generated or AI-composited image when real reference imagery is not ideal.
  - The cover image should match the location's features and season, and should include a portrait subject when the guide is for portrait photography. For example: flower sea plus female portrait, water/bridge plus couple, forest trail plus solo portrait, or indoor greenhouse plus portrait.
  - The cover image should feel inspectable and specific to the location, not generic stock-like scenery.
- The first page must include a clear notice that the report includes categorized portrait reference images and practical text planning.
- Page 2 must be the categorized thumbnail/contact sheet by default.
- Put the main text guide after the overview page, preferably concentrated into the next 1-3 pages: route, priority points, outfits, props, equipment, and caveats.
- Compress the front text-planning pages when possible. Aim for the whole guide to stay around 18 pages, with fewer text pages preferred over pushing out useful reference-image pages.
- Large Chinese text, short paragraphs.
- Do not put all text before the image overview.
- The thumbnail sheet must be readable enough to understand image order, category, and source at a glance.
- Category divider pages or visible category labels before each image group.
- One reference image per page after the overview.
- Each image page includes category, point/effect, one replication tip, and a prominent source/author label.
- Export every PDF page as a separate local image in `PDF逐页图片/`, using numbered filenames such as `01.jpg`, `02.jpg`, etc.
- Also copy or export the complete final guide page images into `参考图/00-完整攻略逐页图片/`. This complete image set must include the front pages: cover, reference overview, route/priority pages, outfit/gear pages, and then the later reference-image pages.
- The final page must include the copyright/removal notice: `参考图仅供学习，著作权归原作者所有，如需删除请联系报告制作者。`

### 8. Publishing Copy

For every completed shooting guide, generate a small publishing copy block unless the user explicitly says not to.

Include:

- **3 title options**. Titles should contain the core keywords `拍摄策划` and `拍照姿势`, and should feel instructional rather than purely emotional.
- **1 summary/caption**. The caption should include relevant searchable keywords such as location name, city, 人像, 约拍, citywalk, 打卡点位, 机位路线, 服装道具, 镜头, or the location's main visual features.
- The caption should have a natural human feel: practical, a little conversational, and clearly made by someone who actually did the work.
- Add a light interaction prompt near the end, such as asking which point, style, route, or pose readers most want to try.
- Keep a lingering aftertaste: do not make it sound like a hard sales pitch or generic AI marketing copy.
- Avoid process wording such as `Chrome`, `小红书笔记`, `笔记截图`, `搜索结果`, or `AI生成`.

Avoid:

- Overly exaggerated claims like `全网最全`, `封神`, `必爆`.
- Empty poetic copy that does not mention the actual route, points, poses, or practical value.
- Hashtag stuffing. Use keywords naturally in sentences unless the user asks for tags.

### 9. Optional Cloud Archiving

By default, keep all outputs local.

If the user provides a Feishu/Lark folder, Google Drive folder, or another configured cloud destination:

- Archive the Markdown text note as an online document when the available tooling supports it.
- Put the online document in the user-specified destination.
- Do not upload the PDF by default.
- Return the cloud document URL and local file links.

Only when the user explicitly asks to upload a PDF:

- Upload the PDF as a file using the locally configured cloud-drive tool.
- Put both the text document and PDF in the user-specified destination.
- Return both cloud URLs and local file links.

Never hard-code a private folder URL, tenant domain, token, email, cookie, or access key in this skill. Use local configuration or ask the user for the destination in the current task.

## Quality Checks

Before final response:

- Confirm the research began with Chrome Xiaohongshu search, not with generic web search or public scenic-area pages.
- Confirm the text note includes a short internal source summary of the Xiaohongshu notes used: note title, author, date, and what practical shooting clue was extracted. Keep this in `参考来源` or working notes; public-facing copy can use neutral `参考来源` wording.
- Confirm at least 6 Xiaohongshu notes were opened or visibly inspected when available. If fewer were accessible, state the exact reason, such as no relevant results, login block, captcha, risk-control, or "open app to view" limitation.
- Confirm public sources, if used, only supplement stable facts such as address, hours, ticket, official event dates, or transport, and did not replace Xiaohongshu-derived point/route/pose extraction.
- Confirm 12-15 numbered image files exist by default, or more only when the user asks for more reference images.
- Confirm the selected references cover 远景, 中景, 近景, 特写, 动作, and unusual/reusable composition ideas when the source material allows it.
- Confirm most images contain people and show reproducible portrait actions; replace empty scenery unless it is needed for route context.
- Open the contact sheet and visually check obvious wrong images.
- Confirm the first PDF page tells readers that categorized reference images and practical text planning are both included.
- Confirm the first PDF page title exactly follows the first publishing title option.
- Confirm the cover is Xiaohongshu-friendly: short large keyword title, little secondary text, and a strong location-specific image that includes a portrait subject when the guide is for portrait photography.
- Confirm public-facing titles and filenames do not use `手机拍摄攻略`.
- Confirm PDF page 2 is the categorized reference image overview/contact sheet.
- Confirm text planning pages come after the reference overview.
- Confirm the PDF is vertical 3:4.
- Confirm the PDF is within 18 pages unless the user explicitly requested more reference images.
- Confirm every PDF page was exported to `PDF逐页图片/`.
- Confirm `参考图/00-完整攻略逐页图片/` exists and contains the complete final guide page images, including the front pages and later reference-image pages.
- Confirm image source/author labels are prominent on reference pages.
- Confirm the final page includes a copyright/removal notice with the user's preferred contact method if provided.
- Confirm the PDF exists and Quick Look/preview thumbnail renders.
- Confirm the text note contains route, outfits, props, and equipment checklist.
- Confirm the text note contains publishing copy with three title options and one summary/caption.
- Confirm title options include `拍摄策划` and `拍照姿势`.
- Confirm the caption has useful keywords, a light interaction prompt, and does not sound like generic AI marketing copy.
- Confirm public-facing outputs do not contain `Chrome`, `小红书笔记`, `笔记截图`, `XHS截图`, `搜索结果`, or `研究版`.
- If cloud archiving was requested, confirm the online document import succeeded in the user-specified destination. Confirm no PDF was uploaded unless the user explicitly asked for it.

## Output Tone

Write in concise Chinese. Make it feel like a field guide the user can open on a phone while walking. Use exact names and route clues wherever possible. Keep source attribution visible but unobtrusive.
