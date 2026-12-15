(() => {
  const base = document.currentScript.src;
  let loading;

  function assets() {
    const css = document.createElement("link");
    css.rel = "stylesheet";
    css.href = new URL("viewer.css", base);
    const script = document.createElement("script");
    script.src = new URL("viewer.js", base);
    const tags = [css, script];
    return Promise.all(tags.map(asset => new Promise((resolve, reject) => {
      asset.onload = resolve;
      asset.onerror = () => reject(Error("Unable to load the graph viewer."));
      document.head.append(asset);
    }))).catch(error => {
      for (const tag of tags) tag.remove();
      loading = undefined;
      throw error;
    });
  }

  // Check all choices before the host commits to this registry or its fallback.
  function readPipelines(registry) {
    if (registry?.viz_version !== VIZ_VERSION) throw new Error("The graph needs a different Kedro-Viz version.");
    const {pipelines} = registry;
    if (!pipelines || typeof pipelines !== "object" || Array.isArray(pipelines) || !Object.keys(pipelines).length) {
      throw new Error("Invalid pipeline registry.");
    }
    for (const [name, graph] of Object.entries(pipelines)) {
      if (!name || graph?.selected_pipeline !== name ||
          !["nodes", "edges", "layers", "tags", "pipelines"].every(key => Array.isArray(graph[key])) ||
          !Array.isArray(graph.modular_pipelines?.__root__?.children) ||
          !graph.nodes.every(node => typeof node?.id === "string" && typeof node.name === "string")) {
        throw new Error(`Invalid topology for ${name}.`);
      }
      const ids = new Set(graph.nodes.map(node => node.id));
      if (ids.size !== graph.nodes.length || !graph.edges.every(edge => ids.has(edge?.source) && ids.has(edge.target))) {
        throw new Error(`Invalid topology for ${name}.`);
      }
    }
    return pipelines;
  }

  function mount(element, {load, options, panel = element, onError = console.error}) {
    let viewer, selected, destroyed = false;
    // Viz cannot measure a graph under display:none.
    const render = () => viewer?.render(panel.hidden ? null : selected);
    const visibility = new MutationObserver(render);
    const observer = new IntersectionObserver(async entries => {
      if (!entries.some(entry => entry.isIntersecting)) return;
      observer.disconnect();
      try {
        // Host loaders may enable controls or replace a visible error.
        await (loading ??= assets());
        if (destroyed) return;
        const data = await load();
        if (destroyed) return;
        element.setAttribute("data-kedro-viz-embed", "");
        viewer = window.KedroEmbed.create(element, options);
        selected ??= data;
        visibility.observe(panel, {attributeFilter: ["hidden"]});
        render();
      } catch (error) {
        if (!destroyed) onError(error);
      }
    });
    observer.observe(element);
    return {
      select(data) { selected = data; render(); },
      destroy() {
        destroyed = true;
        observer.disconnect();
        visibility.disconnect();
        viewer?.destroy();
        viewer = null;
        element.removeAttribute("data-kedro-viz-embed");
      },
    };
  }
  // A callback ref lets the host own its React version and mount lifecycle.
  function createViewerRef(config) {
    let viewer;
    function ref(element) {
      // On rapid remount, a late layout request from the old graph can cancel
      // the new one in Viz 12.6's shared worker, leaving the graph blank.
      // We accept a page refresh for this edge case to avoid maintaining
      // a patch to Viz's worker lifecycle. Recheck when upgrading Viz.
      viewer?.destroy();
      viewer = element ? mount(element, config) : undefined;
    }
    ref.select = data => viewer?.select(data);
    return ref;
  }

  window.KedroEmbed = {version: VIZ_VERSION, readPipelines, mount, createViewerRef};
})();
