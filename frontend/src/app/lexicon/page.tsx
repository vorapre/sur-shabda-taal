"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function LexiconPage() {
  const [words, setWords] = useState<any[]>([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    const params: Record<string, string> = {};
    if (search) params.search = search;
    api.listWords(params).then(setWords).catch(() => {});
  }, [search]);

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">Lexicon</h1>
      </div>

      <input
        type="text"
        placeholder="Search words (in any script)..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="w-full px-4 py-2 border border-stone-300 rounded-md focus:outline-none focus:ring-2 focus:ring-saffron-500 mb-6 indic-text"
      />

      {words.length === 0 ? (
        <p className="text-stone-500 text-center py-10">
          No words in the lexicon yet. Words are added when you create
          compositions and link words to them.
        </p>
      ) : (
        <div className="grid gap-2">
          {words.map((word) => (
            <Link
              key={word.id}
              href={`/lexicon/${word.id}`}
              className="flex items-center justify-between p-4 bg-white rounded-lg border border-stone-200 hover:shadow-md transition-shadow"
            >
              <div className="flex items-center gap-4">
                <span className="text-xl indic-text font-semibold">
                  {word.text}
                </span>
                {word.root_form && word.root_form !== word.text && (
                  <span className="text-sm text-stone-500">
                    root: {word.root_form}
                  </span>
                )}
              </div>
              <span className="text-sm text-stone-400">
                {word.language?.name}
              </span>
            </Link>
          ))}
        </div>
      )}
    </div>
  );
}
