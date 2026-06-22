import { useState } from "react";
import axios from "axios";

import ChatInput from "@/components/chat/ChatInput";
import ChatMessage, { type Message } from "@/components/chat/ChatMessage";
import StarBackground from "@/components/effects/StarBackground";
import {
  queryAssistant,
  type AssistantSettings,
} from "@/lib/ragApi";


interface RagChatPageProps {
  settings: AssistantSettings;
}

const errorDetail = (error: unknown) => {
  if (!axios.isAxiosError(error)) return "Unexpected error";
  const detail = error.response?.data?.detail;
  return typeof detail === "string" ? detail : error.message;
};

const RagChatPage = ({ settings }: RagChatPageProps) => {
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);

  const sendMessage = async () => {
    const question = input.trim();
    if (!question || loading) return;

    setInput("");
    setLoading(true);
    setMessages((current) => [
      ...current,
      { id: crypto.randomUUID(), role: "user", content: question },
    ]);

    try {
      const response = await queryAssistant({
        message: question,
        mode: settings.mode,
        model_type: settings.modelType,
        model_name: settings.modelName.trim() || undefined,
      });
      setMessages((current) => [
        ...current,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: response.warning
            ? `${response.answer}\n\nNote: ${response.warning}`
            : response.answer,
          intent: response.intent,
          responseType: response.response_type,
          sources: response.sources,
          action: response.action ?? undefined,
        },
      ]);
    } catch (error) {
      setMessages((current) => [
        ...current,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: `Unable to query the assistant: ${errorDetail(error)}`,
          error: true,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const prompt = settings.mode === "action"
    ? "Describe a ticket, meeting, or leave request..."
    : "Ask about the annual report or request an action...";

  return (
    <div className="relative w-full h-full flex flex-col">
      <StarBackground />
      <div className="flex-1 overflow-y-auto p-8 space-y-6 relative z-10">
        {messages.length === 0 && (
          <div className="text-center text-secondary mt-24">
            <h2 className="text-xl text-white font-semibold">Ready to assist</h2>
            <p className="mt-2">Ask a grounded question or prepare a reviewable action draft.</p>
          </div>
        )}
        {messages.map((message) => <ChatMessage key={message.id} message={message} />)}
        {loading && <p className="text-secondary text-sm">Routing and retrieving...</p>}
      </div>
      <div className="p-8 relative z-10 border-t border-surfaceHighlight">
        <ChatInput
          value={input}
          loading={loading}
          placeholder={prompt}
          onChange={setInput}
          onSubmit={sendMessage}
        />
      </div>
    </div>
  );
};

export default RagChatPage;
