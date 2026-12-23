import type { Metadata, Viewport } from "next";
import { EB_Garamond, Manrope } from "next/font/google";
import "./globals.css";

const ebGaramond = EB_Garamond({
  subsets: ["latin", "greek"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-serif-display",
  display: "swap",
});

const manrope = Manrope({
  subsets: ["latin", "greek"],
  weight: ["300", "400", "500", "600"],
  variable: "--font-manrope",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Chalet Elati — Limited Christmas Menu",
  description:
    "Limited Christmas Menu at Chalet Elati, Arcadia. Coffees, artisanal teas, comfort mountain dishes, desserts, and curated wines.",
  openGraph: {
    title: "Chalet Elati — Limited Christmas Menu",
    description:
      "Digital menu for Chalet Elati, Elati Arcadia. Coffees, mountain cuisine, desserts & wines.",
    type: "website",
  },
};

export const viewport: Viewport = {
  themeColor: "#0c0c0b",
  width: "device-width",
  initialScale: 1,
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="el" className={`${ebGaramond.variable} ${manrope.variable} dark`}>
      <body className="min-h-screen bg-[#0c0c0b] text-[#f4f1ea] selection:bg-[#c8a96a]/30 selection:text-[#f4f1ea]">
        {children}
      </body>
    </html>
  );
}
