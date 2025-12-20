import React from 'react';
import { Card } from '../ui/Card';
import { Badge } from '../ui/Badge';
import './AgentStatusWidget.css';

export const AgentStatusWidget = ({ status, logs, progress }) => {
    return (
        <Card className="agent-widget">
            <div className="agent-header">
                <h3>Active Agent Workflow</h3>
                <Badge variant={status === 'Completed' ? 'success' : 'processing'}>
                    {status}
                </Badge>
            </div>

            <div className="progress-bar-container">
                <div
                    className="progress-bar-fill"
                    style={{ width: `${progress}%` }}
                ></div>
            </div>

            <div className="agent-logs">
                {logs.map((log, index) => (
                    <div key={index} className="log-entry">
                        <span className="log-time">{log.time}</span>
                        <span className="log-message">{log.message}</span>
                    </div>
                ))}
            </div>
        </Card>
    );
};
