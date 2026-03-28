"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

const NAV_ITEMS = [
  { href: "/", label: "Home" },
  { href: "/compositions", label: "Compositions" },
  { href: "/lexicon", label: "Lexicon" },
  { href: "/ragas", label: "Ragas" },
  { href: "/taals", label: "Taals" },
  { href: "/sources", label: "Sources" },
  { href: "/transliterate", label: "Transliterate" },
];

export default function Navigation() {
  const pathname = usePathname();

  return (
    <nav className="bg-stone-800 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          <Link href="/" className="text-xl font-bold text-saffron-400">
            Sur Shabda Taal
          </Link>
          <div className="flex space-x-1">
            {NAV_ITEMS.map((item) => (
              <Link
                key={item.href}
                href={item.href}
                className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                  pathname === item.href ||
                  (item.href !== "/" && pathname.startsWith(item.href))
                    ? "bg-saffron-600 text-white"
                    : "text-stone-300 hover:bg-stone-700 hover:text-white"
                }`}
              >
                {item.label}
              </Link>
            ))}
          </div>
        </div>
      </div>
    </nav>
  );
}
