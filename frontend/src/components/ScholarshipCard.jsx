import React from 'react'
import './ScholarshipCard.css'

const ScholarshipCard = ({ scholarship }) => {
    const { title, provider, description, deadline } = scholarship;

    return (
        <div className="scholarship-card">
            <div className="card-header">
                <h3>{title}</h3>
                <span className="provider">{provider}</span>
            </div>
            <div className="card-body">
                <p>{description}</p>
            </div>
            <div className="card-footer">
                <span className="deadline">Deadline: {deadline}</span>
                <button className="apply-btn">View Details</button>
            </div>
        </div>
    )
}

export default ScholarshipCard
