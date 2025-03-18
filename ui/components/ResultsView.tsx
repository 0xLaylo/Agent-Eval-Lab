'use client';

interface Result {
  scenario: string;
  passed: boolean;
  latency: number;
}

export function ResultsView({ results }: { results: Result[] }) {
  return (
    <div>
      <h2>Evaluation Results</h2>
      <table>
        <thead>
          <tr>
            <th>Scenario</th>
            <th>Status</th>
            <th>Latency</th>
          </tr>
        </thead>
        <tbody>
          {results.map((result, idx) => (
            <tr key={idx}>
              <td>{result.scenario}</td>
              <td>{result.passed ? '✓' : '✗'}</td>
              <td>{result.latency}ms</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

