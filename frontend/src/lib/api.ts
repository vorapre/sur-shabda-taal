const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...options?.headers },
    ...options,
  });
  if (!res.ok) {
    const error = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(error.detail || res.statusText);
  }
  if (res.status === 204) return undefined as T;
  return res.json();
}

export const api = {
  // Compositions
  listCompositions: (params?: Record<string, string>) => {
    const query = params ? "?" + new URLSearchParams(params).toString() : "";
    return request<any[]>(`/compositions${query}`);
  },
  getComposition: (id: string) => request<any>(`/compositions/${id}`),
  createComposition: (data: any) =>
    request<any>("/compositions", { method: "POST", body: JSON.stringify(data) }),
  updateComposition: (id: string, data: any) =>
    request<any>(`/compositions/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  deleteComposition: (id: string) =>
    request<void>(`/compositions/${id}`, { method: "DELETE" }),
  linkWords: (id: string) =>
    request<any>(`/compositions/${id}/link-words`, { method: "POST" }),

  // Translations
  listTranslations: (compositionId: string) =>
    request<any[]>(`/compositions/${compositionId}/translations`),
  createTranslation: (compositionId: string, data: any) =>
    request<any>(`/compositions/${compositionId}/translations`, {
      method: "POST",
      body: JSON.stringify(data),
    }),

  // Interpretations
  listInterpretations: (compositionId: string) =>
    request<any[]>(`/compositions/${compositionId}/interpretations`),
  createInterpretation: (compositionId: string, data: any) =>
    request<any>(`/compositions/${compositionId}/interpretations`, {
      method: "POST",
      body: JSON.stringify(data),
    }),

  // Musical info
  getMusicalInfo: (compositionId: string) =>
    request<any>(`/compositions/${compositionId}/musical-info`),
  setMusicalInfo: (compositionId: string, data: any) =>
    request<any>(`/compositions/${compositionId}/musical-info`, {
      method: "POST",
      body: JSON.stringify(data),
    }),

  // Lexicon
  listWords: (params?: Record<string, string>) => {
    const query = params ? "?" + new URLSearchParams(params).toString() : "";
    return request<any[]>(`/words${query}`);
  },
  getWord: (id: string) => request<any>(`/words/${id}`),
  createWord: (data: any) =>
    request<any>("/words", { method: "POST", body: JSON.stringify(data) }),
  addMeaning: (wordId: string, data: any) =>
    request<any>(`/words/${wordId}/meanings`, { method: "POST", body: JSON.stringify(data) }),
  addForm: (wordId: string, data: any) =>
    request<any>(`/words/${wordId}/forms`, { method: "POST", body: JSON.stringify(data) }),
  addRelation: (wordId: string, data: any) =>
    request<any>(`/words/${wordId}/relations`, { method: "POST", body: JSON.stringify(data) }),
  wordCompositions: (wordId: string) => request<any[]>(`/words/${wordId}/compositions`),

  // Ragas
  listRagas: (params?: Record<string, string>) => {
    const query = params ? "?" + new URLSearchParams(params).toString() : "";
    return request<any[]>(`/ragas${query}`);
  },
  getRaga: (id: string) => request<any>(`/ragas/${id}`),
  createRaga: (data: any) =>
    request<any>("/ragas", { method: "POST", body: JSON.stringify(data) }),
  ragaCompositions: (id: string) => request<any[]>(`/ragas/${id}/compositions`),

  // Taals
  listTaals: (params?: Record<string, string>) => {
    const query = params ? "?" + new URLSearchParams(params).toString() : "";
    return request<any[]>(`/taals${query}`);
  },
  getTaal: (id: string) => request<any>(`/taals/${id}`),
  createTaal: (data: any) =>
    request<any>("/taals", { method: "POST", body: JSON.stringify(data) }),
  taalCompositions: (id: string) => request<any[]>(`/taals/${id}/compositions`),

  // Sources
  listSources: (params?: Record<string, string>) => {
    const query = params ? "?" + new URLSearchParams(params).toString() : "";
    return request<any[]>(`/sources${query}`);
  },
  uploadSource: async (formData: FormData) => {
    const res = await fetch(`${API_BASE}/sources/upload`, {
      method: "POST",
      body: formData,
    });
    if (!res.ok) throw new Error("Upload failed");
    return res.json();
  },
  extractText: (sourceId: string, language?: string) =>
    request<any>(`/sources/${sourceId}/extract?language=${language || "san"}`, {
      method: "POST",
    }),

  // Transliteration
  transliterate: (data: { text: string; source_scheme: string; target_scheme: string }) =>
    request<any>("/transliterate", { method: "POST", body: JSON.stringify(data) }),
  listSchemes: () => request<any[]>("/transliteration-schemes"),

  // Reference data
  listLanguages: () => request<any[]>("/languages"),
  listScripts: () => request<any[]>("/scripts"),
};
