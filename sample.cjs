module.exports = id => ({
  selected_pipeline: id, pipelines: [{id, name: id}], tags: [], layers: [], edges: [],
  nodes: [{id, name: id, type: "task", tags: [], pipelines: [id], modular_pipelines: []}],
  modular_pipelines: {__root__: {id: "__root__", name: "__root__", inputs: [], outputs: [],
    children: [{id, type: "task"}]}},
});
