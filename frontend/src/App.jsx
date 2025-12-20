import { useState, useEffect } from 'react'
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import ProfileForm from './components/profile/ProfileForm'
import { AgentStatusWidget } from './components/dashboard/AgentStatusWidget'
import ScholarshipCard from './components/ScholarshipCard'
import { agentApi } from './api/client'
import './App.css'

function App() {
    // Simulator State
    const [agentState, setAgentState] = useState({
        status: 'Idle',
        progress: 0,
        logs: []
    })

    // Domain State
    const [scholarships, setScholarships] = useState([])

    const handleStartAgent = (profile) => {
        console.log("Starting Agent for:", profile)
        setAgentState({ status: 'Searching', progress: 10, logs: [{ time: new Date().toLocaleTimeString(), message: 'Agent initialized' }] })

        // Simulation of Agent Workflow
        setTimeout(() => {
            setAgentState(prev => ({
                ...prev,
                progress: 30,
                logs: [...prev.logs, { time: new Date().toLocaleTimeString(), message: 'Searching DuckDuckGo for "Masters CS Scholarships"...' }]
            }))
        }, 1500)

        setTimeout(() => {
            setAgentState(prev => ({
                ...prev,
                status: 'Extracting',
                progress: 60,
                logs: [...prev.logs, { time: new Date().toLocaleTimeString(), message: 'Found 3 generated URLs. Extracting content...' }]
            }))
        }, 3000)

        setTimeout(() => {
            setAgentState(prev => ({
                ...prev,
                status: 'Completed',
                progress: 100,
                logs: [...prev.logs, { time: new Date().toLocaleTimeString(), message: 'Ranking complete. 2 Matches found.' }]
            }))

            setScholarships([
                {
                    id: '1', title: 'Future Tech Leader Grant', provider: 'Tech World',
                    description: 'For CS students demonstrating leadership.', deadline: '2025-10-15', match_score: 0.95
                },
                {
                    id: '2', title: 'Global Science Award', provider: 'Science Daily',
                    description: 'Research grant for international students.', deadline: '2025-12-01', match_score: 0.85
                }
            ])
        }, 4500)
    }

    return (
        <Router>
            <div className="app-container">
                <aside className="sidebar">
                    <div className="brand">ScholarAI</div>
                    <nav>
                        <Link to="/" className="nav-item active">Dashboard</Link>
                        <Link to="/profile" className="nav-item">Profile</Link>
                        <Link to="/settings" className="nav-item">Settings</Link>
                    </nav>
                </aside>

                <main className="main-content">
                    <header className="top-bar">
                        <h1>Dashboard</h1>
                    </header>

                    <div className="dashboard-content">
                        <Routes>
                            <Route path="/" element={
                                <>
                                    <AgentStatusWidget
                                        status={agentState.status}
                                        progress={agentState.progress}
                                        logs={agentState.logs}
                                    />

                                    {scholarships.length > 0 && (
                                        <div className="results-section">
                                            <h2>Matches Found</h2>
                                            <div className="scholarship-grid">
                                                {scholarships.map(s => (
                                                    <ScholarshipCard key={s.id} scholarship={s} />
                                                ))}
                                            </div>
                                        </div>
                                    )}

                                    {scholarships.length === 0 && agentState.status === 'Idle' && (
                                        <div className="empty-state">
                                            <p>Go to Profile to start a search.</p>
                                        </div>
                                    )}
                                </>
                            } />

                            <Route path="/profile" element={
                                <ProfileForm onSubmit={handleStartAgent} />
                            } />
                        </Routes>
                    </div>
                </main>
            </div>
        </Router>
    )
}

export default App
