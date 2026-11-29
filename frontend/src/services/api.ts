const API_URL = import.meta.env.VITE_API_URL ?? "http://127.0.0.1:8000";

export interface BackendStatus {
  app: string;
  backend: string;
  version: string;
  message: string;
}

export async function getBackendStatus(): Promise<BackendStatus> {
  const response = await fetch(`${API_URL}/api/status`);

  if (!response.ok) {
    throw new Error("Unable to connect to Taal backend");
  }

  return response.json();
}