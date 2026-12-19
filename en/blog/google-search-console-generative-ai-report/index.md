# Google Search Console: How to Measure Visibility in AI Overviews and AI Mode

Language: English

Canonical HTML page: https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/

> Learn how to measure AI search visibility using Google Search Console, Generative AI reports, impression share, query groups, clicks, CTR and GEO analytics.

SEO · Artificial Intelligence

Over the past few years, the SEO industry has increasingly focused on optimizing websites for generative search. Terms such as AEO, GEO and AI SEO have emerged alongside new content strategies and monitoring tools.

Oleksandr Padalko · 08/12/2026 · 10 min read

![Raccoon SEO Studio mascot analyzing the Generative AI report in Google Search Console.](https://raccoon-studio.com.ua/images/blog/google-search-console-generative-ai-report.webp)

### Contents

1. [Key takeaways](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-1)
2. [1. What is the Generative AI Performance Report?](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-2)
3. [2. How Google counts generative search impressions](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-3)
4. [3. AI Clicks and AI CTR](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-4)
5. [4. Why chart and table totals may differ](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-5)
6. [5. AI Query Groups and semantic SEO](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-6)
7. [6. AI Impression Share](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-7)
8. [7. Web Multimodal and visual search](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-8)
9. [8. AI visibility does not equal traffic](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-9)
10. [9. Improving generative search visibility](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-10)
11. [10. The Raccoon SEO Studio methodology](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-11)
12. [11. Social platforms and combined analytics](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-12)
13. [12. Automating AI search analytics with n8n](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-13)
14. [13. Limitations of the new reports](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-14)
15. [Conclusion](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-15)
16. [FAQ](https://raccoon-studio.com.ua/en/blog/google-search-console-generative-ai-report/#gsc-section-16)

However, one fundamental question remained unanswered for a long time: how should businesses measure the results of these activities?

Traditional search analytics allows us to evaluate impressions, clicks, CTR, rankings and conversions. Generative answers change this model because users may obtain the information they need without visiting a website.

Dedicated Google Search Console reports make it possible to move from assumptions about AI visibility toward measurable performance data.

On December 1, 2026, Google announced another expansion of its reporting capabilities. SEO professionals can now examine generative search visibility, traffic and topical coverage in greater detail.

## Key takeaways

- The Generative AI Performance Report measures content performance in Google's generative features.

- AI Clicks and AI CTR help evaluate traffic.

- AI Query Groups organize semantically related searches.

- AI Impression Share measures the proportion of generative responses containing a link to a property.

- Web Multimodal supports visual search analysis.

- AI visibility should be evaluated alongside traffic, conversions and business outcomes.

## 1. What is the Generative AI Performance Report?

The Generative AI Performance Report is a dedicated Google Search Console report designed to analyze content performance within Google's generative features.

Google introduced the first dedicated reports on June 3, 2026. Their global rollout was completed by the end of August. The December update expanded the available metrics.

| Metric | What it measures |
| --- | --- |
| AI Impressions | Link impressions in generative features |
| AI Clicks | Clicks from generative features |
| AI CTR | Clicks relative to impressions |
| AI Query Groups | Groups of related search queries |
| AI Impression Share | Share of responses linking to a property |
| Property Groups | Combined performance of related properties |

The report does not replace traditional search analytics. It provides a more detailed view of a particular part of Google's search ecosystem.

## 2. How Google counts generative search impressions

A link included in a generative response is not necessarily a link that a user has actually seen.

Elements that require expansion or scrolling are subject to applicable visibility rules. A link hidden inside a collapsed element may only receive an impression after the user expands it.

It is important to distinguish between inclusion in a response, a recorded impression and a click.

### Diagram 1. From a generative answer to a conversion

1. Search query
2. Generative response
3. Source link
4. Recorded impression
5. Click
6. Website visit
7. Conversion

Search query → Generative response → Source link → Recorded impression → Click → Website visit → Conversion.

Users may leave this process at any stage.

Businesses should therefore evaluate not only how often their websites appear but also whether that visibility contributes to customer acquisition.

## 3. AI Clicks and AI CTR

Impressions describe visibility, while clicks help measure users' interest in visiting the original source.

CTR = clicks / impressions × 100%.

| Metric | Illustrative value |
| --- | --- |
| AI impressions | 10,000 |
| AI clicks | 180 |
| AI CTR | 1.8% |

These figures are hypothetical.

A low CTR does not necessarily indicate poor optimization. A generative answer may satisfy the user's informational needs.

Calculators, interactive tools, detailed research, current prices and practical examples can provide additional reasons to visit a website.

The objective is not to withhold useful information but to create value beyond a short generated answer.

## 4. Why chart and table totals may differ

Search Console uses different levels of data aggregation.

A chart may represent performance at the property level, while a table groups data by individual URLs.

If a generative response includes links to two pages on the same website, the property may receive one impression while individual pages receive impressions according to page-level counting rules.

| Aggregation level | Illustrative impressions |
| --- | --- |
| Entire property | 1 |
| Page A | 1 |
| Page B | 1 |
| Sum of table rows | 2 |

Adding all table rows does not necessarily reproduce the property-level total.

This distinction is particularly important when developing automated reporting systems.

## 5. AI Query Groups and semantic SEO

Generative search allows users to express complex questions in natural language.

Instead of searching for a short phrase such as “laser repair,” a user may describe the equipment model, fault symptoms, location and desired outcome.

AI Query Groups organize related searches into thematic clusters.

A topical cluster for cosmetic laser servicing could include diagnostics, error codes, cooling systems, handpiece repairs, preventive maintenance and repair costs.

This approach aligns with semantic SEO and the concept of topical authority.

At Raccoon SEO Studio, we view website architecture as a connected system of content, entities, services and expert knowledge.

We discuss this approach in more detail in our article about [semantic SEO, entities and topical authority](https://raccoon-studio.com.ua/en/blog/semantic-seo-entities-topical-authority/).

## 6. AI Impression Share

AI Impression Share represents the proportion of generative responses within a query group that contained at least one link to the relevant property.

AI Impression Share = responses linking to the property / all generative responses in the query group × 100%.

Suppose a query group generated 1,000 responses and 300 included a link to a website.

The illustrative impression share would be 30%.

Google presents this metric using five ranges.

| Range | Analytical interpretation |
| --- | --- |
| 0–20% | Lower visibility range |
| 20–40% | Limited or moderate presence |
| 40–60% | Middle visibility range |
| 60–80% | High presence |
| 80–100% | Upper visibility range |

These descriptions are proposed analytical interpretations, not Google's official quality ratings.

A hypothetical share of 30% would appear within the 20–40% range.

The metric is available for query groups with sufficient impressions, and the feature is being rolled out gradually.

The midpoint of a range should not be treated as an exact measurement. Impression share should not be confused with a search ranking.

### Diagram 2. AI Impression Share

Demonstration data: 1,000 generative responses.

30%70%

- Responses with a link: 300 (30%).

- Responses without a link: 700 (70%).

Google ranges

1. 0–20%
2. **20–40%**
3. 40–60%
4. 60–80%
5. 80–100%

1,000 generative responses:

- 300 contain a link to the property.

- 700 do not contain a link.

- Illustrative share: 30%.

- Search Console range: 20–40%.

## 7. Web Multimodal and visual search

Search behavior increasingly extends beyond text queries.

Users can search using photographs, screenshots and objects displayed on their screens.

Web Multimodal provides insights into the relevant segment of web search, including experiences associated with Google Lens and Circle to Search.

This reporting should be distinguished from the Generative AI Performance Report. Multimodal searches do not always produce generative answers.

| Industry | Potentially valuable content |
| --- | --- |
| Technical servicing | Equipment and fault photographs |
| Automotive | Before-and-after repair documentation |
| E-commerce | Original product photographs |
| Education | Diagrams and learning materials |
| Aesthetic services | Equipment and technology explanations |

Images should be supported by accurate alternative text, meaningful captions and relevant surrounding content.

Context helps explain what an image represents and why it matters.

## 8. AI visibility does not equal traffic

A high number of impressions does not guarantee a high number of customers.

| Metric | Website A | Website B |
| --- | --- | --- |
| AI impressions | 50,000 | 10,000 |
| AI clicks | 250 | 300 |
| AI CTR | 0.5% | 3% |
| Conversions | 5 | 15 |

Website A achieved broader visibility, while Website B generated more visits and conversions.

These are hypothetical figures.

Performance evaluation should reflect business objectives. For a local service business, qualified inquiries may be more valuable than broad informational reach.

## 9. Improving generative search visibility

Google's December recommendations emphasize content that demonstrates original experience and expertise.

Businesses can create such value through real case studies, original research, measurements, product comparisons, photographs of completed work, video demonstrations and current technical specifications.

Traditional technical SEO remains the foundation.

Accessible pages, clear website architecture, appropriate canonical URLs, internal linking, mobile optimization and relevant structured data support a reliable search infrastructure.

However, no individual technical file or structured data type guarantees inclusion in AI Overviews or AI Mode.

## 10. The Raccoon SEO Studio methodology

We propose four levels of analysis for evaluating AI SEO performance.

| Level | Metrics |
| --- | --- |
| Visibility | AI Impressions, Impression Share |
| Engagement | AI Clicks, AI CTR |
| Website performance | Sessions, interactions, key events |
| Business impact | Inquiries, calls, sales |

### Diagram 3. Raccoon AI Search Analytics Framework

1. **Visibility**
AI Impressions, Impression Share
2. **Engagement**
AI Clicks, AI CTR
3. **Website behavior**
Sessions, interactions, key events
4. **Business outcome**
Inquiries, calls, sales

Visibility → Engagement → Website behavior → Business outcome.

A practical baseline is to compare the latest 28 days with the previous 28 days.

Seasonal businesses should also consider year-over-year comparisons when sufficient historical data is available.

| Situation | Recommended action |
| --- | --- |
| Impressions increase without click growth | Review search intent and reasons to visit |
| Low Impression Share | Identify topical content gaps |
| High CTR | Study successful pages |
| Declining impressions | Review freshness, demand and indexing |
| Clicks without conversions | Evaluate landing pages |
| Growing multimodal search traffic | Develop visual content |

A metric changing after a website update does not automatically establish causation.

Seasonality, demand fluctuations and changes to Google's systems must also be considered.

## 11. Social platforms and combined analytics

Google is expanding reporting for verified YouTube, Instagram, TikTok and X platform properties.

Property Groups make it possible to evaluate related properties within a brand's broader digital presence.

An expert article can become the basis for a video demonstration, a short educational post or a professional discussion.

Each format should nevertheless provide independent value rather than simply duplicating another publication.

Google Favorites may help businesses develop a returning audience. Personalized visibility, however, does not guarantee improvements in general organic rankings.

## 12. Automating AI search analytics with n8n

Collecting performance data from multiple websites on a regular basis can be time-consuming.

At Raccoon SEO Studio, we are exploring how n8n could automate this process.

### Diagram 4. AI Visibility Monitor architecture

**Sources**

Google Search ConsoleGA4AI report exports

**Processing**

n8nData normalizationGoogle Sheets

**Output**

Analytical reportTelegram

Google Search Console + GA4 + AI report exports → n8n → Data normalization → Google Sheets → Analytical report → Telegram.

This architecture could support historical data storage, period comparisons, anomaly detection, topical gap analysis and content recommendations.

The availability of individual new AI metrics through the official Search Console API must be verified separately.

Where programmatic access is unavailable, supported data exports can provide an alternative.

This architecture is a proposed automation concept, not a claim that a finished product has already been deployed.

## 13. Limitations of the new reports

The new reports do not solve every GEO measurement challenge.

Important limitations include restricted query-level detail, impression share ranges, gradual feature availability, different aggregation levels and incomplete conversion attribution.

Google Search Console does not automatically measure visibility in ChatGPT, Perplexity or other independent AI systems.

Clicks from generative features are already included in the relevant overall search performance data. They should not be added to those totals a second time.

## Conclusion

The development of the Generative AI Performance Report represents an important stage in the evolution of search analytics.

SEO professionals can now examine generative visibility, topical coverage and traffic in greater detail.

Nevertheless, the fundamental principles remain unchanged: useful content, genuine experience, accurate information and technically accessible websites.

At Raccoon SEO Studio, we consider AI SEO an extension of technical and semantic SEO, supported by new content formats and analytical capabilities.

The most important measure of effectiveness remains the contribution of these activities to business development.

## FAQ

### What is the Generative AI Performance Report?

It is a Google Search Console report for analyzing content performance in Google's generative features.

### Can clicks from AI Overviews and AI Mode be measured?

Yes. The December 2026 update introduced clicks and CTR to generative performance reports.

### What is AI Impression Share?

It is the proportion of generative responses within a query group that included a link to a property.

### Why is Impression Share displayed as a range?

Google uses five ranges rather than displaying exact percentage values.

### Does a high Impression Share guarantee more customers?

No. Business outcomes also depend on clicks, audience quality, landing pages and conversions.

### Is llms.txt required for AI Overviews?

No. Google does not specify llms.txt as a requirement for generative search visibility.

### Does Search Console measure visibility in ChatGPT?

No. The report covers relevant Google generative features.

### Can AI visibility analytics be automated?

Yes, using supported APIs and data exports. Availability of specific metrics must be confirmed separately.

## Sources and Google documentation.

- [Google Search Central — Deeper insights into your Search generative AI and property group performance in Search Console, 01.12.2026](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)

- [Google Search Console Help — Generative AI performance report](https://support.google.com/webmasters/answer/16984139)

- [Google Search Console Help — Insights report](https://support.google.com/webmasters/answer/16308503)

- [Google Search Central — Google’s guide to optimizing for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

- [Google Search Central — How to be heard within the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation)

- [Google Search Central — Analyze social and video content in Search Console](https://developers.google.com/search/docs/monitor-debug/analyze-social-video-content)

- [Google Search Central — Introducing Search Generative AI performance reports in Search Console](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)

## About the author

![Oleksandr Padalko](https://raccoon-studio.com.ua/images/optimized/oleksandr-400.webp)

Oleksandr Padalko

Founder of Raccoon SEO Studio, Frontend Developer & SEO Engineer

Raccoon SEO Studio

Planning a new website or trying to understand why your existing site gets little organic traffic? Raccoon SEO Studio works with technical SEO, web development and website optimization.

[Studio services](https://raccoon-studio.com.ua/en/#services)

## Related articles

![Raccoon SEO Studio mascot analysing a semantic graph, entities and topical relationships within a website.](https://raccoon-studio.com.ua/images/blog/semantic-seo-entities-topical-authority.webp)

SEO · Artificial Intelligence · Automation

### [Semantic SEO in 2026–2027: Why Keywords Alone Are No Longer Enough for Business Visibility](https://raccoon-studio.com.ua/en/blog/semantic-seo-entities-topical-authority/)

Why keyword optimisation alone is no longer enough, how to build a semantic website structure and prepare a business for traditional and AI-powered search.

Oleksandr Padalko · 02/12/2026 · 21 min read
