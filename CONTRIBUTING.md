# Contributing

Thanks for helping improve Awesome Genealogy. This is a **curated list**, not a complete directory; inclusion is an editorial decision based on direct relevance and usefulness, not an advertising opportunity.

## Scope and Editorial Review

- **Direct genealogy utility:** The resource must directly help people research family history; find, assess, cite, transcribe, or preserve historical records; build, manage, exchange, publish, or visualize genealogical data and family relationships; develop genealogy applications; or perform responsible genetic genealogy.
- **Generic media tools are out of scope:** General-purpose photo enhancement, AI portrait animation, video generation, greeting cards, and other family-themed creative services are not eligible solely because they can be used with ancestors' photos. A substantial, demonstrable genealogy-specific research, publishing, or data-preservation workflow is required.
- **Free or meaningful freemium only:** Paid-only resources are not eligible. Commercial and proprietary projects may be included only if they offer genuine, ongoing free genealogy functionality that is useful on its own. Optional paid upgrades or additional services are acceptable. Trials, one-off introductory credits, sample pages, previews, and token allowances designed solely to demonstrate a paid product do not qualify. Review free-tier limits in context: they must allow a practical genealogical workflow without requiring payment.
- **Disclosure of affiliation:** If you authored, own, work for, represent, or are paid to promote a resource, say so in the PR. Automated/AI-agent submissions must disclose whom they represent. Disclosed self-nominations are reviewed under the same standards but are never guaranteed inclusion.
- **Verifiability:** Prefer projects that are active or appropriately marked historical, documented, reputable, accessible for independent inspection, and useful for a well-defined task. The link must work; provide a demo, documentation, or concrete examples where appropriate. Claims about offline/local-only processing or privacy-sensitive genealogical data should be supported by accessible documentation or a verifiable implementation.
- **Safety, privacy, and consent:** Do not add unauthorized personal-data dumps, doxxing resources, credential-gated data mirrors, tools for bypassing access controls, or content encouraging misuse of data about living people, records, or DNA. Respect copyright and applicable law.

## Submission Guidelines

- Use the canonical project, organization, specification, or service URL, not a mirror or download aggregator.
- Add **one resource per pull request** where practical.
- Keep resources alphabetized within their section.
- Use a concise, useful, neutral description ending in a period. Avoid marketing language, ratings, exaggerated claims, and unverified privacy assurances.
- Identify commercial, experimental, regional, or historical status when relevant.
- Move eligible abandoned/superseded projects to **Historical Projects** rather than deleting useful references. Remove resources that no longer offer meaningful free access.

### Resource labels

Use the following labels **at the beginning of a resource's description** when verifiable:

- `Open Source`: source code is publicly available under an open-source license. A public code repository without an appropriate license is not sufficient proof.
- `Free`: the resource's listed core purpose is available at no charge.
- `Freemium`: a meaningful, ongoing free workflow exists, but enhanced capabilities, additional usage, output, or related services may cost money. A recurring allowance is acceptable only if it supports a genuinely useful genealogical task.

Use `Free` or `Freemium` for eligible applications and services, and additionally `Open Source` where confirmed. Do not submit paid-only resources. A free trial or preview is not a free tier; document the actual free features, limits, and any payment requirements with a first-party link. These classifications are independent: an open-source program may also offer a paid hosted tier. For an archive or standard, use `Free` only when its linked main resource is freely available. Avoid unsupported assertions about licenses or pricing. Absence of `Open Source` does **not** imply proprietary source code.

Example:

```md
- [Name](https://example.com/) - `Open Source` `Freemium` — Short neutral description.
```

## Quality Bar

A good entry should answer at least one of these questions:

- Does it help someone build, maintain, visualize, exchange, publish, or preserve a family tree or evidence attached to it?
- Does it help researchers find, evaluate, cite, organize, transcribe, or publish historical records?
- Does it help developers implement genealogy software, integrations, APIs, or interoperable data formats?
- Does it support genetic genealogy with clear privacy and consent expectations?

Simply being useful for family activities or photo-based gifts is not enough to meet this bar.

## Running Checks

From the repository root, run the catalog and link checks:

```sh
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
uvx --from git+https://github.com/Aws-Abdulsattar/Linkguard.git@186aacc69d4b56a110a4d4bb262f95f561b9e559 linkguard --internal-only --fail-on-empty .
```

CI also runs the pinned awesome-lint release (2.3.0); it temporarily adapts the centered HTML title for the linter without changing the committed README. Linkguard checks local Markdown file paths, images, and heading anchors; the catalog validator checks duplicate resources, section structure, labels, and descriptions.

A separate weekly or manually triggered Linkguard audit checks external URLs and permanent redirects. External availability (including rate limits, geography, or access restrictions) is not a PR merge gate; investigate findings before removing or replacing a resource. Do not automatically rewrite links.
