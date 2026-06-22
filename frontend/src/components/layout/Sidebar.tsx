import { useEffect, useState } from "react";
import { Bot, Cpu, Database, Settings } from "lucide-react";

import { getHealth, type AssistantSettings } from "@/lib/ragApi";


interface SidebarProps {
  settings: AssistantSettings;
  onSettingsChange: (settings: AssistantSettings) => void;
}

const Sidebar = ({ settings, onSettingsChange }: SidebarProps) => {
  const [status, setStatus] = useState("Checking backend...");

  useEffect(() => {
    getHealth()
      .then((health) => {
        setStatus(health.status === "ready" ? "RAG index ready" : "Run the index builder");
      })
      .catch(() => setStatus("Backend unavailable"));
  }, []);

  const update = (change: Partial<AssistantSettings>) => {
    onSettingsChange({ ...settings, ...change });
  };

  return (
    <aside className="w-80 bg-surface border-r border-surfaceHighlight flex flex-col h-full shrink-0">
      <div className="p-6 flex items-center gap-3 border-b border-surfaceHighlight/50">
        <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-primary to-accent flex items-center justify-center">
          <Bot className="text-white w-6 h-6" />
        </div>
        <div>
          <h1 className="font-bold text-xl text-white">RAG Assistant</h1>
          <p className="text-xs text-primary">Documents and action drafts</p>
        </div>
      </div>

      <div className="p-6 flex-1 space-y-6">
        <label className="block space-y-2">
          <span className="flex items-center gap-2 text-secondary text-xs font-bold uppercase">
            <Settings className="w-3 h-3" /> Routing mode
          </span>
          <select
            value={settings.mode}
            onChange={(event) => update({ mode: event.target.value as AssistantSettings["mode"] })}
            className="w-full bg-background border border-surfaceHighlight rounded-lg px-3 py-3 text-sm text-white"
          >
            <option value="auto">Auto detect</option>
            <option value="rag">Document Q&amp;A only</option>
            <option value="action">Action draft only</option>
          </select>
        </label>

        <label className="block space-y-2">
          <span className="flex items-center gap-2 text-secondary text-xs font-bold uppercase">
            <Cpu className="w-3 h-3" /> Answer generation
          </span>
          <select
            value={settings.modelType}
            onChange={(event) => update({ modelType: event.target.value as AssistantSettings["modelType"] })}
            className="w-full bg-background border border-surfaceHighlight rounded-lg px-3 py-3 text-sm text-white"
          >
            <option value="ollama">Ollama grounded answer</option>
            <option value="extractive">Retrieved passages only</option>
          </select>
        </label>

        {settings.modelType === "ollama" && (
          <label className="block space-y-2">
            <span className="text-secondary text-xs font-bold uppercase">Ollama model</span>
            <input
              value={settings.modelName}
              onChange={(event) => update({ modelName: event.target.value })}
              maxLength={100}
              className="w-full bg-background border border-surfaceHighlight rounded-lg px-3 py-3 text-sm text-white"
            />
          </label>
        )}
      </div>

      <div className="p-6 border-t border-surfaceHighlight/50">
        <div className="flex items-center gap-2 text-xs text-secondary">
          <Database className="w-4 h-4 text-primary" /> {status}
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;
