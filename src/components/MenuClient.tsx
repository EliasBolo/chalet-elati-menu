"use client";

import { useEffect, useRef, useState } from "react";
import { MENU_CATEGORIES, type Lang } from "@/data/menu";

export default function MenuClient() {
  const [lang, setLang] = useState<Lang>("el");
  const [activeCategory, setActiveCategory] = useState<string>(
    MENU_CATEGORIES[0].id
  );
  const navRefs = useRef<Record<string, HTMLButtonElement | null>>({});

  useEffect(() => {
    document.documentElement.lang = lang;
  }, [lang]);

  useEffect(() => {
    const sections = MENU_CATEGORIES.map((c) =>
      document.getElementById(c.id)
    ).filter((el): el is HTMLElement => el !== null);

    if (sections.length === 0) return;

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((entry) => entry.isIntersecting)
          .sort(
            (a, b) => a.boundingClientRect.top - b.boundingClientRect.top
          );
        if (visible.length > 0) {
          const id = visible[0].target.id;
          setActiveCategory(id);
          const btn = navRefs.current[id];
          if (btn) {
            btn.scrollIntoView({
              behavior: "smooth",
              inline: "center",
              block: "nearest",
            });
          }
        }
      },
      {
        rootMargin: "-110px 0px -65% 0px",
        threshold: 0,
      }
    );

    sections.forEach((sec) => observer.observe(sec));
    return () => observer.disconnect();
  }, []);

  const handleJump = (id: string) => {
    setActiveCategory(id);
    const el = document.getElementById(id);
    if (el) {
      const y = el.getBoundingClientRect().top + window.scrollY - 76;
      window.scrollTo({ top: y, behavior: "smooth" });
    }
  };

  return (
    <div className="min-h-screen bg-[#0c0c0b] text-[#f4f1ea]">
      {/* Subtle Top Ambient Hero */}
      <header className="hero-glow relative border-b border-[rgba(200,169,106,0.14)]">
        {/* Language Toggle Bar */}
        <div className="mx-auto flex max-w-2xl items-center justify-between px-5 pt-4">
          <span className="text-[10px] tracking-[0.26em] text-[#9e978b] uppercase">
            {lang === "el" ? "Ελάτη Αρκαδίας" : "Elati, Arcadia"}
          </span>

          <div
            role="group"
            aria-label="Language"
            className="inline-flex items-center rounded-full border border-[rgba(200,169,106,0.22)] bg-[#151412]/90 p-0.5 text-[11px] font-medium tracking-[0.14em]"
          >
            <button
              type="button"
              onClick={() => setLang("el")}
              className={`rounded-full px-3 py-1 transition-colors duration-200 ${
                lang === "el"
                  ? "bg-[#c8a96a] text-[#0c0c0b]"
                  : "text-[#9e978b] hover:text-[#f4f1ea]"
              }`}
              aria-pressed={lang === "el"}
            >
              EL
            </button>
            <button
              type="button"
              onClick={() => setLang("en")}
              className={`rounded-full px-3 py-1 transition-colors duration-200 ${
                lang === "en"
                  ? "bg-[#c8a96a] text-[#0c0c0b]"
                  : "text-[#9e978b] hover:text-[#f4f1ea]"
              }`}
              aria-pressed={lang === "en"}
            >
              EN
            </button>
          </div>
        </div>

        {/* Centered Brand Hero */}
        <div className="mx-auto flex max-w-2xl flex-col items-center px-5 pt-7 pb-8 text-center">
          <img
            src="/logo.webp"
            alt="Chalet Elati"
            width={492}
            height={250}
            fetchPriority="high"
            className="h-auto w-[195px] sm:w-[230px] select-none object-contain"
          />

          {/* Subtle Gold Divider with Minimal Festive Star */}
          <div
            className="mt-5 flex w-full max-w-[240px] items-center gap-3"
            aria-hidden="true"
          >
            <span className="h-px flex-1 bg-gradient-to-r from-transparent via-[#c8a96a]/50 to-[#c8a96a]/70" />
            <svg
              width="12"
              height="12"
              viewBox="0 0 24 24"
              fill="none"
              className="text-[#c8a96a]"
            >
              <path
                d="M12 2L14.2 9.8L22 12L14.2 14.2L12 22L9.8 14.2L2 12L9.8 9.8L12 2Z"
                fill="currentColor"
              />
            </svg>
            <span className="h-px flex-1 bg-gradient-to-l from-transparent via-[#c8a96a]/50 to-[#c8a96a]/70" />
          </div>

          <p className="mt-4 inline-flex items-center gap-2 rounded-full border border-[rgba(200,169,106,0.28)] bg-[#151412]/80 px-4 py-1.5 text-[11px] font-medium tracking-[0.24em] text-[#e3cc99] uppercase">
            Limited Christmas Menu
          </p>
        </div>
      </header>

      {/* Sticky Category Navigation */}
      <nav
        aria-label={lang === "el" ? "Κατηγορίες μενού" : "Menu categories"}
        className="sticky top-0 z-30 border-b border-[rgba(244,241,234,0.08)] bg-[#0c0c0b]/90 backdrop-blur-md"
      >
        <div className="no-scrollbar mx-auto flex max-w-2xl items-center gap-2 overflow-x-auto px-4 py-3 sm:justify-center">
          {MENU_CATEGORIES.map((category) => {
            const isActive = activeCategory === category.id;
            return (
              <button
                key={category.id}
                ref={(el) => {
                  navRefs.current[category.id] = el;
                }}
                type="button"
                onClick={() => handleJump(category.id)}
                className={`shrink-0 rounded-full border px-4 py-1.5 text-[12px] font-medium tracking-[0.06em] transition-all duration-200 ${
                  isActive
                    ? "border-[#c8a96a] bg-[#c8a96a]/15 text-[#e3cc99]"
                    : "border-transparent bg-[#151412] text-[#9e978b] hover:border-[rgba(200,169,106,0.22)] hover:text-[#f4f1ea]"
                }`}
              >
                {category.navLabel[lang]}
              </button>
            );
          })}
        </div>
      </nav>

      {/* Main Menu Content */}
      <main className="mx-auto max-w-2xl px-4 pt-8 pb-20 sm:px-6">
        <div className="space-y-14">
          {MENU_CATEGORIES.map((category) => (
            <section
              key={category.id}
              id={category.id}
              className="scroll-mt-20"
            >
              {/* Category Header */}
              <div className="mb-6 flex items-baseline justify-between border-b border-[rgba(200,169,106,0.24)] pb-3">
                <h2 className="font-serif-display text-[30px] leading-tight font-medium tracking-[0.02em] text-[#f4f1ea] sm:text-[34px]">
                  {category.title[lang]}
                </h2>
                <span
                  className="text-[11px] tracking-[0.2em] text-[#c8a96a]/70 uppercase"
                  aria-hidden="true"
                >
                  ✦
                </span>
              </div>

              {/* Subcategories */}
              <div className="space-y-6">
                {category.subcategories.map((sub) => (
                  <div
                    key={sub.id}
                    className="rounded-2xl border border-[rgba(244,241,234,0.06)] bg-[#151412] px-5 py-5 sm:px-7 sm:py-6"
                  >
                    <h3 className="mb-4 text-[12px] font-semibold tracking-[0.22em] text-[#c8a96a] uppercase">
                      {sub.title[lang]}
                    </h3>

                    <ul className="divide-y divide-[rgba(244,241,234,0.07)]">
                      {sub.items.map((item, idx) => (
                        <li
                          key={`${sub.id}-${idx}`}
                          className="flex items-baseline justify-between gap-4 py-3.5 first:pt-1 last:pb-1"
                        >
                          <div className="min-w-0 flex-1 pr-2">
                            <p className="text-[15px] leading-snug font-medium text-[#f4f1ea] sm:text-[15.5px]">
                              {item.name[lang]}
                            </p>
                            {item.description && (
                              <p className="mt-1 text-[13px] leading-relaxed font-light text-[#9e978b]">
                                {item.description[lang]}
                              </p>
                            )}
                          </div>
                          <span className="tabular-price shrink-0 text-right text-[14.5px] font-medium tracking-[0.01em] text-[#e3cc99] sm:text-[15px]">
                            {item.price}
                          </span>
                        </li>
                      ))}
                    </ul>

                    {sub.note && (
                      <p className="mt-4 border-t border-[rgba(200,169,106,0.16)] pt-3.5 text-[12.5px] leading-relaxed italic text-[#9e978b]">
                        {sub.note[lang]}
                      </p>
                    )}
                  </div>
                ))}
              </div>
            </section>
          ))}
        </div>
      </main>

      {/* Google Reviews & Social — bottom of the catalogue */}
      <section
        aria-labelledby="google-reviews-heading"
        className="mx-auto max-w-2xl px-4 pb-16 sm:px-6"
      >
        <div className="rounded-2xl border border-[rgba(200,169,106,0.22)] bg-[#151412] px-5 py-8 text-center sm:px-7 sm:py-9">
          <div
            className="flex items-center justify-center gap-1 text-[13px] tracking-[0.28em] text-[#c8a96a]"
            aria-hidden="true"
          >
            <span>★</span>
            <span>★</span>
            <span>★</span>
            <span>★</span>
            <span>★</span>
          </div>

          <h2
            id="google-reviews-heading"
            className="font-serif-display mt-4 text-[26px] leading-tight font-medium tracking-[0.02em] text-[#f4f1ea] sm:text-[30px]"
          >
            {lang === "el"
              ? "Αφήστε μας μια κριτική στο Google"
              : "Leave us a Google Review"}
          </h2>
          <p className="mt-2 text-[13.5px] leading-relaxed font-light text-[#9e978b]">
            {lang === "el"
              ? "Η γνώμη σας σημαίνει πολλά για εμάς"
              : "Your feedback means a lot to us"}
          </p>

          <div className="mt-6 flex justify-center">
            <div className="rounded-2xl border border-[rgba(200,169,106,0.38)] bg-[#f8f5ee] p-2.5 shadow-[0_0_0_6px_rgba(200,169,106,0.06)]">
              <img
                src="/google-review-qr.svg"
                alt={
                  lang === "el"
                    ? "QR κωδικός για κριτική στο Google"
                    : "QR code to leave a Google review"
                }
                width={156}
                height={156}
                className="block h-[156px] w-[156px] rounded-lg"
              />
            </div>
          </div>

          <a
            href="https://search.google.com/local/writereview?placeid=ChIJCXxUuC1sYBMRyYrW8v-jmw0"
            target="_blank"
            rel="noopener noreferrer"
            className="mt-6 inline-flex items-center gap-2 rounded-full border border-[rgba(200,169,106,0.45)] bg-[#c8a96a]/10 px-5 py-2.5 text-[12px] font-medium tracking-[0.16em] text-[#e3cc99] uppercase transition-colors duration-200 hover:border-[#c8a96a] hover:bg-[#c8a96a]/20"
          >
            {lang === "el" ? "Γράψτε μια κριτική" : "Write a Review"}
            <span aria-hidden="true">↗</span>
          </a>

          <div
            className="mx-auto mt-8 flex w-full max-w-[220px] items-center gap-3"
            aria-hidden="true"
          >
            <span className="h-px flex-1 bg-gradient-to-r from-transparent via-[#c8a96a]/40 to-[#c8a96a]/60" />
            <span className="text-[10px] text-[#c8a96a]">✦</span>
            <span className="h-px flex-1 bg-gradient-to-l from-transparent via-[#c8a96a]/40 to-[#c8a96a]/60" />
          </div>

          <p className="mt-5 text-[11px] font-medium tracking-[0.22em] text-[#9e978b] uppercase">
            {lang === "el" ? "Ακολουθήστε μας" : "Follow us"}
          </p>

          <div className="mt-3.5 flex flex-wrap items-center justify-center gap-2.5">
            <a
              href="https://www.instagram.com/chalet.elati/"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 rounded-full border border-[#c8a96a]/30 bg-[#151412] px-4 py-2 text-[12.5px] font-medium tracking-[0.04em] text-[#f4f1ea] transition-colors duration-200 hover:border-[#c8a96a]/70 hover:bg-[#1c1a17]"
            >
              <svg
                width="16"
                height="16"
                viewBox="0 0 24 24"
                fill="none"
                aria-hidden="true"
                className="text-[#c8a96a]"
              >
                <rect
                  x="3.2"
                  y="3.2"
                  width="17.6"
                  height="17.6"
                  rx="5"
                  stroke="currentColor"
                  strokeWidth="1.6"
                />
                <circle
                  cx="12"
                  cy="12"
                  r="4.1"
                  stroke="currentColor"
                  strokeWidth="1.6"
                />
                <circle cx="17.15" cy="6.85" r="1.05" fill="currentColor" />
              </svg>
              Instagram
            </a>
            <a
              href="https://www.facebook.com/chalet.elati"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 rounded-full border border-[#c8a96a]/30 bg-[#151412] px-4 py-2 text-[12.5px] font-medium tracking-[0.04em] text-[#f4f1ea] transition-colors duration-200 hover:border-[#c8a96a]/70 hover:bg-[#1c1a17]"
            >
              <svg
                width="16"
                height="16"
                viewBox="0 0 24 24"
                fill="currentColor"
                aria-hidden="true"
                className="text-[#c8a96a]"
              >
                <path d="M14.2 8.4V6.9c0-.7.5-1.1 1.2-1.1h1.5V3.2h-2.2c-2.5 0-4.1 1.6-4.1 4.1v1.1H8.7v2.8h1.9V21h3.1v-9.8h2.4l.4-2.8h-2.3Z" />
              </svg>
              Facebook
            </a>
          </div>
        </div>
      </section>

      {/* Minimal Footer */}
      <footer className="border-t border-[rgba(244,241,234,0.07)] bg-[#0a0a09] px-5 py-10 text-center">
        <div className="mx-auto flex max-w-2xl flex-col items-center gap-3">
          <p className="font-serif-display text-lg tracking-[0.08em] text-[#c8a96a]">
            CHALET ELATI
          </p>
          <p className="text-[12px] text-[#9e978b]">
            {lang === "el"
              ? "Οι τιμές περιλαμβάνουν όλους τους νόμιμους φόρους."
              : "All prices include applicable taxes."}
          </p>
          <a
            href="https://chalet-elati.gr"
            target="_blank"
            rel="noopener noreferrer"
            className="mt-1 inline-flex items-center gap-1.5 text-[12px] tracking-[0.14em] text-[#e3cc99]/80 uppercase transition-colors hover:text-[#e3cc99]"
          >
            chalet-elati.gr
            <span aria-hidden="true">↗</span>
          </a>
        </div>
      </footer>
    </div>
  );
}
