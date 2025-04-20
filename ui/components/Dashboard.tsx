'use client';

import { ResultsView } from './ResultsView';
import { AccuracyChart, LatencyChart } from './Charts';

export function Dashboard() {
  return (
    <div>
      <h1>Evaluation Dashboard</h1>
      <ResultsView results={[]} />
      <AccuracyChart data={[]} />
      <LatencyChart data={[]} />
    </div>
  );
}

