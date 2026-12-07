Escape-room demo generator + per-venue art — master archive
===========================================================

Live demos
  Trapped Egypt    https://trapped-egypt.surge.sh/        (9 rooms)
  Paradox Escape   https://paradox-escape-demo.surge.sh/  (4 rooms)
  Reference build  https://doors-alexandria.surge.sh/     (the Alexandria build both are rebased on)

This zip is self-contained: with Python 3 it rebuilds both venue demos with no other agent,
no network and no other file.

Rebuild
  python3 build_demo.py
  Writes build/trapped and build/paradox inside the unzipped folder, then deploy each folder
  to its surge domain with:  npx surge . <domain>

What is in this zip
  build_demo.py            Generator. Per venue: name, city, phone, WhatsApp, address, hours,
                           domain, logo, room list, booking-code prefix, and the per-room
                           price-pill position map (POS).
  alexandria/index.html    The Alexandria source bundle's app (the base every venue build is
                           cut from: entrance door, peephole eye, door sound, music bed, swing).
  alexandria/live/         The shared assets it needs: eye.jpg, wall-bg.jpg,
                           audio/door-open.mp3, audio/music.mp3, audio/ambient.mp3 (unused).
  trapped/art/             Trapped Egypt's own nine room posters (495x752) and their logo (768x217)
  paradox/art/             Paradox Escape's own four room posters (900x1231) and their logo (768x338)
  shot/                    Puppeteer scripts used for the review screenshots
                             shot5.js  five shots per site (390x844 @2x)
                             corr.js   corridor, viewport + full page
                             done.js   booking confirmation panel

Where the art came from
  Trapped Egypt    trappedegypt.com room posters, saved from their site
  Paradox Escape   paradox-escape.com room posters, saved from their site
  Both logos       taken from each venue's own site
  Alexandria art   Doors Egypt's own bundle; eye.jpg is public domain (Wikimedia, File:Bloodshot.jpg)

Rules the build follows
  - Their own artwork only. No invented characters, no stock photos of people.
  - Never upscale art past its real pixels.
  - Their poster is the card, full bleed. Neither set has a door in the poster, so no cut-out
    door leaf is used anywhere: the card gets the advance motion, the darkening, the vignette
    and the recorded door sound instead.
  - No invented difficulty ratings, no invented group banner, their copy verbatim.
  - Prices and time slots are labelled demo prices / demo data.
  - Nothing has been sent to either venue.

Not in this zip: the surge account, hosting credentials, and the review screenshots.
