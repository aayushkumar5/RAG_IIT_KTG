import type { FormEvent } from "react";
import { Send } from "lucide-react";


interface ChatInputProps {
  value: string;
  loading: boolean;
  placeholder: string;
  onChange: (value: string) => void;
  onSubmit: () => void;
}

const ChatInput = ({ value, loading, placeholder, onChange, onSubmit }: ChatInputProps) => {
  const submit = (event: FormEvent) => {
    event.preventDefault();
    onSubmit();
  };

  return (
    <form className="relative w-full max-w-4xl mx-auto" onSubmit={submit}>
      <input
        type="text"
        value={value}
        onChange={(event) => onChange(event.target.value)}
        disabled={loading}
        maxLength={2000}
        aria-label="Assistant message"
        placeholder={placeholder}
        className="w-full bg-surfaceHighlight/50 backdrop-blur-md border border-surfaceHighlight rounded-2xl pl-6 pr-32 py-4 text-white placeholder:text-secondary/50 focus:outline-none focus:border-primary/50 focus:ring-1 focus:ring-primary/50 transition-all shadow-lg disabled:opacity-60"
      />
      <button
        type="submit"
        disabled={loading || !value.trim()}
        className="absolute right-2 top-2 bottom-2 bg-primary hover:bg-accent text-background font-bold px-6 rounded-xl flex items-center gap-2 transition-colors disabled:cursor-not-allowed disabled:opacity-50 cursor-pointer"
      >
        <Send className="w-4 h-4" />
        {loading ? "Working" : "Send"}
      </button>
    </form>
  );
};

export default ChatInput;
