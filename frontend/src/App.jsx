import React, { useState } from 'react'

export default function App() {
  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const onSubmit = async (e) => {
    e.preventDefault()
    if (!file) return
    setLoading(true)
    setError(null)
    const fd = new FormData()
    fd.append('file', file)
    try {
      const res = await fetch('http://localhost:8000/extract/file', { method: 'POST', body: fd })
      if (!res.ok) {
        throw new Error(`Request failed with status ${res.status}`)
      }
      const json = await res.json()
      setResult(json)
    } catch (err) {
      setError(err.message)
      setResult(null)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ padding: 20, fontFamily: 'sans-serif', maxWidth: 600 }}>
      <h2>UAE Doc Intel Agent — Upload</h2>
      <form onSubmit={onSubmit}>
        <input type="file" accept=".pdf,image/*" onChange={(e) => setFile(e.target.files[0])} />
        <button type="submit" style={{ marginLeft: 12 }}>Upload &amp; Extract</button>
      </form>
      {loading && <p>Processing...</p>}
      {error && <p style={{ color: 'red' }}>{error}</p>}
      {result && (
        <pre style={{ whiteSpace: 'pre-wrap', background: '#f4f4f4', padding: 12, marginTop: 16 }}>
          {JSON.stringify(result, null, 2)}
        </pre>
      )}
    </div>
  )
}

