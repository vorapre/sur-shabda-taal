"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

const TYPE_LABELS: Record<string, string> = {
  stotram: "Stotram",
  mantra: "Mantra",
  bhajan: "Bhajan",
  kirtan: "Kirtan",
  other: "Other",
};

export default function CompositionsPage() {
  const [compositions, setCompositions] = useState<any[]>([]);
  const [search, setSearch] = useState("");
  const [typeFilter, setTypeFilter] = useState("");

  useEffect(() => {
    const params: Record<string, string> = {};
    if (search) params.search = search;
    if (typeFilter) params.type = typeFilter;
    api.listCompositions(params).then(setCompositions).catch(() => {});
  }, [search, typeFilter]);

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Compositions</h1>
        <Link
          href="/compositions/new"
          className="px-4 py-2 bg-saffron-600 text-white rounded-md hover:bg-saffron-700 transition-colors"
        >
          + Add Composition
        </Link>
      </div>

      <div className="flex gap-4 mb-6">
        <input
          type="text"
          placeholder="Search compositions..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="flex-1 px-4 py-2 border border-stone-300 rounded-md focus:outline-none focus:ring-2 focus:ring-saffron-500"
        />
        <select
          value={typeFilter}
          onChange={(e) => setTypeFilter(e.target.value)}
          className="px-4 py-2 border border-stone-300 rounded-md focus:outline-none focus:ring-2 focus:ring-saffron-500"
        >
          <option value="">All Types</option>
          {Object.entries(TYPE_LABELS).map(([value, label]) => (
            <option key={value} value={value}>
              {label}
            </option>
          ))}
        </select>
      </div>

      {compositions.length === 0 ? (
        <p className="text-stone-500 text-center py-10">
          No compositions found. Add your first composition to get started.
        </p>
      ) : (
        <div className="grid gap-4">
          {compositions.map((comp) => (
            <Link
              key={comp.id}
              href={`/compositions/${comp.id}`}
              className="block p-5 bg-white rounded-lg border border-stone-200 hover:shadow-md transition-shadow"
            >
              <div className="flex justify-between items-start">
                <div>
                  <h2 className="text-xl font-semibold text-stone-800">
                    {comp.title}
                  </h2>
                  <p className="text-sm text-stone-500 mt-1">
                    {TYPE_LABELS[comp.type] || comp.type}
                    {comp.author && ` by ${comp.author}`}
                    {comp.tradition && ` | ${comp.tradition}`}
                  </p>
                </div>
                <span className="px-2 py-1 text-xs bg-stone-100 text-stone-600 rounded">
                  {comp.language?.name}
                </span>
              </div>
              {comp.tags && comp.tags.length > 0 && (
                <div className="flex gap-1 mt-2">
                  {comp.tags.map((tag: string) => (
                    <span
                      key={tag}
                      className="px-2 py-0.5 text-xs bg-saffron-100 text-saffron-800 rounded-full"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              )}
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
