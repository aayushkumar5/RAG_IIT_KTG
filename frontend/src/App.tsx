import { useState } from "react";

import MainLayout from "@/components/layout/MainLayout";
import type { AssistantSettings } from "@/lib/ragApi";
import RagChatPage from "@/pages/RagChatPage";


const App = () => {
  const [settings, setSettings] = useState<AssistantSettings>({
    mode: "auto",
    modelType: "ollama",
    modelName: "gemma3",
  });

  return (
    <MainLayout settings={settings} onSettingsChange={setSettings}>
      <RagChatPage settings={settings} />
    </MainLayout>
  );
};

export default App;
