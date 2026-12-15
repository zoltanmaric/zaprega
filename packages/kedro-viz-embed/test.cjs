const assert = require("node:assert/strict");
const {writeFileSync} = require("node:fs");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright");

const sample = require("./sample.cjs");

async function verifyRetry(browser, failedAsset) {
  const page = await browser.newPage();
  let fail = true;
  await page.route("https://host.test/**", route => {
    const file = new URL(route.request().url()).pathname.slice(1);
    if (fail && file === failedAsset) return route.fulfill({status: 404});
    return route.fulfill({path: "dist/" + file});
  });
  await page.goto("https://host.test/index.html");
  await page.evaluate(graph => {
    const panel = document.querySelector("section");
    panel.hidden = false;
    window.loads = 0;
    window.start = () => KedroEmbed.mount(panel.firstChild, {
      options: {theme: "dark"},
      load() {
        window.loads++;
        return graph;
      },
      onError(error) { document.querySelector("#host").textContent = error.message; },
    });
    window.viewer = start();
  }, sample("retry"));
  await page.getByText("Unable to load the graph viewer.", {exact: true}).waitFor();
  assert.equal(await page.evaluate(() => window.loads), 0);
  fail = false;
  await page.evaluate(() => {
    viewer.destroy();
    window.viewer = start();
  });
  await page.locator('.pipeline-flowchart__nodes [data-id="retry"]').waitFor();
  await page.locator("section > div > .kui-theme--dark").waitFor();
  assert.equal(await page.evaluate(() => window.loads), 1);
  await page.close();
}

async function verifyRegistry(page) {
  const valid = sample("first");
  const read = graph => page.evaluate(graph => KedroEmbed.readPipelines({
    viz_version: KedroEmbed.version, pipelines: {first: graph},
  }), graph);
  assert.deepEqual(await read(valid), {first: valid});
  const unnamed = {...valid, tags: [{id: "tag", name: null}], pipelines: [{id: "first"}]};
  assert.deepEqual(await read(unnamed), {first: unnamed});
  await assert.rejects(page.evaluate(() => KedroEmbed.readPipelines({viz_version: "old"})), /different Kedro-Viz/);
  await assert.rejects(page.evaluate(() => KedroEmbed.readPipelines({
    viz_version: KedroEmbed.version, pipelines: {},
  })), /Invalid pipeline registry/);
  const root = valid.modular_pipelines.__root__;
  const children = entries => ({...valid, modular_pipelines: {__root__: {...root, children: entries}}});
  for (const graph of [null, sample("second"), {...valid, edges: null}, {...valid, modular_pipelines: {}},
    {...valid, tags: [{id: "tag", name: 42}]}, {...valid, pipelines: [{id: "first", name: 42}]},
    {...valid, modular_pipelines: {__root__: {...root, name: 42}}},
    {...valid, tags: [null]}, {...valid, pipelines: [null]}, {...valid, layers: [null]},
    {...valid, nodes: [{...valid.nodes[0], tags: [null]}]},
    children([null]), children([{id: "missing", type: "task"}]),
    children([{id: "missing", type: "modularPipeline"}]),
    {...valid, modular_pipelines: {...valid.modular_pipelines, nested: {...root, id: "nested", children: [null]}}},
    {...valid, nodes: [...valid.nodes, ...valid.nodes]}, {...valid, edges: [{source: "first", target: "missing"}]}]) {
    await assert.rejects(read(graph), /Invalid topology for first/);
  }
}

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
    await verifyRegistry(page);
    await page.emulateMedia({colorScheme: "light"});
    await page.addStyleTag({content: ":root { color-scheme: dark }"});
    await page.evaluate(graph => {
      const panel = document.querySelector("section");
      window.viewer = KedroEmbed.mount(panel.firstChild, {
        panel, load: () => graph, options: {display: {globalNavigation: false}},
        onError: error => console.error(error),
      });
    }, sample("first"));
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
    await page.locator("section > div > .kui-theme--dark").waitFor();
    await verifyHost();
    await page.evaluate(graph => viewer.select(graph), sample("second"));
    await node("second").waitFor();
    await show(true);
    await node("second").waitFor({state: "detached"});
    await page.emulateMedia({colorScheme: "dark"});
    await page.addStyleTag({content: ":root { color-scheme: light }"});
    await show(false);
    await node("second").waitFor();
    await page.locator("section > div > .kui-theme--light").waitFor();
    assert.equal(page.url(), url);
    await page.evaluate(() => viewer.destroy());
    assert.equal(await node("second").count(), 0);
    await verifyHost();
    assert.deepEqual(errors, []);
    await verifyRetry(browser, "viewer.css");
    await verifyRetry(browser, "viewer.js");
  } finally { await browser.close(); }
}
test().catch(error => { console.error(error); process.exitCode = 1; });
