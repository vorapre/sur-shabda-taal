"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { api } from "@/lib/api";

export default function NewCompositionPage() {
  const router = useRouter();
  const [languages, setLanguages] = useState<any[]>([]);
  const [scripts, setScripts] = useState<any[]>([]);
  const [form, setForm] = useState({
    title: "",
    type: "stotram",
    text_original: "",
    language_id: "",
    script_id: "",
    author: "",
    tradition: "",
    tags: "",
    notes: "",
  });
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    api.listLanguages().then(setLanguages).catch(() => {});
    api.listScripts().then(setScripts).catch(() => {});
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitting(true);
    try {
      const data = {
        ...form,
        tags: form.tags
          ? form.tags.split(",").map((t) => t.trim()).filter(Boolean)
          : [],
      };
      const comp = await api.createComposition(data);
      router.push(`/compositions/${comp.id}`);
    } catch (err: any) {
      alert(err.message);
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto">
      <Link href="/compositions" className="text-saffron-600 hover:underline text-sm">
        &larr; Back to Compositions
      </Link>
      <h1 className="text-3xl font-bold mt-2 mb-6">Add New Composition</h1>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-stone-700 mb-1">Title</label>
          <input
            required
            value={form.title}
            onChange={(e) => setForm({ ...form, title: e.target.value })}
            className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
          />
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-stone-700 mb-1">Type</label>
            <select
              value={form.type}
              onChange={(e) => setForm({ ...form, type: e.target.value })}
              className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
            >
              <option value="stotram">Stotram</option>
              <option value="mantra">Mantra</option>
              <option value="bhajan">Bhajan</option>
              <option value="kirtan">Kirtan</option>
              <option value="other">Other</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-stone-700 mb-1">Tradition</label>
            <input
              value={form.tradition}
              onChange={(e) => setForm({ ...form, tradition: e.target.value })}
              placeholder="e.g., Shaiva, Vaishnava, Shakta"
              className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
            />
          </div>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-stone-700 mb-1">Language</label>
            <select
              required
              value={form.language_id}
              onChange={(e) => setForm({ ...form, language_id: e.target.value })}
              className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
            >
              <option value="">Select language</option>
              {languages.map((lang) => (
                <option key={lang.id} value={lang.id}>
                  {lang.name}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-stone-700 mb-1">Script</label>
            <select
              required
              value={form.script_id}
              onChange={(e) => setForm({ ...form, script_id: e.target.value })}
              className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
            >
              <option value="">Select script</option>
              {scripts.map((script) => (
                <option key={script.id} value={script.id}>
                  {script.name}
                </option>
              ))}
            </select>
          </div>
        </div>

        <div>
          <label className="block text-sm font-medium text-stone-700 mb-1">Author / Attribution</label>
          <input
            value={form.author}
            onChange={(e) => setForm({ ...form, author: e.target.value })}
            placeholder="e.g., Adi Shankaracharya, Tulsidas"
            className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-stone-700 mb-1">
            Original Text
          </label>
          <textarea
            required
            rows={12}
            value={form.text_original}
            onChange={(e) => setForm({ ...form, text_original: e.target.value })}
            placeholder="Enter the composition text (each line will be treated as a verse)"
            className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none indic-text"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-stone-700 mb-1">Tags (comma-separated)</label>
          <input
            value={form.tags}
            onChange={(e) => setForm({ ...form, tags: e.target.value })}
            placeholder="e.g., devotional, Shiva, morning"
            className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-stone-700 mb-1">Notes</label>
          <textarea
            rows={3}
            value={form.notes}
            onChange={(e) => setForm({ ...form, notes: e.target.value })}
            className="w-full px-3 py-2 border border-stone-300 rounded-md focus:ring-2 focus:ring-saffron-500 focus:outline-none"
          />
        </div>

        <button
          type="submit"
          disabled={submitting}
          className="w-full px-4 py-2 bg-saffron-600 text-white rounded-md hover:bg-saffron-700 transition-colors disabled:opacity-50"
        >
          {submitting ? "Creating..." : "Create Composition"}
        </button>
      </form>
    </div>
  );
}
