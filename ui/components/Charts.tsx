'use client';

interface ChartData {
  label: string;
  value: number;
}

export function AccuracyChart({ data }: { data: ChartData[] }) {
  return (
    <div>
      <h3>Accuracy Chart</h3>
      {/* Chart visualization */}
    </div>
  );
}

export function LatencyChart({ data }: { data: ChartData[] }) {
  return (
    <div>
      <h3>Latency Chart</h3>
      {/* Chart visualization */}
    </div>
  );
}

