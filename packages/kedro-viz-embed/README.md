# Kedro-Viz embed

Run `npm ci`, `npx playwright install chromium` and `npm test` at the repository root.
The browser test uses a standalone page and a pair of one-operation pipelines.

Install the npm package as a build dependency and run `kedro-viz-embed public/graph`.
Serve the complete output directory, including notices. Give the graph container a nonzero
height and relative positioning. Load `graph/embed.js` before your page script.

```js
const viewer = KedroEmbed.mount(container, {
  panel, // the ancestor whose hidden attribute controls the view
  load: () => registry.pipelines[selector.value],
  options: {theme: "light", display: {globalNavigation: false}},
  onError: error => { status.textContent = error.message; },
});
selector.onchange = () => viewer.select(registry.pipelines[selector.value]);
```

When the container enters the viewport, the loader fetches the viewer script
and stylesheet together. It calls `load` only after both succeed, so the host
can safely update its controls without masking an asset error.
Pass the graph for one pipeline at a time. Compare the producer version with
`KedroEmbed.version`. Call `viewer.destroy()` when removing the host.
The host owns selection controls, data fetching, provenance and CSS.
The viewer runs its own React 18 root and loads assets relative to the loader,
including on offline pages. Only mount one graph at a time.

Viz 12.6 mounts a browser router even with global navigation disabled. The
[build injection](viewer-environment.js) suppresses history writes and the
deployment metadata request inside the viewer. Retest these on upgrades.


The host validates its graph before returning it from the loader callback.
A failed asset load calls the error handler. Destroy the failed mount before
retrying with a new mount. Viewer CSS uses `@scope` and requires a browser
that supports it.

```mermaid
flowchart LR
    npm["npm build command"] --> assets["Static loader, viewer and scoped CSS"]
    assets --> host["Host page"]
    graph["Host-validated pipeline graph"] --> loader["Lazy loader"]
    host --> loader
    loader --> view["Kedro-Viz in a React root"]
```
