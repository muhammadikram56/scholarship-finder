import React, { useState } from 'react';
import { Card } from '../ui/Card';
import './ProfileForm.css';

const ProfileForm = ({ onSubmit }) => {
    const [formData, setFormData] = useState({
        name: '',
        email: '',
        major: '',
        gpa: '',
        degree: 'Masters',
        interests: ''
    });

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        onSubmit(formData);
    };

    return (
        <Card className="profile-form-card">
            <h2 className="form-title">Student Profile</h2>
            <form onSubmit={handleSubmit}>
                <div className="form-group">
                    <label>Full Name</label>
                    <input
                        type="text" name="name"
                        value={formData.name} onChange={handleChange}
                        placeholder="John Doe"
                        required
                    />
                </div>

                <div className="form-row">
                    <div className="form-group">
                        <label>Major</label>
                        <input
                            type="text" name="major"
                            value={formData.major} onChange={handleChange}
                            placeholder="Computer Science"
                        />
                    </div>
                    <div className="form-group">
                        <label>GPA</label>
                        <input
                            type="number" name="gpa" step="0.1"
                            value={formData.gpa} onChange={handleChange}
                            placeholder="3.8"
                        />
                    </div>
                </div>

                <div className="form-group">
                    <label>Target Degree</label>
                    <select name="degree" value={formData.degree} onChange={handleChange}>
                        <option value="Bachelors">Bachelors</option>
                        <option value="Masters">Masters</option>
                        <option value="PhD">PhD</option>
                    </select>
                </div>

                <div className="form-group">
                    <label>Research Interests</label>
                    <textarea
                        name="interests"
                        value={formData.interests} onChange={handleChange}
                        placeholder="AI, Machine Learning, Data Science..."
                        rows={3}
                    />
                </div>

                <button type="submit" className="submit-btn">Save Profile</button>
            </form>
        </Card>
    );
};

export default ProfileForm;
