import { useEffect, useState } from 'react'

type Stat = { region: string; indicator: string; value: number }

function App() {
  const [stats, setStats] = useState<Stat[]>([])
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetch('/api/stats')
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`)
        return res.json()
      })
      .then(setStats)
      .catch((e) => setError(e.message))
  }, [])

  if (error) return <p>Error: {error}</p>

  return (
    <div>
      <h1>Canada Health Watch</h1>
      <table>
        <thead>
          <tr>
            <th>Region</th>
            <th>Indicator</th>
            <th>Value</th>
          </tr>
        </thead>
        <tbody>
          {stats.map((s, i) => (
            <tr key={i}>
              <td>{s.region}</td>
              <td>{s.indicator}</td>
              <td>{s.value}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default App