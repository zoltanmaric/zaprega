/// <reference types="@zoltanmaric/kedro-viz-embed" />
import {StrictMode, useState, version} from "react";
import {createRoot} from "react-dom/client";

declare const sample: (id: string) => {selected_pipeline: string};

function Host() {
  const [visible, setVisible] = useState(false);
  const pipelines = KedroEmbed.readPipelines({
    viz_version: KedroEmbed.version, pipelines: {first: sample("first"), second: sample("second")},
  });
  const [viewer] = useState(() => KedroEmbed.createViewerRef({
    load: () => pipelines.first,
    options: {display: {globalNavigation: false}},
  }));
  return <>
    <button onClick={() => setVisible(!visible)}>Toggle React {version}</button>
    <button onClick={() => viewer.select(pipelines.second)}>Switch</button>
    {visible && <div ref={viewer} style={{height: 600, position: "relative"}} />}
  </>;
}

createRoot(document.getElementById("root")!).render(<StrictMode><Host /></StrictMode>);
