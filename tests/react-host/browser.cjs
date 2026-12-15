const assert = require("node:assert/strict");
const {writeFileSync} = require("node:fs");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright");
const {buildSync} = require("esbuild");
const sample = require("../../sample.cjs");

async function test() {
  buildSync({entryPoints: ["host.tsx"], bundle: true, jsx: "automatic", outfile: "dist/host.js"});
  writeFileSync("dist/host.html", `<div id="root"></div><script src="embed.js"></script>
    <script>const sample = ${sample}</script><script src="host.js"></script>`);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", error => errors.push(error.message));
    page.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
    page.on("requestfailed", request => errors.push(request.url()));
    const url = pathToFileURL("dist/host.html").href + "?types=data#how-it-works";
    await page.goto(url);
    await page.addStyleTag({content: "#root { color-scheme: dark }"});
    const toggle = page.getByText("Toggle React 19.2.4");
    const node = id => page.locator(`.pipeline-flowchart__nodes [data-id="${id}"]`);
    await toggle.click();
    await node("first").waitFor();
    await page.getByText("Switch").click();
    await node("second").waitFor();
    await page.locator("#root .kui-theme--dark").first().waitFor();
    await toggle.click();
    await node("second").waitFor({state: "detached"});
    await toggle.click();
    await node("first").waitFor();
    assert.equal(page.url(), url);
    assert.deepEqual(errors, []);
  } finally { await browser.close(); }
}
test().catch(error => { console.error(error); process.exitCode = 1; });
