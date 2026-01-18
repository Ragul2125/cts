import { useState } from 'react'
import './App.css'

function App() {
  const [patientText, setPatientText] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleAnalyze = async () => {
    setLoading(true)
    setError(null)
    setResult(null)
    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ patient_text: patientText }),
      })

      if (!response.ok) {
        throw new Error('Failed to analyze data')
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <header className="header">
        <h1>Prior Authorization Agent</h1>
        <p>AI-Powered Medical Claim Analysis</p>
      </header>

      <main className="main-content">
        <div className="input-section">
          <h2>Clinical Notes</h2>
          <textarea
            value={patientText}
            onChange={(e) => setPatientText(e.target.value)}
            placeholder="Paste patient clinical notes/file content here..."
            rows={15}
            className="text-area"
          />
          <button
            onClick={handleAnalyze}
            disabled={loading || !patientText.trim()}
            className="analyze-btn"
          >
            {loading ? 'Analyzing...' : 'Analyze Case'}
          </button>
        </div>

        <div className="output-section">
          {error && <div className="error-box">{error}</div>}

          {result && (
            <div className={`result-box ${result.decision === 'APPROVED' ? 'approved' : 'denied'}`}>
              <h2>Decision: {result.decision}</h2>
              <div className="reason-content">
                <h3>Reasoning:</h3>
                <p>{result.reason}</p>
              </div>
            </div>
          )}

          {!result && !loading && !error && (
            <div className="placeholder-box">
              <p>Result will appear here...</p>
            </div>
          )}
        </div>
      </main>
    </div>
  )
}

export default App
