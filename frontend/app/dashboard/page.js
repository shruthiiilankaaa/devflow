"use client";

import { useEffect, useState } from "react";

export default function Dashboard() {
  const [devDNA, setDevDNA] = useState([]);
  const [trend, setTrend] = useState(null);
  const [loadingDNA, setLoadingDNA] = useState(true);

  useEffect(() => {
    // Fetch Dev DNA
    fetch("http://127.0.0.1:8000/insights/dev-dna")
      .then((res) => res.json())
      .then((data) => {
        setDevDNA(data.dev_dna || []);
        setLoadingDNA(false);
      })
      .catch(() => {
        setDevDNA(["Unavailable"]);
        setLoadingDNA(false);
      });

    // Fetch Trends
    fetch("http://127.0.0.1:8000/insights/trends")
      .then((res) => res.json())
      .then(setTrend)
      .catch(() => setTrend(null));
  }, []);

  return (
    <div className="min-h-screen bg-zinc-950 text-white">

      {/* ================= HEADER ================= */}
      <header className="border-b border-zinc-800 px-8 py-6">
        <h1 className="text-3xl font-bold tracking-tight">DevFlow Dashboard</h1>
        <p className="text-zinc-400 mt-1">
          AI-powered developer productivity & burnout analytics
        </p>
      </header>

      {/* ================= HERO METRICS ================= */}
      <section className="px-8 py-6 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <Metric label="Productivity Score" value="82" unit="/100" color="text-indigo-400" />
        <Metric label="Burnout Risk" value="Low" color="text-green-400" />
        <Metric label="Active Days" value="14" unit=" days" color="text-amber-400" />
        <Metric label="Consistency" value="High" color="text-emerald-400" />
      </section>

      {/* ================= MAIN GRID ================= */}
      <main className="px-8 pb-10 grid grid-cols-1 gap-6">

        {/* -------- Burnout Risk -------- */}
        <div className="bg-zinc-900 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">Burnout Risk</h2>

          <div className="mt-6">
            <div className="w-full h-3 bg-zinc-800 rounded-full overflow-hidden">
              <div className="h-full w-[30%] bg-gradient-to-r from-green-400 to-emerald-500 rounded-full" />
            </div>

            <p className="mt-3 text-2xl font-bold text-green-400">Low</p>
            <p className="text-zinc-400 text-sm">Confidence: 73%</p>
          </div>
        </div>

        {/* -------- Peak Productivity -------- */}
        <div className="bg-zinc-900 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">Peak Productivity</h2>

          <p className="mt-6 text-3xl font-bold">9:00 – 11:00 AM</p>
          <p className="mt-2 text-zinc-400 text-sm">
            Based on commit frequency & time-of-day patterns
          </p>
        </div>

        {/* -------- Developer DNA -------- */}
        <div className="bg-gradient-to-br from-zinc-900 to-zinc-950 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">Developer DNA</h2>
          <p className="text-sm text-zinc-400 mt-1">
            Generated from behavioral signals
          </p>

          <div className="mt-5 flex gap-2 flex-wrap">
            {loadingDNA && (
              <span className="text-zinc-400 text-sm">Loading…</span>
            )}

            {!loadingDNA &&
              devDNA.map((trait, index) => (
                <span
                  key={index}
                  className="px-4 py-1 rounded-full text-sm font-medium bg-indigo-500/20 text-indigo-400"
                >
                  {trait}
                </span>
              ))}
          </div>
        </div>

        {/* -------- Weekly Insight -------- */}
        <div className="bg-zinc-900 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">This Week’s Insight</h2>

          {trend && trend.alert ? (
            <p className="mt-4 text-zinc-300 text-lg leading-relaxed">
              Late-night work increased by{" "}
              <span className="text-amber-400 font-bold">
                {trend.late_night_change_pct}%
              </span>{" "}
              compared to last week. {trend.alert}
            </p>
          ) : (
            <p className="mt-4 text-zinc-400 text-lg">
              No significant behavioral changes detected this week.
            </p>
          )}
        </div>
      </main>
    </div>
  );
}

/* ================= METRIC COMPONENT ================= */

function Metric({ label, value, unit = "", color }) {
  return (
    <div className="bg-zinc-900/60 backdrop-blur rounded-xl p-5 border border-zinc-800">
      <p className="text-sm text-zinc-400">{label}</p>
      <p className={`text-3xl font-bold mt-2 ${color}`}>
        {value}
        <span className="text-lg text-zinc-400">{unit}</span>
      </p>
    </div>
  );
}
