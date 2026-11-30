import type { Block, TocItem } from "./types";

export interface ChapterBody {
  blocks: Block[];
  toc: TocItem[];
}

export interface ChapterPack {
  id: string;
  docs: Record<string, ChapterBody>;
}

type Loaded = ChapterPack & { CONTENT?: ChapterPack };

function asPack(mod: Loaded): ChapterPack {
  const pack = mod && mod.CONTENT ? mod.CONTENT : mod;
  if (!pack || !pack.docs) {
    throw new Error("chapter pack missing");
  }
  return pack;
}

const loading = new Map<string, Promise<ChapterPack>>();

function requestPack(packageId: string): Promise<ChapterPack> {
  // Paths are string literals so the miniprogram bundler can see each subpackage.
  switch (packageId) {
    case "roadmap":
      return require.async("../packages/roadmap/content").then(asPack);
    case "getting-started":
      return require.async("../packages/getting-started/content").then(asPack);
    case "cs-basics":
      return require.async("../packages/cs-basics/content").then(asPack);
    case "cs-theory":
      return require.async("../packages/cs-theory/content").then(asPack);
    case "programming-basics":
      return require.async("../packages/programming-basics/content").then(asPack);
    case "java":
      return require.async("../packages/java/content").then(asPack);
    case "microservices":
      return require.async("../packages/microservices/content").then(asPack);
    case "ai":
      return require.async("../packages/ai/content").then(asPack);
    case "programming":
      return require.async("../packages/programming/content").then(asPack);
    case "web":
      return require.async("../packages/web/content").then(asPack);
    case "systems":
      return require.async("../packages/systems/content").then(asPack);
    case "devops":
      return require.async("../packages/devops/content").then(asPack);
    case "product-research":
      return require.async("../packages/product-research/content").then(asPack);
    case "software-engineering":
      return require.async("../packages/software-engineering/content").then(asPack);
    case "sre":
      return require.async("../packages/sre/content").then(asPack);
    default:
      return Promise.reject(new Error("unknown chapter package"));
  }
}

/** Download a topic subpackage. Repeated calls share one in-flight request. */
export function loadChapterPack(packageId: string): Promise<ChapterPack> {
  const existing = loading.get(packageId);
  if (existing) return existing;
  const pending = requestPack(packageId).catch((error: unknown) => {
    loading.delete(packageId);
    throw error;
  });
  loading.set(packageId, pending);
  return pending;
}
