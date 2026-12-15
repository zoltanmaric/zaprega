# Kedro-Viz embed

Run `npm ci`, `npx playwright install chromium` and `npm test` in this directory.
The browser test uses a standalone page and a pair of one-operation pipelines.

To install from a pinned Zaprega checkout, run `npm pack` in this directory.
In the consuming project, install the resulting archive with
`npm install --save-dev /path/to/zoltanmaric-kedro-viz-embed-0.2.1.tgz`.
For a shared build, pin a stable URL for that archive in the consumer lockfile.

Use the installed CLI and run `kedro-viz-embed public/graph`.
Serve the complete output directory, including notices. Give the graph container a nonzero
height and relative positioning. Load `graph/embed.js` before your page script.

```js
const pipelines = KedroEmbed.readPipelines(registry);
const viewer = KedroEmbed.mount(container, {
  panel, // the ancestor whose hidden attribute controls the view
  load: () => pipelines[selector.value],
  options: {display: {globalNavigation: false}},
  onError: error => { status.textContent = error.message; },
});
selector.onchange = () => viewer.select(pipelines[selector.value]);
```

When the container enters the viewport, the loader fetches the viewer script
and stylesheet together. It calls `load` only after both succeed, so the host
can safely update its controls without masking an asset error.
The viewer reads the container’s inherited CSS `color-scheme` when rendering.
Set the page to `dark` or `light`, or allow both to follow browser preference.
An explicit `options.theme` takes precedence. Call `viewer.destroy()` when removing the host.
The host owns selection controls, data fetching, provenance and CSS.
The viewer runs its own React 18 root and loads assets relative to the loader,
including on offline pages. Only mount one graph at a time.

Viz 12.6 mounts a browser router even with global navigation disabled. The
[build injection](viewer-environment.js) suppresses history writes and the
deployment metadata request inside the viewer. The [build](build.cjs) also
hides the host query string from Viz so host parameters cannot filter out
pipeline tasks. Retest these overrides on upgrades.

For a named registry, pass `{viz_version, pipelines}` to `readPipelines` before
offering its choices. It returns the map keyed by pipeline name and throws on
a version mismatch, missing flowchart arrays, a missing root, mismatched
selection, malformed tag or module entries, duplicate node IDs or dangling
edges and child references. The host chooses how to
recover and verifies its own revision and publication metadata. A host that
already has a single graph can still pass it directly to the loader.
A failed asset load calls the error handler. Destroy the failed mount before
retrying with a new mount. Viewer CSS uses `@scope` and requires a browser
that supports it.

```mermaid
flowchart LR
    npm["npm build command"] --> assets["Static loader, viewer and scoped CSS"]
    assets --> host["Host page"]
    host -->|Named registry| check["readPipelines"]
    check -->|Validated choices| host
    host -->|Selected graph| loader["Lazy loader"]
    host -->|DOM mount or React callback ref| loader
    loader --> view["Kedro-Viz in a React root"]
    host -->|Container color scheme or explicit theme| view
```

## React hosts

Load the same `embed.js` before the application. Include the package declarations
with `/// <reference types="@zoltanmaric/kedro-viz-embed" />` in the host's declaration file.
Keep one stable callback ref per graph container. React calls it with the element
on mount and with null on removal. Each mount calls the host loader again, so
read the current selection there. Call `viewer.select(graph)` to change a mounted graph.

```tsx
const [viewer] = useState(() => KedroEmbed.createViewerRef({
  load: loadValidatedSelection,
  options: {display: {globalNavigation: false}},
  onError: showGraphError,
}));
return <div className="graph" ref={viewer} />;
```

The [React 19 test host](tests/react-host/host.tsx) consumes the packed viewer
in Strict Mode. After the package setup, run the following in this directory.

```sh
npm ci --prefix tests/react-host
npm pack --pack-destination tests/react-host
npm install --prefix tests/react-host --no-save tests/react-host/*.tgz
npm test --prefix tests/react-host
```
