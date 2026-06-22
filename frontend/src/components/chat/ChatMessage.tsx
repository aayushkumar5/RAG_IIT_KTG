import { Bot, FileText, ListChecks, User } from "lucide-react";

import type { ActionPlan, RetrievalSource } from "@/lib/ragApi";


export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  intent?: string;
  responseType?: "rag" | "action" | "conversation";
  sources?: RetrievalSource[];
  action?: ActionPlan;
  error?: boolean;
}

const ChatMessage = ({ message }: { message: Message }) => {
  const isUser = message.role === "user";
  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div className={`flex items-start gap-3 max-w-[85%] ${isUser ? "flex-row-reverse" : ""}`}>
        <div className={`w-8 h-8 rounded-lg flex items-center justify-center shrink-0 mt-1 ${isUser ? "bg-primary" : "bg-gradient-to-br from-primary to-accent"}`}>
          {isUser ? <User className="w-5 h-5 text-background" /> : <Bot className="w-5 h-5 text-white" />}
        </div>
        <div className={`px-5 py-4 rounded-2xl whitespace-pre-wrap ${isUser ? "bg-primary text-background rounded-tr-none" : `bg-surfaceHighlight/80 border rounded-tl-none ${message.error ? "border-error/50 text-red-200" : "border-surfaceHighlight"}`}`}>
          {message.intent && (
            <div className="mb-2 text-xs uppercase tracking-wide text-accent">
              {message.responseType} · {message.intent.replaceAll("_", " ")}
            </div>
          )}
          <p>{message.content}</p>

          {message.action && (
            <div className="mt-4 pt-3 border-t border-white/10 text-sm">
              <div className="flex items-center gap-2 text-accent mb-2">
                <ListChecks className="w-4 h-4" /> {message.action.status.replaceAll("_", " ")}
              </div>
              {Object.entries(message.action.parameters).map(([key, value]) => (
                <div key={key}><span className="text-secondary">{key.replaceAll("_", " ")}:</span> {value}</div>
              ))}
              {message.action.missing_fields.length > 0 && (
                <div className="text-amber-300 mt-2">Missing: {message.action.missing_fields.join(", ")}</div>
              )}
            </div>
          )}

          {message.sources && message.sources.length > 0 && (
            <div className="flex flex-wrap gap-2 mt-4 pt-3 border-t border-white/10">
              {message.sources.map((source, index) => (
                <span
                  key={`${source.page}-${index}`}
                  title={`${source.excerpt}\nCosine similarity: ${source.score.toFixed(4)}`}
                  className="inline-flex items-center gap-1 px-2 py-1 rounded-md bg-accent/10 text-accent text-xs"
                >
                  <FileText className="w-3 h-3" />
                  {source.page ? `Page ${source.page}` : "Source"} · {source.score.toFixed(2)}
                </span>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ChatMessage;
