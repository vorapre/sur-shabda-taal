"use client";

import { useEffect, useState } from "react";
import { api } from "@/lib/api";

const SCHEMES = [
  "devanagari",
  "iast",
  "itrans",
  "hk",
  "slp1",
  "kolkata",
  "tamil",
  "telugu",
  "kannada",
  "malayalam",
  "bengali",
  "gujarati",
  "gurmukhi",
  "oriya",
];

const SCHEME_LABELS: Record<string, string> = {
  devanagari: "Devanagari",
  iast: "IAST",
  itrans: "ITRANS",
  hk: "Harvard-Kyoto",
  slp1: "SLP1",
  kolkata: "Kolkata",
  tamil: "Tamil",
  telugu: "Telugu",
  kannada: "Kannada",
  malayalam: "Malayalam",
  bengali: "Bengali",
  gujarati: "Gujarati",
  gurmukhi: "Gurmukhi",
  oriya: "Oriya",
};

export default function TransliteratePage() {
  const [input, setInput] = useState("");
  const [output, setOutput] = useState("");
  const [sourceScheme, setSourceScheme] = useState("devanagari");
  const [targetScheme, setTargetScheme] = useState("iast");
  const [schemes, setSchemes] = useState<any[]>([]);

  useEffect(() => {
    api.listSchemes().then(setSchemes).catch(() => {});
  }, []);

  const handleTransliterate = async () => {
    if (!input.trim()) return;
    try {
      const result = await api.transliterate({
        text: input,
        source_scheme: sourceScheme,
        target_scheme: targetScheme,
      });
      setOutput(result.transliterated);
    } catch (err: any) {
      alert(err.message);
    }
  };

  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">Transliterate</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div>
          <div className="flex justify-between items-center mb-2">
            <label className="text-sm font-medium text-stone-700">Source</label>
            <select
              value={sourceScheme}
              onChange={(e) => setSourceScheme(e.target.value)}
              className="px-3 py-1 border border-stone-300 rounded-md text-sm"
            >
              {SCHEMES.map((s) => (
                <option key={s} value={s}>
                  {SCHEME_LABELS[s] || s}
                </option>
              ))}
            </select>
          </div>
          <textarea
            rows={10}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Enter text to transliterate..."
            className="w-full px-4 py-3 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none indic-text text-lg"
          />
        </div>

        <div>
          <div className="flex justify-between items-center mb-2">
            <label className="text-sm font-medium text-stone-700">Target</label>
            <select
              value={targetScheme}
              onChange={(e) => setTargetScheme(e.target.value)}
              className="px-3 py-1 border border-stone-300 rounded-md text-sm"
            >
              {SCHEMES.map((s) => (
                <option key={s} value={s}>
                  {SCHEME_LABELS[s] || s}
                </option>
              ))}
            </select>
          </div>
          <textarea
            rows={10}
            readOnly
            value={output}
            placeholder="Transliterated output will appear here..."
            className="w-full px-4 py-3 border border-stone-300 rounded-md bg-stone-50 indic-text text-lg"
          />
        </div>
      </div>

      <div className="mt-4 text-center">
        <button
          onClick={handleTransliterate}
          className="px-6 py-2 bg-saffron-600 text-white rounded-md hover:bg-saffron-700 transition-colors"
        >
          Transliterate
        </button>
      </div>

      {schemes.length > 0 && (
        <div className="mt-8">
          <h2 className="text-xl font-semibold mb-3">Available Schemes</h2>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-2">
            {schemes.map((scheme) => (
              <div
                key={scheme.id}
                className="p-3 bg-white rounded-lg border border-stone-200"
              >
                <span className="font-medium">{scheme.name}</span>
                {scheme.is_builtin && (
                  <span className="ml-2 text-xs bg-stone-100 px-1 rounded">built-in</span>
                )}
                {scheme.description && (
                  <p className="text-xs text-stone-500 mt-1">{scheme.description}</p>
                )}
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
