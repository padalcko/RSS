# RSS repository rules

## Blog Author Component — Mandatory

All existing and future blog articles in UK, PL and EN must use the centralized author component.

The author component must include the author's existing circular profile photograph, localized name and consistent professional title. Show the organization name according to the centralized author registry. For Oleksandr Padalko, display the localized Frontend & SEO Specialist title only, without the founder title or separate studio name; preserve the verified organization relationship in structured data.

Author information must originate from a single centralized data source.

Do not create article-specific author markup or CSS.

Do not omit an available author photograph.

Visible author information, Article JSON-LD, Person entities and machine-readable content must remain consistent.

Preserve actual article authorship.

All author components must follow the existing mobile-first design system.

### Implementation

- Author registry: `scripts/content/blog/authors.json`. Every article in `scripts/content/blog/articles.json` must declare an `authorId` from this registry.
- Shared component, names and structured data: `scripts/blog_authors.py`. Use the existing `.blog-author` and `.blog-author-photo` styles in `styles/blog.css`.
- Preserve collective authorship as an Organization with its existing logo. Do not assign a person's identity, portrait or professional title to an organization.
- Keep each author's stable `@id`. Add only verified existing profiles to `sameAs`.
- Generate new articles through `scripts/build-blog.py`. For changes limited to author information, run `python3 scripts/build-blog.py --authors-only`; this preserves unrelated page HTML and refreshes Markdown and AI resources through the existing pipeline.

## Фірмова символіка

Єдиний затверджений логотип Raccoon SEO Studio — єнот, який медитує на горі, із золотим тризубом та павичевим пером.

Використання, відновлення, повторна інтеграція або генерація застарілого логотипа з єнотом в окулярах у фіолетовій геометричній рамці категорично заборонені.

Заборона поширюється на всі мовні версії, компоненти, генератори, метадані, favicon та резервні ресурси.

Зміна затвердженого логотипа можлива виключно за прямою вказівкою власника проєкту.

Канонічний ресурс — `/images/brand/raccoon-trishula.webp`. Для іконок дозволені лише технічні похідні цього символу.
