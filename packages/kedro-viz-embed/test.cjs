const assert = require("node:assert/strict");
const {writeFileSync} = require("node:fs");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright");

async function test() {
  writeFileSync("dist/index.html", '<iframe title="Host frame"></iframe><aside id="host"></aside><section hidden><div style="height:600px;position:relative"></div></section><script src="embed.js"></script>');
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    page.on("console", m => { if (m.type() === "error") errors.push(m.text()); });
    page.on("request", r => { if (r.url().startsWith("http")) errors.push(r.url()); });
    const url = pathToFileURL("dist/index.html").href + "?host=test#pipeline";
    await page.goto(url);
    await page.evaluate(() => {
      const panel = document.querySelector("section");
      window.sample = id => ({
        selected_pipeline: id, pipelines: [{id, name: id}], tags: [], layers: [], edges: [],
        nodes: [{id, name: id, type: "task", tags: [], pipelines: [id], modular_pipelines: []}],
        modular_pipelines: {__root__: {id: "__root__", name: "__root__", inputs: [], outputs: [],
          children: [{id, type: "task"}]}},
      });
      window.viewer = KedroEmbed.mount(panel.firstChild, {
        panel, load: () => sample("first"), options: {display: {globalNavigation: false}},
        onError: error => console.error(error),
      });
    });
    assert.equal(await page.locator('script[src$="viewer.js"]').count(), 0);
    const show = hidden => page.locator("body > section").evaluate((el, value) => el.hidden = value, hidden);
    const node = id => page.locator('.pipeline-flowchart__nodes [data-id="' + id + '"]');
    const verifyHost = async () => {
      assert(await page.locator("iframe[title='Host frame']").isVisible());
      assert.equal(await page.locator("#host").evaluate(el => getComputedStyle(el).boxSizing), "content-box");
    };
    await verifyHost();
    await show(false);
    await node("first").waitFor();
    await verifyHost();
    await page.evaluate(() => viewer.select(sample("second")));
    await node("second").waitFor();
    await show(true);
    await node("second").waitFor({state: "detached"});
    await show(false);
    await node("second").waitFor();
    assert.equal(page.url(), url);
    await page.evaluate(() => viewer.destroy());
    assert.equal(await node("second").count(), 0);
    await verifyHost();
    assert.deepEqual(errors, []);
  } finally { await browser.close(); }
}
test().catch(error => { console.error(error); process.exitCode = 1; });
