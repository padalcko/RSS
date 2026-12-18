# Design System — Brand Identity

## Raccoon SEO Studio

- Visual identity version: 2.0
- Effective date: 2026-12-15
- One official symbol is used across UK, PL and EN.

### Official brand symbol

Єдиний затверджений логотип Raccoon SEO Studio — єнот, який медитує на горі, із золотим тризубом та павичевим пером.

Використання, відновлення, повторна інтеграція або генерація застарілого логотипа з єнотом в окулярах у фіолетовій геометричній рамці категорично заборонені.

Заборона поширюється на всі мовні версії, компоненти, генератори, метадані, favicon та резервні ресурси.

Зміна затвердженого логотипа можлива виключно за прямою вказівкою власника проєкту.

Канонічний ресурс — `/images/brand/raccoon-trishula.webp`. Для іконок дозволені лише технічні похідні цього символу.

### Approved assets

- Header and footer symbol: `/images/brand/raccoon-trishula.webp`
- Organization and Schema.org logo: `/images/brand/raccoon-trishula-512.png`
- Favicon: `/favicon.ico`; PNG sizes at `/images/brand/raccoon-icon-32.png`, `-48.png`, `-180.png`, `-192.png` and `/images/brand/raccoon-trishula-512.png`.
- Web App Manifest: `/site.webmanifest`

### Usage rules

- Preserve the supplied symbol's original colors, transparent background and proportions. Use `object-fit: contain` and never crop or stretch it.
- On the dark footer background, keep the original transparent `/images/brand/raccoon-trishula.webp` and use only a thin `#E7E9FC` alpha silhouette outline (`drop-shadow` up to 1 CSS px). Do not add a background, frame, padding, box shadow or glow behind it.
- Do not redraw, recolor, add decorative shapes, shadows, glow or gradients to the symbol. The footer alpha outline above is the only permitted contrast treatment.
- Keep the interface's existing violet palette and the existing typography and treatment of the separate `RACCOON STUDIO` text.
- Use the same symbol in every language and do not use the full raster lockup as header text.

### Blog catalog hero — Raccoon Live Workspace

- Applies only to `/blog/`, `/pl/blog/` and `/en/blog/`; shared header, footer and article templates are unchanged.
- Keep the approved render's mascot and original gold Trishula / peacock feather; use the shared scene at `/images/blog/raccoon-workspace-v1.webp`. Do not regenerate the character.
- The independent chart (`/images/blog/raccoon-workspace-chart.webp`) and decorative SVG overlay are rendered by `scripts/blog_hero.py`, called from the centralized blog builder.
- The graph and build terminal are illustrative, not business telemetry. The graph is marked DEMO; no fabricated performance percentage is used.
- Preserve the localized semantic H1, introduction, breadcrumbs, article list and existing filters. Visual layers are decorative and hidden from assistive technology.
- Motion is CSS-only, finite (under five seconds), with static final states and `prefers-reduced-motion` support. Keep the original mascot still rather than inventing eye or body frames from a flattened render.
