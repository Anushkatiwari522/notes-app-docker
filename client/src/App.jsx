import { useState, useEffect } from 'react'

// Relative URL: the browser talks only to NGINX, which forwards /api to the backend
const API = '/api'

export default function App() {
  const [notes, setNotes] = useState([])
  const [text, setText] = useState('')
  const [error, setError] = useState('')

  async function load() {
    try {
      const res = await fetch(API + '/notes')
      if (!res.ok) throw new Error('Server returned ' + res.status)
      setNotes(await res.json())
      setError('')
    } catch (e) {
      setError('Cannot load notes: ' + e.message)
    }
  }

  useEffect(() => { load() }, [])

  async function addNote(e) {
    e.preventDefault()
    if (!text.trim()) return
    const res = await fetch(API + '/notes', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    })
    if (res.ok) { setText(''); load() }
    else setError('Could not save the note')
  }

  async function removeNote(id) {
    await fetch(API + '/notes/' + id, { method: 'DELETE' })
    load()
  }

  return (
    <div className="container">
      <h1>Notes App</h1>
      <p className="sub">React + Flask + MySQL, running in Docker</p>

      <form onSubmit={addNote}>
        <input
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Write a note..."
          maxLength={255}
        />
        <button type="submit">Add</button>
      </form>

      {error && <p className="error">{error}</p>}

      <ul>
        {notes.map((n) => (
          <li key={n.id}>
            <span>{n.text}</span>
            <small>{n.created_at}</small>
            <button className="del" onClick={() => removeNote(n.id)}>Delete</button>
          </li>
        ))}
      </ul>
      {notes.length === 0 && !error && <p className="sub">No notes yet.</p>}
    </div>
  )
}
