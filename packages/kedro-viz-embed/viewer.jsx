import React from "react";
import {createRoot} from "react-dom/client";
import KedroViz from "@quantumblack/kedro-viz";
import "@quantumblack/kedro-viz/lib/styles/styles.min.css";

window.KedroEmbed.create = (element, options) => {
  const root = createRoot(element);
  return {
    render(data) { root.render(data && <KedroViz data={data} options={options} />); },
    destroy() { root.unmount(); },
  };
};
