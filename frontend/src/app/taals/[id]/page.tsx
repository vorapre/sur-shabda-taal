"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

export default function TaalDetailPage() {
  const params = useParams();
  const id = params.id as string;
  const [taal, setTaal] = useState<any>(null);
  const [compositions, setCompositions] = useState<any[]>([]);

  useEffect(() => {
    api.getTaal(id).then(setTaal).catch(() => {});
    api.taalCompositions(id).then(setCompositions).catch(() => {});
  }, [id]);

  if (!taal) return <div className="text-center py-10">Loading...</div>;

  return (
    <div>
      <Link href="/taals" className="text-saffron-600 hover:underline text-sm">
        &larr; Back to Taals
      </Link>

      <h1 className="text-3xl font-bold mt-2">
        {taal.name}
        {taal.name_devanagari && (
          <span className="ml-3 indic-text text-stone-500">{taal.name_devanagari}</span>
        )}
      </h1>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-6">
        <div className="bg-white p-5 rounded-lg border border-stone-200 space-y-3">
          <h2 className="text-lg font-semibold border-b pb-2">Structure</h2>
          <p><span className="font-medium text-stone-500">Beats (Matras):</span> {taal.beats}</p>
          {taal.divisions && (
            <p>
              <span className="font-medium text-stone-500">Divisions:</span>{" "}
              {taal.divisions.join(" + ")} = {taal.beats}
            </p>
          )}
          <p><span className="font-medium text-stone-500">Sam:</span> Beat {taal.sam}</p>
          {taal.khali && <p><span className="font-medium text-stone-500">Khali:</span> Beat {taal.khali}</p>}
        </div>

        <div className="bg-white p-5 rounded-lg border border-stone-200 space-y-3">
          <h2 className="text-lg font-semibold border-b pb-2">Pattern</h2>
          {taal.bols && (
            <div>
              <span className="text-sm font-medium text-stone-500">Bols:</span>
              <p className="font-mono text-lg mt-1">{taal.bols}</p>
            </div>
          )}
          {taal.theka && taal.theka !== taal.bols && (
            <div>
              <span className="text-sm font-medium text-stone-500">Theka:</span>
              <p className="font-mono mt-1">{taal.theka}</p>
            </div>
          )}
        </div>
      </div>

      {taal.description && (
        <div className="mt-6 bg-sky-50 p-4 rounded-lg border border-sky-200">
          <p>{taal.description}</p>
        </div>
      )}

      <section className="mt-8">
        <h2 className="text-xl font-bold mb-3">Compositions in {taal.name} ({compositions.length})</h2>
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
          <p className="text-stone-500">No compositions assigned to this taal yet.</p>
        )}
      </section>
    </div>
  );
}
