"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

export default function WordDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const [word, setWord] = useState<any>(null);
  const [relations, setRelations] = useState<any[]>([]);
  const [compositions, setCompositions] = useState<any[]>([]);

  useEffect(() => {
    api.getWord(id).then(setWord).catch(() => {});
    api.listWords({ search: "" }).then(() => {
      api
        .wordCompositions(id)
        .then(setCompositions)
        .catch(() => {});
    });
    fetch(`${process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api"}/words/${id}/relations`)
      .then((r) => r.json())
      .then(setRelations)
      .catch(() => {});
  }, [id]);

  if (!word) return <div className="text-center py-10">Loading...</div>;

  return (
    <div>
      <Link href="/lexicon" className="text-saffron-600 hover:underline text-sm">
        &larr; Back to Lexicon
      </Link>

      <div className="mt-2 mb-6">
        <h1 className="text-4xl font-bold indic-text">{word.text}</h1>
        <div className="flex gap-3 text-sm text-stone-500 mt-1">
          <span>{word.language?.name}</span>
          <span>{word.script?.name}</span>
          {word.root_form && <span>Root: {word.root_form}</span>}
        </div>
      </div>

      {word.etymology && (
        <div className="bg-amber-50 p-4 rounded-lg border border-amber-200 mb-6">
          <h3 className="font-semibold text-stone-700 mb-1">Etymology</h3>
          <p className="text-sm">{word.etymology}</p>
        </div>
      )}

      {word.grammatical_info && (
        <div className="bg-white p-4 rounded-lg border border-stone-200 mb-6">
          <h3 className="font-semibold text-stone-700 mb-2">Grammatical Info</h3>
          <div className="flex flex-wrap gap-2">
            {Object.entries(word.grammatical_info).map(([key, value]) => (
              <span key={key} className="px-2 py-1 text-xs bg-stone-100 rounded">
                {key}: {String(value)}
              </span>
            ))}
          </div>
        </div>
      )}

      <div className="space-y-6">
        <section>
          <h2 className="text-xl font-bold mb-3">
            Meanings ({word.meanings?.length || 0})
          </h2>
          {word.meanings && word.meanings.length > 0 ? (
            <div className="space-y-2">
              {word.meanings.map((m: any) => (
                <div key={m.id} className="bg-white p-4 rounded-lg border border-stone-200">
                  <p className="font-medium">{m.meaning}</p>
                  <div className="text-sm text-stone-500 mt-1">
                    {m.context && <span>Context: {m.context}</span>}
                    {m.example_usage && <p className="indic-text mt-1">Example: {m.example_usage}</p>}
                    {m.source_reference && <p>Source: {m.source_reference}</p>}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-stone-500">No meanings defined yet.</p>
          )}
        </section>

        <section>
          <h2 className="text-xl font-bold mb-3">
            Forms ({word.forms?.length || 0})
          </h2>
          {word.forms && word.forms.length > 0 ? (
            <div className="grid grid-cols-2 gap-2">
              {word.forms.map((f: any) => (
                <div key={f.id} className="bg-white p-3 rounded-lg border border-stone-200">
                  <span className="indic-text font-medium">{f.form_text}</span>
                  <span className="text-sm text-stone-500 ml-2">{f.form_type}</span>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-stone-500">No forms recorded yet.</p>
          )}
        </section>

        {relations.length > 0 && (
          <section>
            <h2 className="text-xl font-bold mb-3">Related Words</h2>
            <div className="space-y-2">
              {relations.map((r: any) => (
                <Link
                  key={r.id}
                  href={`/lexicon/${r.related_word_id}`}
                  className="flex items-center gap-3 p-3 bg-white rounded-lg border border-stone-200 hover:shadow-md"
                >
                  <span className="px-2 py-0.5 text-xs bg-sky-100 text-sky-800 rounded">
                    {r.relation_type}
                  </span>
                  <span className="indic-text">{r.related_word?.text}</span>
                </Link>
              ))}
            </div>
          </section>
        )}

        <section>
          <h2 className="text-xl font-bold mb-3">
            Appears in Compositions ({compositions.length})
          </h2>
          {compositions.length > 0 ? (
            <div className="space-y-2">
              {compositions.map((occ: any, i: number) => (
                <Link
                  key={i}
                  href={`/compositions/${occ.composition_id}`}
                  className="flex items-center justify-between p-3 bg-white rounded-lg border border-stone-200 hover:shadow-md"
                >
                  <div>
                    <span className="font-medium">{occ.composition_title}</span>
                    <span className="text-sm text-stone-500 ml-2">
                      Line {occ.line_number}, Position {occ.position}
                    </span>
                  </div>
                  <span className="indic-text text-sm">{occ.form}</span>
                </Link>
              ))}
            </div>
          ) : (
            <p className="text-stone-500">This word has not been linked to any compositions yet.</p>
          )}
        </section>
      </div>
    </div>
  );
}
