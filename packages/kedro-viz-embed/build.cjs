#!/usr/bin/env node
const {buildSync} = require("esbuild");
const {join, dirname} = require("node:path");
const {copyFileSync, readFileSync, writeFileSync} = require("node:fs");
const outdir = process.argv[2];
if (!outdir) throw Error("Usage: kedro-viz-embed OUTPUT_DIRECTORY");
const version = require("../../package.json").dependencies["@quantumblack/kedro-viz"];
buildSync({
  entryPoints: {viewer: join(__dirname, "viewer.jsx"), embed: join(__dirname, "embed.js")},
  bundle: true, minify: true, format: "iife", outdir, legalComments: "linked",
  // Viz treats host query keys such as "types" as initial graph filters.
  define: {"window.location.search": '""', jest: "undefined", "process.env.NODE_ENV": '"production"', VIZ_VERSION: JSON.stringify(version)},
  external: ["./graph-worker.js"], // Jest-only import in Viz 12.6
  inject: [join(__dirname, "viewer-environment.js")],
});
const stylesheet = join(outdir, "viewer.css");
const css = readFileSync(stylesheet, "utf8").replace(/^@charset "UTF-8";/, "");
writeFileSync(stylesheet, `@scope ([data-kedro-viz-embed]) {
${css}
}
`);

const viz = join(dirname(require.resolve("@quantumblack/kedro-viz")), "../../..");
for (const name of ["LICENSE.md", "COPYING.txt"]) copyFileSync(join(viz, name), join(outdir, name));
