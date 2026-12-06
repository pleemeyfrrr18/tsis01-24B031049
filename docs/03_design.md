# Design
Single-page static HTML/CSS/JavaScript. content.js contains three parallel dictionaries; app.js renders text using textContent and native DOM elements. styles.css owns appearance. No backend or build pipeline; src maps directly to InfinityFree htdocs.
After the 2026-12-06 refactoring, render validates the locale and delegates to updateMetadata, updateText, updateLists, updateProjects, updateNavigation, updateLanguageControls and saveLanguage. Initialization retains guarded preference loading, event binding and language-button activation. These are JavaScript functions, not classes.
Navigation: anchor links preserve document context. Language controls remain visible on mobile; no hidden menu required. Switching updates html lang, title, description, content and button state without changing the URL hash. Preference stored in localStorage with guarded access; RU is fallback.
## Decisions and trade-offs
1. Buildless static site: simple deployment and small attack surface; no private areas or server processing.
2. Single-page layout: fast exploration and shared language state; longer scrolling than separate pages.
3. Dictionary rendering: translations separated from presentation; JavaScript required for switching, with meaningful RU fallback content in HTML.
4. User-supplied portrait in metadata-free WebP: personal identity and matching night palette; adds 148 KB. Iteration 2 replaces the initial CSS illustration after the DNG became available.
## Visual direction
Deep plum background, lavender typography accents, amber lighting, editorial headings, generous spacing, grid-based desktop layout collapsing on mobile. Reduced-motion preference respected.
Editable UML sources: diagrams/sequence.puml and diagrams/components.puml. Generated SVG/PNG files share those basenames. The component diagram models actual files and browser storage rather than invented classes. The sequence diagram follows render and its extracted helpers, including storage failure handling.
Sitemap: diagrams/sitemap.mmd (original map) and sitemap.puml (render source), with SVG/PNG exports. Desktop/mobile wireframes: diagrams/wireframes.svg (editable) and wireframes.png. PlantUML is a documentation build tool, not a site dependency.
