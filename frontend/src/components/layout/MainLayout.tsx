import type { ReactNode } from "react";

import type { AssistantSettings } from "@/lib/ragApi";
import Header from "./Header";
import Sidebar from "./Sidebar";


interface MainLayoutProps {
  children: ReactNode;
  settings: AssistantSettings;
  onSettingsChange: (settings: AssistantSettings) => void;
}

const MainLayout = ({ children, settings, onSettingsChange }: MainLayoutProps) => (
  <div className="flex h-screen w-full bg-background overflow-hidden selection:bg-primary/30 selection:text-white">
    <Sidebar settings={settings} onSettingsChange={onSettingsChange} />
    <div className="flex-1 flex flex-col h-full overflow-hidden relative">
      <Header />
      <main className="flex-1 overflow-hidden relative">{children}</main>
    </div>
  </div>
);

export default MainLayout;
