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

    const handleStartAgent = async (profile) => {
        console.log("Starting Agent for:", profile)
        setAgentState({ status: 'Initializing', progress: 5, logs: [{ time: new Date().toLocaleTimeString(), message: 'Sending request to agent...' }] })

        try {
            const runData = await agentApi.runAgent(profile);
            const runId = runData.run_id;

            // Start Polling
            const pollInterval = setInterval(async () => {
                try {
                    const statusData = await agentApi.getStatus(runId);

                    setAgentState(prev => ({
                        status: statusData.status,
                        progress: statusData.progress || prev.progress,
                        logs: statusData.logs || []
                    }));

                    if (statusData.status === 'Completed') {
                        clearInterval(pollInterval);
                        setScholarships(statusData.scholarships || []);
                    } else if (statusData.status === 'Failed') {
                        clearInterval(pollInterval);
                        alert(`Agent failed: ${statusData.error}`);
                    }
                } catch (err) {
                    console.error("Polling Error:", err);
                    clearInterval(pollInterval);
                }
            }, 2000); // Poll every 2 seconds

        } catch (error) {
            console.error("Failed to start agent:", error);
            setAgentState(prev => ({
                ...prev,
                status: 'Error',
                logs: [...prev.logs, { time: new Date().toLocaleTimeString(), message: 'Failed to start agent.' }]
            }));
        }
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
