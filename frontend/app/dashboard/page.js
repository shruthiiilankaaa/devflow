export default function Dashboard() {
  return (
    <div className="min-h-screen bg-zinc-950 text-white">
      
      {/* Header */}
      <header className="border-b border-zinc-800 p-6">
        <h1 className="text-2xl font-bold">DevFlow Dashboard</h1>
        <p className="text-zinc-400">Developer Productivity Analytics</p>
      </header>

      {/* Main Grid */}
      <main className="p-6 grid grid-cols-1 md:grid-cols-3 gap-6">

        {/* Burnout Card */}
        <div className="bg-zinc-900 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">Burnout Risk</h2>
          <p className="text-4xl mt-4 font-bold text-green-400">Low</p>
          <p className="text-zinc-400 mt-2">Confidence: 73%</p>
        </div>

        {/* Productivity Card */}
        <div className="bg-zinc-900 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">Peak Productivity</h2>
          <p className="text-2xl mt-4">9:00–11:00 AM</p>
          <p className="text-zinc-400 mt-2">Based on commit patterns</p>
        </div>

        {/* Dev DNA Card */}
        <div className="bg-zinc-900 rounded-xl p-6 border border-zinc-800">
          <h2 className="text-lg font-semibold">Dev DNA</h2>
          <div className="mt-4 flex gap-2 flex-wrap">
            <span className="px-3 py-1 bg-indigo-500/20 text-indigo-400 rounded-full text-sm">Night Owl</span>
            <span className="px-3 py-1 bg-emerald-500/20 text-emerald-400 rounded-full text-sm">Deep Focus</span>
            <span className="px-3 py-1 bg-amber-500/20 text-amber-400 rounded-full text-sm">Bursty</span>
          </div>
        </div>

      </main>
    </div>
  );
}
