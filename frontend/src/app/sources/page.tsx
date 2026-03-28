"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

const STATUS_COLORS: Record<string, string> = {
  pending: "bg-yellow-100 text-yellow-800",
  processing: "bg-blue-100 text-blue-800",
  completed: "bg-green-100 text-green-800",
  failed: "bg-red-100 text-red-800",
};

export default function SourcesPage() {
  const [sources, setSources] = useState<any[]>([]);
  const [uploading, setUploading] = useState(false);
  const [uploadType, setUploadType] = useState("image");
  const [extractLang, setExtractLang] = useState("san");

  useEffect(() => {
    api.listSources().then(setSources).catch(() => {});
  }, []);

  const handleUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setUploading(true);
    try {
      const formData = new FormData();
      formData.append("file", file);
      formData.append("type", uploadType);
      const source = await api.uploadSource(formData);
      setSources((prev) => [source, ...prev]);
    } catch (err: any) {
      alert(err.message);
    } finally {
      setUploading(false);
    }
  };

  const handleExtract = async (sourceId: string) => {
    try {
      const updated = await api.extractText(sourceId, extractLang);
      setSources((prev) =>
        prev.map((s) => (s.id === sourceId ? updated : s))
      );
    } catch (err: any) {
      alert(err.message);
    }
  };

  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">Sources</h1>

      <div className="bg-white p-6 rounded-lg border border-stone-200 mb-6">
        <h2 className="text-lg font-semibold mb-4">Upload Source</h2>
        <div className="flex gap-4 items-end">
          <div>
            <label className="block text-sm font-medium text-stone-700 mb-1">Type</label>
            <select
              value={uploadType}
              onChange={(e) => setUploadType(e.target.value)}
              className="px-3 py-2 border border-stone-300 rounded-md"
            >
              <option value="image">Image (OCR)</option>
              <option value="audio">Audio (Speech-to-Text)</option>
              <option value="video">Video (Speech-to-Text)</option>
              <option value="text">Text</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-stone-700 mb-1">
              Extraction Language
            </label>
            <select
              value={extractLang}
              onChange={(e) => setExtractLang(e.target.value)}
              className="px-3 py-2 border border-stone-300 rounded-md"
            >
              <option value="san">Sanskrit</option>
              <option value="hin">Hindi</option>
              <option value="tam">Tamil</option>
              <option value="tel">Telugu</option>
              <option value="ben">Bengali</option>
              <option value="kan">Kannada</option>
              <option value="mal">Malayalam</option>
              <option value="eng">English</option>
            </select>
          </div>
          <div>
            <input
              type="file"
              onChange={handleUpload}
              disabled={uploading}
              className="text-sm"
              accept={
                uploadType === "image"
                  ? "image/*"
                  : uploadType === "audio"
                  ? "audio/*"
                  : uploadType === "video"
                  ? "video/*"
                  : "*"
              }
            />
          </div>
        </div>
        {uploading && <p className="text-sm text-stone-500 mt-2">Uploading...</p>}
      </div>

      <div className="space-y-4">
        {sources.map((source) => (
          <div
            key={source.id}
            className="bg-white p-5 rounded-lg border border-stone-200"
          >
            <div className="flex justify-between items-start">
              <div>
                <h3 className="font-semibold">{source.title || "Untitled"}</h3>
                <p className="text-sm text-stone-500">
                  Type: {source.type}
                  {source.description && ` | ${source.description}`}
                </p>
              </div>
              <div className="flex gap-2 items-center">
                <span
                  className={`px-2 py-0.5 text-xs rounded ${
                    STATUS_COLORS[source.extraction_status] || ""
                  }`}
                >
                  {source.extraction_status}
                </span>
                {source.extraction_status === "pending" && (
                  <button
                    onClick={() => handleExtract(source.id)}
                    className="px-3 py-1 text-sm bg-saffron-600 text-white rounded hover:bg-saffron-700"
                  >
                    Extract Text
                  </button>
                )}
              </div>
            </div>
            {source.extracted_text && (
              <div className="mt-3 bg-stone-50 p-3 rounded border">
                <h4 className="text-sm font-medium text-stone-600 mb-1">Extracted Text:</h4>
                <p className="indic-text whitespace-pre-wrap">{source.extracted_text}</p>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
