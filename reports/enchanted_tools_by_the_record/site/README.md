# Enchanted Tools by the Record — publishable site

Static site for Vercel (Vercel project root directory: `reports/enchanted_tools_by_the_record/site`, no framework, no build step).
`index.html` is the final public version of `../enchanted_tools_by_the_record.html`. The internal "What Navigator had" and "Open checks" sections were removed, and a public "Limits" section was added in their place.

When embedded in an iframe, the page posts `{ftjReportHeight: h}` to the parent so the frame can be resized. In-page links post `{ftjScrollTo: y}` so the parent page can scroll.
