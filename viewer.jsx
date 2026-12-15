import React from "react";
import {createRoot} from "react-dom/client";
import KedroViz from "@quantumblack/kedro-viz";
import "@quantumblack/kedro-viz/lib/styles/styles.min.css";

window.KedroEmbed.create = (element, options) => {
  const root = createRoot(element);
  return {
    render(data) {
      const scheme = getComputedStyle(element).colorScheme;
      const theme = scheme === "dark" || (scheme.includes("dark") && matchMedia("(prefers-color-scheme: dark)").matches)
        ? "dark" : "light";
      root.render(data && <KedroViz data={data} options={{theme, ...options}} />);
    },
    destroy() { root.unmount(); },
  };
};
