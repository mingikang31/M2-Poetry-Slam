// In your React component
import { useEffect, useState } from 'react'

export default function App() {
  const [poems, setPoems] = useState([])

  useEffect(() => {
    fetch('http://localhost:5000/api/poems')
      .then(res => res.json())
      .then(data => setPoems(data.poems))
  }, [])

  return (
    <div>
      {poems.map(poem => <div key={poem.title}>{poem.title}</div>)}
    </div>
  )
}
