interface ViewerConfig<Graph extends object> {
  load(): Graph | Promise<Graph>;
  panel?: HTMLElement;
  options?: object;
  onError?(error: unknown): void;
}

interface ViewerRef<Graph> {
  (element: HTMLElement | null): void;
  select(graph: Graph): void;
}

interface PipelineGraph {
  selected_pipeline: string;
  nodes: {id: string; name: string}[];
  edges: {source: string; target: string}[];
  layers: unknown[];
  tags: unknown[];
  pipelines: unknown[];
  modular_pipelines: {__root__: {children: unknown[]}};
}

declare const KedroEmbed: {
  readonly version: string;
  readPipelines(registry: unknown): Record<string, PipelineGraph>;
  mount<Graph extends object>(element: HTMLElement, config: ViewerConfig<Graph>): {
    select(graph: Graph): void;
    destroy(): void;
  };
  createViewerRef<Graph extends object>(config: ViewerConfig<Graph>): ViewerRef<Graph>;
};
