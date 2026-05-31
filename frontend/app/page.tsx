import { Activity, FileCheck2, GitBranch, KeyRound, ShieldCheck } from "lucide-react";

const metrics = [
  { label: "Assets discovered", value: "0", icon: Activity },
  { label: "CBOMs anchored", value: "0", icon: FileCheck2 },
  { label: "Provider profiles", value: "0", icon: KeyRound },
  { label: "Open approvals", value: "0", icon: ShieldCheck },
];

export default function Home() {
  return (
    <main className="min-h-screen">
      <header className="border-b border-border bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
          <div>
            <h1 className="text-lg font-semibold tracking-normal">PQC Crypto-Agility Platform</h1>
            <p className="text-sm text-slate-600">Control plane for governed migration workflows</p>
          </div>
          <div className="flex items-center gap-2 rounded-md border border-border px-3 py-2 text-sm">
            <GitBranch className="h-4 w-4 text-teal-700" />
            Local-first
          </div>
        </div>
      </header>
      <section className="mx-auto grid max-w-7xl gap-4 px-6 py-6 md:grid-cols-4">
        {metrics.map((metric) => (
          <article key={metric.label} className="rounded-md border border-border bg-white p-4">
            <div className="flex items-center justify-between">
              <metric.icon className="h-5 w-5 text-teal-700" />
              <span className="text-2xl font-semibold">{metric.value}</span>
            </div>
            <p className="mt-3 text-sm text-slate-600">{metric.label}</p>
          </article>
        ))}
      </section>
      <section className="mx-auto grid max-w-7xl gap-4 px-6 pb-8 lg:grid-cols-[1.2fr_0.8fr]">
        <div className="rounded-md border border-border bg-white p-5">
          <h2 className="text-base font-semibold">Migration Workflows</h2>
          <div className="mt-4 rounded-md border border-dashed border-border p-6 text-sm text-slate-600">
            No active workflows.
          </div>
        </div>
        <div className="rounded-md border border-border bg-white p-5">
          <h2 className="text-base font-semibold">Governance Queue</h2>
          <div className="mt-4 rounded-md border border-dashed border-border p-6 text-sm text-slate-600">
            No approvals waiting.
          </div>
        </div>
      </section>
    </main>
  );
}

