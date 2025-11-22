import { useState, useEffect } from 'react'
import './App.css'
import InteractivePoem from './interactive_poem'

function App() {
  const [healthStatus, setHealthStatus] = useState(null)

  useEffect(() => {
    fetch('http://localhost:5001/api/health')
      .then(res => res.json())
      .then(data => setHealthStatus(data.status))
      .catch(err => console.error('Error:', err))
  }, [])

  return (
    <div className="App">
      <InteractivePoem />
      <div>
        API Status: {healthStatus || 'Checking...'}
      </div>
    </div>
  )
}

export default App