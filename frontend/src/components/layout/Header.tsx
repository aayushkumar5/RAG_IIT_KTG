import { Database, Workflow } from "lucide-react";


const Header = () => (
  <header className="px-8 py-5 border-b border-surfaceHighlight/50 bg-background/50 backdrop-blur-sm z-10">
    <div className="flex items-center justify-between">
      <div>
        <h2 className="text-2xl font-bold text-white tracking-tight">Document RAG Assistant</h2>
        <p className="text-secondary text-sm mt-1">
          Grounded retrieval and reviewable action drafts
        </p>
      </div>
      <div className="flex gap-2 text-xs text-primary">
        <span className="inline-flex items-center gap-1 px-3 py-2 rounded-lg bg-primary/10 border border-primary/20">
          <Database className="w-4 h-4" /> FAISS cosine search
        </span>
        <span className="inline-flex items-center gap-1 px-3 py-2 rounded-lg bg-primary/10 border border-primary/20">
          <Workflow className="w-4 h-4" /> Intent routing
        </span>
      </div>
    </div>
  </header>
);

export default Header;
