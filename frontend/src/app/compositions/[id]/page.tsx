"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

export default function CompositionDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const [comp, setComp] = useState<any>(null);
  const [translations, setTranslations] = useState<any[]>([]);
  const [interpretations, setInterpretations] = useState<any[]>([]);
  const [musicalInfo, setMusicalInfo] = useState<any>(null);
  const [activeTab, setActiveTab] = useState("text");

  useEffect(() => {
    api.getComposition(id).then(setComp).catch(() => {});
    api.listTranslations(id).then(setTranslations).catch(() => {});
    api.listInterpretations(id).then(setInterpretations).catch(() => {});
    api.getMusicalInfo(id).then(setMusicalInfo).catch(() => {});
  }, [id]);

  if (!comp) return <div className="text-center py-10">Loading...</div>;

  const tabs = [
    { key: "text", label: "Original Text" },
    { key: "translations", label: `Translations (${translations.length})` },
    { key: "interpretations", label: `Interpretations (${interpretations.length})` },
    { key: "musical", label: "Musical Info" },
  ];

  return (
    <div>
      <div className="mb-6">
        <Link href="/compositions" className="text-saffron-600 hover:underline text-sm">
          &larr; Back to Compositions
        </Link>
        <h1 className="text-3xl font-bold mt-2">{comp.title}</h1>
        <div className="flex gap-3 text-sm text-stone-500 mt-1">
          <span className="px-2 py-0.5 bg-stone-100 rounded">{comp.type}</span>
          {comp.author && <span>by {comp.author}</span>}
          {comp.tradition && <span>| {comp.tradition}</span>}
          <span>| {comp.language?.name} ({comp.script?.name})</span>
        </div>
        {comp.tags && comp.tags.length > 0 && (
          <div className="flex gap-1 mt-2">
            {comp.tags.map((tag: string) => (
              <span key={tag} className="px-2 py-0.5 text-xs bg-saffron-100 text-saffron-800 rounded-full">
                {tag}
              </span>
            ))}
          </div>
        )}
      </div>

      <div className="flex border-b border-stone-200 mb-6">
        {tabs.map((tab) => (
          <button
            key={tab.key}
            onClick={() => setActiveTab(tab.key)}
            className={`px-4 py-2 text-sm font-medium border-b-2 transition-colors ${
              activeTab === tab.key
                ? "border-saffron-600 text-saffron-600"
                : "border-transparent text-stone-500 hover:text-stone-700"
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {activeTab === "text" && (
        <div className="bg-white p-6 rounded-lg border border-stone-200">
          <div className="indic-text whitespace-pre-wrap text-lg leading-relaxed">
            {comp.text_original}
          </div>
          {comp.lines && comp.lines.length > 0 && (
            <div className="mt-6 border-t pt-4">
              <h3 className="font-semibold mb-3">Verse-by-Verse</h3>
              {comp.lines.map((line: any) => (
                <div key={line.id} className="flex gap-4 py-2 border-b border-stone-100">
                  <span className="text-stone-400 text-sm w-8">{line.line_number}</span>
                  <div>
                    <p className="indic-text">{line.text}</p>
                    {line.transliteration && (
                      <p className="text-sm text-stone-500 italic">{line.transliteration}</p>
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {activeTab === "translations" && (
        <div className="space-y-4">
          {translations.length === 0 ? (
            <p className="text-stone-500 text-center py-6">No translations yet.</p>
          ) : (
            translations.map((t) => (
              <div key={t.id} className="bg-white p-5 rounded-lg border border-stone-200">
                <div className="flex justify-between text-sm text-stone-500 mb-2">
                  <span>{t.language?.name}</span>
                  {t.translator && <span>by {t.translator}</span>}
                </div>
                <p className="whitespace-pre-wrap">{t.text}</p>
                {t.notes && <p className="text-sm text-stone-400 mt-2">{t.notes}</p>}
              </div>
            ))
          )}
        </div>
      )}

      {activeTab === "interpretations" && (
        <div className="space-y-4">
          {interpretations.length === 0 ? (
            <p className="text-stone-500 text-center py-6">No interpretations yet.</p>
          ) : (
            interpretations.map((interp) => (
              <div key={interp.id} className="bg-white p-5 rounded-lg border border-stone-200">
                <div className="flex justify-between text-sm text-stone-500 mb-2">
                  {interp.author && <span>by {interp.author}</span>}
                  {interp.tradition && <span>{interp.tradition} tradition</span>}
                </div>
                <p className="whitespace-pre-wrap">{interp.text}</p>
              </div>
            ))
          )}
        </div>
      )}

      {activeTab === "musical" && (
        <div className="bg-white p-6 rounded-lg border border-stone-200">
          {musicalInfo ? (
            <div className="space-y-4">
              {musicalInfo.raga && (
                <div>
                  <h3 className="font-semibold text-stone-700">Raga</h3>
                  <Link href={`/ragas/${musicalInfo.raga.id}`} className="text-saffron-600 hover:underline text-lg">
                    {musicalInfo.raga.name}
                    {musicalInfo.raga.name_devanagari && ` (${musicalInfo.raga.name_devanagari})`}
                  </Link>
                </div>
              )}
              {musicalInfo.taal && (
                <div>
                  <h3 className="font-semibold text-stone-700">Taal</h3>
                  <Link href={`/taals/${musicalInfo.taal.id}`} className="text-saffron-600 hover:underline text-lg">
                    {musicalInfo.taal.name}
                    {musicalInfo.taal.name_devanagari && ` (${musicalInfo.taal.name_devanagari})`}
                  </Link>
                  <span className="ml-2 text-stone-500">({musicalInfo.taal.beats} beats)</span>
                </div>
              )}
              {musicalInfo.laya && (
                <div>
                  <h3 className="font-semibold text-stone-700">Laya (Tempo)</h3>
                  <p>{musicalInfo.laya}</p>
                </div>
              )}
              {musicalInfo.notation && (
                <div>
                  <h3 className="font-semibold text-stone-700">Notation</h3>
                  <pre className="bg-stone-50 p-3 rounded text-sm">{musicalInfo.notation}</pre>
                </div>
              )}
              {musicalInfo.performance_notes && (
                <div>
                  <h3 className="font-semibold text-stone-700">Performance Notes</h3>
                  <p>{musicalInfo.performance_notes}</p>
                </div>
              )}
            </div>
          ) : (
            <p className="text-stone-500 text-center py-6">No musical information assigned yet.</p>
          )}
        </div>
      )}

      {comp.notes && (
        <div className="mt-6 bg-amber-50 p-4 rounded-lg border border-amber-200">
          <h3 className="font-semibold text-stone-700 mb-1">Notes</h3>
          <p className="text-sm text-stone-600">{comp.notes}</p>
        </div>
      )}
    </div>
  );
}
