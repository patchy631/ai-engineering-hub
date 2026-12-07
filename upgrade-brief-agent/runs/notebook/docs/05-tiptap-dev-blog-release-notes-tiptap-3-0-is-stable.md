---
source: "https://tiptap.dev/blog/release-notes/tiptap-3-0-is-stable"
title: "Tiptap 3.0 is stable"
vendor: "nimble"
cost_usd: 0.001
cost_source: "estimated"
fetched_at: "2026-11-30T19:50:52+00:00"
---

https://tiptap.dev/

Platform

Tiptap Platform

* * *

[AI Toolkit

AI editing for documents](https://tiptap.dev/product/ai-toolkit)[Editor

Human editing, open source](https://tiptap.dev/product/editor)[Document layer

Shared document foundation](https://tiptap.dev/product/documents)[Collaboration

Real-time collaboration](https://tiptap.dev/product/collaboration)

[Review

Track changes + Comments](https://tiptap.dev/product/review)[Compare

Compare versions and documents](https://tiptap.dev/product/compare)[Page Layout

Paginated, print-ready documents](https://tiptap.dev/product/page-layout)[Conversion

DOCX, PDF, and Markdown](https://tiptap.dev/product/conversion)

UI Components

* * *

[Components

Building blocks for your editor](https://tiptap.dev/product/ui-components)[Templates

Ready-made React editors](https://tiptap.dev/product/ui-components#templates)

Resources

Stay updated

* * *

[Product updates](https://tiptap.dev/blog/release-notes)[Roadmap](https://tiptap.dev/roadmap)[Developer changelog](https://tiptap.dev/docs/resources/changelog)

Learn

* * *

[Product guides](https://tiptap.dev/blog#product-guides)[Open source to Platform](https://tiptap.dev/open-source-to-platform)[Legal document automation](https://tiptap.dev/use-cases/document-automation-for-legal)

Explore

* * *

[Customers](https://tiptap.dev/customers)[Experiments](https://tiptap.dev/experiments)[Insights](https://tiptap.dev/blog/insights)

Compare

* * *

[Tiptap vs other editors](https://tiptap.dev/alternatives)[Build vs buy](https://tiptap.dev/knowledge/build-vs-buy-calculate-your-costs)[ROI calculator](https://tiptap.dev/contact-sales#cost-calculator)

[Enterprise](https://tiptap.dev/enterprise)[Docs](https://tiptap.dev/docs)[Pricing](https://tiptap.dev/pricing)

[Contact sales](https://tiptap.dev/contact-sales)[Log in](https://cloud.tiptap.dev/login)

https://tiptap.dev/discord[32k](https://tiptap.dev/github)

* * *

[Contact sales](https://tiptap.dev/contact-sales)[Log in](https://cloud.tiptap.dev/login)[Sign up](https://cloud.tiptap.dev/register)

![](https://cdn.prod.website-files.com/649fb1e58cd0c1375ad3909b/686ed4b38053be4cc4b6fc1c_tiptap_editor-3_blog.jpg)

Release notes

# Tiptap 3.0 is stable

That went quickly! After two months in beta, we’re announcing the release of the stable version of Tiptap 3.0. With over nine million downloads per month on npm, we hope this update will make many developers very happy.

![](https://cdn.prod.website-files.com/649fb1e58cd0c1375ad3909b/657763ed3b2c74b46dd447c6_philipisik.jpg)

Written by

Philip Isik

Published

July 12, 2025

## Everything that changed in 3.0

Tiptap 3.0 comes with a bunch of improvements, cleanup, and a few breaking changes you’ll want to be aware of. Here’s what’s new.

### **Highlights**

| Area | What changed |
| --- | --- |
| Meta‑packages | We bundled common extensions into @tiptap/extensions, @tiptap/extension‑list, @tiptap/extension‑table, and @tiptap/extension‑text‑style. Less boilerplate, better tree-shaking. |
| UI / Menus | All floating menus now use **Floating UI**. Smaller bundle, better positioning, same API (just rename tippyOptions to options). |
| Pro → OSS | Features like Drag-handle, Emoji, Math, File Handling, and more are now open-source. |
| Server‑friendly | You can now create editors without DOM elements. Great for SSR frameworks like Next.js and Nuxt. |
| Static Renderer | Convert Tiptap content to HTML, Markdown, React components, or your own format with @tiptap/static-renderer. |
| Starter Kit | Now includes **Link**, **ListKeymap**, and **Underline** out of the box. One install, ready to go. |

[What’s new →](https://tiptap.dev/docs/resources/whats-new)

### **⚠️ Breaking changes**

| What changed | What you need to do |
| --- | --- |
| Lists | Use @tiptap/extension‑list and the new ListKit. |
| Tables | Same deal: @tiptap/extension‑table and TableKit. |
| Undo/Redo | It’s now UndoRedo inside @tiptap/extensions. |
| Text styling | Use the new @tiptap/extension‑text‑style package and TextStyleKit. |
| Placeholder | The considerAnyAsEmpty option is gone. |
| UMD builds | We ship ESM and CJS only now. |
| Collab Caret | Renamed to @tiptap/extension‑collaboration‑caret. |
| Floating UI | Add this peer dep: npm i @floating-ui/dom@^1.6.0 |

[Upgrade guide →](https://tiptap.dev/docs/guides/upgrade-tiptap-v2)

### Core API improvements

*   `insertContent` and `insertContentAt` no longer split paragraphs into ghost nodes
*   `setContent` and `clearContent` now emit updates
*   TypeScript types are stricter and smarter
*   `unmount()` lets you cleanly reuse an editor
*   New MarkView system for rendering inline UI (like color pickers)
*   New helpers: `delete`, `canInsertNode`, and attribute validators
*   DevTools toggle with `enableDevTools: true`
*   Better transaction deduping to save CPU cycles

### Extension updates

| Extension | Update |
| --- | --- |
| HorizontalRule | can() now returns correct insertability |
| Image | Now supports width and height |
| Link | Supports multiple triggers like @, #, etc. |
| Mention | Supports multiple triggers like @, #, etc. |
| TextAlign | Added toggleTextAlign command |
| Task List | Optional accessibility labels for checkboxes |
| Math Caret | Now nodes (not marks) for better performance; migrate with migrateMathStrings() |
| YouTube | Better URL matching |
| Emoji | Now outputs alt text for screen readers |

### **Fixes and polish**

*   Drag-and-drop shows proper previews and doesn’t wipe content from non-editable editors
*   Floating menus clean up resize listeners on destroy
*   Cut bugs, plugin unregistration bugs, Jest + ESM issues: gone
*   Image insert handling is smoother, especially for multiple files

## What’s next for the open-source core

Tiptap 3.0 will slowly make its way into apps over the coming months and years. Meanwhile, we’re already working on the next batch of features for the 3.x line:

### **Markdown support**

You’ll be able to load and export content as Markdown, like `renderMarkDown()` and `parseMarkDown()`. This helps with markdown-based workflows and makes life easier for LLMs.

### **Decorations API**

A Decorations API allows you to influence document presentation without altering its content, providing an intuitive way to add visual enhancements beyond complex ProseMirror internals.

### **Content migrations**

Content migrations will allow you to rewrite your document JSON to align with your current schema, facilitating document updates during schema changes with fully customizable solutions tailored to your needs.

## **UI components and templates now run on 3.0**

The Tiptap UI components and the simple editor template are already using 3.0 under the hood. If you’re building on top of them, you’re already set up for the future.

## **Join the community**

Tiptap is built with and for the open-source community. If you’re using Tiptap or building something cool on top of it, we’d love to hear from you:

*   [Tiptap Discord](https://tiptap.dev/discord)
*   [Tiptap on X](https://x.com/tiptap_editor)
*   [Tiptap on BlueSky](https://bsky.app/profile/tiptap.dev)
*   [Tiptap GitHub](https://tiptap.dev/github)

Thanks for building with us,
The Tiptap Team

## In this article

* * *

## Related notes

[All](https://tiptap.dev/blog/release-notes)

[August 6, 2026

### Search and replace for Tiptap

![](https://cdn.prod.website-files.com/649fb1e58cd0c1375ad3909b/6a748529bcfa8cd0b89fa92a_search-and-replace-blog.jpg)![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/65775cb5ed6b7ece787d3b26_tiptap_image_placeholder.png)](https://tiptap.dev/blog/release-notes/search-and-replace-for-tiptap)

[July 15, 2026

### AI Toolkit, now in beta – plus 100 free licenses

![](https://cdn.prod.website-files.com/649fb1e58cd0c1375ad3909b/6a50fcb074fd8f39336042a3_ai-toolkit-beta-blog.jpg)![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/65775cb5ed6b7ece787d3b26_tiptap_image_placeholder.png)](https://tiptap.dev/blog/release-notes/ai-toolkit-now-in-beta)

[May 8, 2026

### Hocuspocus 4 stable release

![](https://cdn.prod.website-files.com/649fb1e58cd0c1375ad3909b/69fdf3d09cbdf84d160c08f4_hocuspocus-v4-blog.jpg)![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/65775cb5ed6b7ece787d3b26_tiptap_image_placeholder.png)](https://tiptap.dev/blog/release-notes/hocuspocus-4-stable-release)

*   Product
*   [Editor](https://tiptap.dev/product/editor)
*   [Collaboration](https://tiptap.dev/product/collaboration)
*   [AI Toolkit](https://tiptap.dev/product/ai-toolkit)
*   [Conversion](https://tiptap.dev/product/conversion)
*   [Documents](https://tiptap.dev/product/documents)
*   [Pricing](https://tiptap.dev/pricing)
*   [Roadmap](https://tiptap.dev/roadmap)

*   Company
*   [Enterprise](https://tiptap.dev/enterprise)
*   [Blog](https://tiptap.dev/blog)
*   [Contact us](mailto:humans@tiptap.dev?subject=Mail%20for%20the%20humans%20at%20Tiptap)

*   Docs
*   [Platform](https://tiptap.dev/docs)
*   [UI Components](https://tiptap.dev/docs/ui-components/getting-started/overview)
*   [Extensions](https://tiptap.dev/docs/editor/extensions/overview)
*   [Examples](https://tiptap.dev/docs/editor/examples/default)
*   [Dev guides](https://tiptap.dev/docs/guides)
*   [Hocuspocus](https://tiptap.dev/docs/hocuspocus/introduction)

*   Resources
*   [Release notes](https://tiptap.dev/blog/release-notes)
*   [Tiptap vs other editors](https://tiptap.dev/alternatives)
*   [Experiments](https://tiptap.dev/experiments)
*   [Pro license](https://tiptap.dev/pro-license)
*   [MIT license](https://github.com/ueberdosis/tiptap/blob/main/LICENSE.md)
*   [Security](https://tiptap.dev/security)
*   [Trust center](http://trust.tiptap.dev/)

*   Connect
*   [GitHub](https://tiptap.dev/github)
*   [Discord](https://tiptap.dev/discord)
*   [X](https://twitter.com/tiptap_editor)
*   [LinkedIn](https://www.linkedin.com/company/tiptapdev/)
*   [Bluesky](https://bsky.app/profile/tiptap.dev)
*   [Youtube](https://www.youtube.com/@tiptap-editor)

![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/6ad0a0c18d20e7e58f2d19f1_soc2-badge-framed-neg.svg)

SOC 2 Type II

Enterprise-ready security

![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/6ad0a0c0bf1b561bffa8971d_hipaa-badge-framed-neg.svg)

HIPAA compliant

Healthcare-ready security

![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/6ad0a0c0018cb497b639e8b3_ggdpr-badge-framed-neg.svg)

GDPR compliant

EU hosting available

![](https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/6ad0a0c0a6366c38cf055d4e_ycombinator-badge-framed-neg.svg)

Y Combinator

Batch S23

© 2026 Tiptap

[System status](https://status.tiptap.dev/)[Privacy policy](https://tiptap.dev/privacy-policy)[Terms](https://tiptap.dev/terms-of-service)[Legal notice](https://tiptap.dev/legal-notice)
