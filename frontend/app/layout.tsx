import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "PQC Crypto-Agility Platform",
  description: "Enterprise post-quantum migration control plane",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

