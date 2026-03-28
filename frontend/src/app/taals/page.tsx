"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function TaalsPage() {
  const [taals, setTaals] = useState<any[]>([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    const params: Record<string, string> = {};
    if (search) params.search = search;
    api.listTaals(params).then(setTaals).catch(() => {});
  }, [search]);

  return (
    <div>
      <h1 className="text-3xl font-bold mb-6">Taals</h1>

      <input
        type="text"
        placeholder="Search taals..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="w-full px-4 py-2 border border-stone-300 rounded-md focus:outline-none focus:ring-2 focus:ring-saffron-500 mb-6"
      />

      <div className="grid gap-4">
        {taals.map((taal) => (
          <Link
            key={taal.id}
            href={`/taals/${taal.id}`}
            className="block p-5 bg-white rounded-lg border border-stone-200 hover:shadow-md transition-shadow"
          >
            <div className="flex justify-between items-start">
              <div>
                <h2 className="text-xl font-semibold">
                  {taal.name}
                  {taal.name_devanagari && (
                    <span className="ml-2 text-stone-500 indic-text">{taal.name_devanagari}</span>
                  )}
                </h2>
                <p className="text-sm text-stone-500 mt-1">
                  {taal.beats} beats
                  {taal.divisions && ` (${taal.divisions.join("-")})`}
                </p>
              </div>
            </div>
            {taal.bols && (
              <p className="text-sm text-stone-600 mt-2 font-mono bg-stone-50 p-2 rounded">
                {taal.bols}
              </p>
            )}
          </Link>
        ))}
      </div>
    </div>
  );
}
