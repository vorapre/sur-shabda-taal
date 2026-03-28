"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function RagasPage() {
  const [ragas, setRagas] = useState<any[]>([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    const params: Record<string, string> = {};
    if (search) params.search = search;
    api.listRagas(params).then(setRagas).catch(() => {});
  }, [search]);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">Ragas</h1>

      <input
        type="text"
        placeholder="Search ragas..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="w-full px-4 py-2 border border-stone-300 rounded-md focus:outline-none focus:ring-2 focus:ring-saffron-500 mb-6"
      />

      <div className="grid gap-4">
        {ragas.map((raga) => (
          <Link
            key={raga.id}
            href={`/ragas/${raga.id}`}
            className="block p-5 bg-white rounded-lg border border-stone-200 hover:shadow-md transition-shadow"
          >
            <div className="flex justify-between items-start">
              <div>
                <h2 className="text-xl font-semibold">
                  {raga.name}
                  {raga.name_devanagari && (
                    <span className="ml-2 text-stone-500 indic-text">
                      {raga.name_devanagari}
                    </span>
                  )}
                </h2>
                <div className="text-sm text-stone-500 mt-1 space-x-3">
                  {raga.thaat && <span>Thaat: {raga.thaat}</span>}
                  {raga.time_of_day && <span>Time: {raga.time_of_day}</span>}
                  {raga.rasa && <span>Rasa: {raga.rasa}</span>}
                </div>
              </div>
              {raga.vadi && (
                <span className="text-sm text-stone-400">
                  Vadi: {raga.vadi} | Samvadi: {raga.samvadi}
                </span>
              )}
            </div>
            {raga.arohana && (
              <p className="text-sm text-stone-600 mt-2 font-mono">
                {raga.arohana} / {raga.avarohana}
              </p>
            )}
          </Link>
        ))}
      </div>
    </div>
  );
}
