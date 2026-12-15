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

declare const KedroEmbed: {
  readonly version: string;
  mount<Graph extends object>(element: HTMLElement, config: ViewerConfig<Graph>): {
    select(graph: Graph): void;
    destroy(): void;
  };
  createViewerRef<Graph extends object>(config: ViewerConfig<Graph>): ViewerRef<Graph>;
};
