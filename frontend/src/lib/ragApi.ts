import axios from "axios";


const apiRoot = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000/api";
const api = axios.create({
  baseURL: apiRoot,
  headers: { "Content-Type": "application/json" },
  timeout: 65_000,
});

export type AssistantMode = "auto" | "rag" | "action";
export type ModelType = "ollama" | "extractive";

export interface AssistantSettings {
  mode: AssistantMode;
  modelType: ModelType;
  modelName: string;
}

export interface AssistantQueryRequest {
  message: string;
  mode: AssistantMode;
  model_type: ModelType;
  model_name?: string;
}

export interface RetrievalSource {
  page: number | null;
  score: number;
  excerpt: string;
}

export interface ActionPlan {
  action: string;
  status: "draft" | "needs_input" | "unsupported";
  parameters: Record<string, string>;
  missing_fields: string[];
}

export interface AssistantResponse {
  response_type: "rag" | "action" | "conversation";
  intent: string;
  answer: string;
  sources: RetrievalSource[];
  generation_mode: "ollama" | "extractive" | "action" | "conversation";
  action?: ActionPlan | null;
  warning?: string | null;
}

export interface HealthResponse {
  status: "ready" | "setup_required";
  pdf_ready: boolean;
  index_ready: boolean;
}

export async function queryAssistant(data: AssistantQueryRequest): Promise<AssistantResponse> {
  const response = await api.post<AssistantResponse>("/assistant/query", data);
  return response.data;
}

export async function getHealth(): Promise<HealthResponse> {
  const healthUrl = apiRoot.replace(/\/api\/?$/, "/health");
  const response = await axios.get<HealthResponse>(healthUrl, { timeout: 5_000 });
  return response.data;
}
