import { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import ScholarshipCard from './components/ScholarshipCard'
import './App.css'

function App() {
    const [scholarships, setScholarships] = useState([])
    const [loading, setLoading] = useState(false)

    // Mock fetch for now
    useEffect(() => {
        setLoading(true)
        // Simulate API call
        setTimeout(() => {
            setScholarships([
                {
                    id: '1',
                    title: 'Global Excellence Scholarship',
                    provider: 'University of Example',
                    description: 'Full tuition coverage for international students with high GPA.',
                    deadline: '2025-12-31'
                },
                {
                    id: '2',
                    title: 'AI Future Grant',
                    provider: 'Tech Foundation',
                    description: 'Funding for PhD students in Artificial Intelligence.',
                    deadline: '2025-11-15'
                }
            ])
            setLoading(false)
        }, 1000)
    }, [])

    return (
        <Router>
            <div className="app-container">
                <header className="app-header">
                    <h1>Scholarship Agent</h1>
                    <nav>
                        <a href="/">Home</a>
                        <a href="/profile">Profile</a>
                    </nav>
                </header>

                <main className="main-content">
                    <Routes>
                        <Route path="/" element={
                            <div className="dashboard">
                                <h2>Available Scholarships</h2>
                                {loading ? <p>Loading...</p> : (
                                    <div className="scholarship-grid">
                                        {scholarships.map(s => (
                                            <ScholarshipCard key={s.id} scholarship={s} />
                                        ))}
                                    </div>
                                )}
                            </div>
                        } />
                        <Route path="/profile" element={<div>Profile Page Placeholder</div>} />
                    </Routes>
                </main>
            </div>
        </Router>
    )
}

export default App
