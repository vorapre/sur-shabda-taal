"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

export default function RagaDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const [raga, setRaga] = useState<any>(null);
  const [compositions, setCompositions] = useState<any[]>([]);

  useEffect(() => {
    api.getRaga(id).then(setRaga).catch(() => {});
    api.ragaCompositions(id).then(setCompositions).catch(() => {});
  }, [id]);

  if (!raga) return <div className="text-center py-10">Loading...</div>;

  return (
    <div>
      <Link href="/ragas" className="text-saffron-600 hover:underline text-sm">
        &larr; Back to Ragas
      </Link>

      <h1 className="text-3xl font-bold mt-2">
        {raga.name}
        {raga.name_devanagari && (
          <span className="ml-3 indic-text text-stone-500">{raga.name_devanagari}</span>
        )}
      </h1>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6">
        <div className="bg-white p-5 rounded-lg border border-stone-200 space-y-3">
          <h2 className="text-lg font-semibold border-b pb-2">Scale</h2>
          {raga.arohana && (
            <div>
              <span className="text-sm font-medium text-stone-500">Arohana:</span>
              <p className="font-mono text-lg">{raga.arohana}</p>
            </div>
          )}
          {raga.avarohana && (
            <div>
              <span className="text-sm font-medium text-stone-500">Avarohana:</span>
              <p className="font-mono text-lg">{raga.avarohana}</p>
            </div>
          )}
          {raga.pakad && (
            <div>
              <span className="text-sm font-medium text-stone-500">Pakad:</span>
              <p className="font-mono">{raga.pakad}</p>
            </div>
          )}
        </div>

        <div className="bg-white p-5 rounded-lg border border-stone-200 space-y-3">
          <h2 className="text-lg font-semibold border-b pb-2">Characteristics</h2>
          {raga.thaat && <p><span className="font-medium text-stone-500">Thaat:</span> {raga.thaat}</p>}
          {raga.vadi && <p><span className="font-medium text-stone-500">Vadi:</span> {raga.vadi}</p>}
          {raga.samvadi && <p><span className="font-medium text-stone-500">Samvadi:</span> {raga.samvadi}</p>}
          {raga.time_of_day && <p><span className="font-medium text-stone-500">Time:</span> {raga.time_of_day}</p>}
          {raga.rasa && <p><span className="font-medium text-stone-500">Rasa:</span> {raga.rasa}</p>}
        </div>
      </div>

      {raga.description && (
        <div className="mt-6 bg-amber-50 p-4 rounded-lg border border-amber-200">
          <p>{raga.description}</p>
        </div>
      )}

      <section className="mt-8">
        <h2 className="text-xl font-bold mb-3">Compositions in {raga.name} ({compositions.length})</h2>
        {compositions.length > 0 ? (
          <div className="space-y-2">
            {compositions.map((c: any) => (
              <Link
                key={c.id}
                href={`/compositions/${c.id}`}
                className="flex justify-between p-3 bg-white rounded-lg border border-stone-200 hover:shadow-md"
              >
                <span className="font-medium">{c.title}</span>
                <span className="text-sm text-stone-500">{c.type}{c.author ? ` by ${c.author}` : ""}</span>
              </Link>
            ))}
          </div>
        ) : (
          <p className="text-stone-500">No compositions assigned to this raga yet.</p>
        )}
      </section>
    </div>
  );
}
