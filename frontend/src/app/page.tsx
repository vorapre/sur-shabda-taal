"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function Home() {
  const [stats, setStats] = useState({
    compositions: 0,
    words: 0,
    ragas: 0,
    taals: 0,
  });

  useEffect(() => {
    Promise.all([
      api.listCompositions().catch(() => []),
      api.listWords().catch(() => []),
      api.listRagas().catch(() => []),
      api.listTaals().catch(() => []),
    ]).then(([compositions, words, ragas, taals]) => {
      setStats({
        compositions: compositions.length,
        words: words.length,
        ragas: ragas.length,
        taals: taals.length,
      });
    });
  }, []);

  const cards = [
    {
      title: "Compositions",
      count: stats.compositions,
      href: "/compositions",
      description: "Stotrams, mantras, bhajans, and kirtans",
      color: "bg-saffron-100 border-saffron-300",
    },
    {
      title: "Lexicon",
      count: stats.words,
      href: "/lexicon",
      description: "Words, meanings, and forms across compositions",
      color: "bg-amber-100 border-amber-300",
    },
    {
      title: "Ragas",
      count: stats.ragas,
      href: "/ragas",
      description: "Melodic structures and their characteristics",
      color: "bg-emerald-100 border-emerald-300",
    },
    {
      title: "Taals",
      count: stats.taals,
      href: "/taals",
      description: "Rhythmic patterns and cycles",
      color: "bg-sky-100 border-sky-300",
    },
  ];

  return (
    <div>
      <div className="text-center mb-10">
        <h1 className="text-4xl font-bold text-stone-800 mb-2">
          Sur Shabda Taal
        </h1>
        <p className="text-lg text-stone-500">
          Melody, Word, Rhythm — A tool for exploring Indic texts and traditions
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-10">
        {cards.map((card) => (
          <Link
            key={card.href}
            href={card.href}
            className={`block p-6 rounded-lg border-2 ${card.color} hover:shadow-lg transition-shadow`}
          >
            <h2 className="text-2xl font-bold text-stone-800">{card.title}</h2>
            <p className="text-3xl font-bold text-stone-700 my-2">
              {card.count}
            </p>
            <p className="text-sm text-stone-600">{card.description}</p>
          </Link>
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Link
          href="/sources"
          className="block p-6 rounded-lg border-2 bg-violet-100 border-violet-300 hover:shadow-lg transition-shadow"
        >
          <h2 className="text-xl font-bold text-stone-800">Sources</h2>
          <p className="text-sm text-stone-600 mt-1">
            Upload images, audio, or video and extract text using OCR and
            speech-to-text
          </p>
        </Link>
        <Link
          href="/transliterate"
          className="block p-6 rounded-lg border-2 bg-rose-100 border-rose-300 hover:shadow-lg transition-shadow"
        >
          <h2 className="text-xl font-bold text-stone-800">Transliterate</h2>
          <p className="text-sm text-stone-600 mt-1">
            Convert between Devanagari, IAST, ITRANS, and other scripts
          </p>
        </Link>
      </div>
    </div>
  );
}
