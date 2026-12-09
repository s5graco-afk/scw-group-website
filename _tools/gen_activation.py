import re, urllib.parse
HUBS = ['bmw-f20','bmw-f22','bmw-f30','bmw-f32','bmw-f39','bmw-f40','bmw-f44','bmw-f45-f46',
        'bmw-f70','bmw-g01','bmw-g02','bmw-g07','bmw-g20','bmw-g42','bmw-g45','bmw-g70','bmw-u06']
for hub in HUBS:
    src = open(f'{hub}-coding.html').read()
    model = re.search(r'<title>BMW (.*?) — Coding — SCW</title>', src).group(1)
    og = re.search(r'og:image" content="([^"]+)"', src).group(1)
    hero = re.search(r'(<div class="vehicle-hero">.*?)<div class="divider"></div>', src, re.S).group(1)
    desc = f'Activation of the factory Remote Engine Start function for petrol BMW {model} from around 2019. Vehicle check required. SCW, Cyprus.'
    wa = 'https://wa.me/35795956503?text=' + urllib.parse.quote(f'Hi! I would like activation for my BMW {model}.')
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>BMW {model} — Activation — SCW</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://scw-group.com/{hub}-activation.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SCW Group">
<meta property="og:title" content="BMW {model} — Activation — SCW">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="scw.css">
<script src="scw.js" defer></script>
</head>
<body>
<header class="topbar"></header>
<main class="page">
<a class="back-link" href="{hub}.html">← SERVICES</a>
{hero}<div class="divider"></div>
<p class="page-intro">Activation of factory functions for BMW {model} — features your car's hardware already supports but that are switched off, enabled via software. Available options depend on the installed equipment and software version.</p>
<h2 class="section-label">Available activation</h2>
<div class="options is-plain">
  <details class="option" open><summary>Remote Engine Start</summary><div class="option-text">Activation of the factory Remote Engine Start function is available for petrol-engine vehicles from approximately 2019 onwards. <strong>Feasibility must be confirmed by checking the vehicle.</strong></div></details>
</div>
<p class="page-intro">Send us your VIN and we will check whether the activation is possible for your car.</p>
<a class="btn" href="{wa}" target="_blank" rel="noopener">GET A QUOTE <b>→</b></a>
</main>
<footer class="site-footer"></footer>
</body>
</html>
'''
    open(f'{hub}-activation.html','w').write(page)
    h = open(f'{hub}.html').read()
    if f'href="{hub}-activation.html"' in h:  # tile already active
        continue
    old = '<div class="service-tile is-soon"><img src="assets/icon-service-remote-start.webp" alt="Activation (remote engine start) — coming soon" loading="lazy"></div>'
    assert h.count(old)==1, hub
    h = h.replace(old, f'<a class="service-tile" href="{hub}-activation.html"><img src="assets/icon-service-remote-start.webp" alt="Activation — remote engine start" loading="lazy"></a>')
    open(f'{hub}.html','w').write(h)
    print(hub, model)
