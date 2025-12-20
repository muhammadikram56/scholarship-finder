import axios from 'axios';

const API_URL = 'http://localhost:8000/api/v1';

export const agentApi = {
    // Trigger the agent workflow
    runAgent: async (profile) => {
        // Construct query from profile
        const query = `${profile.degree} scholarships for ${profile.major} students`;

        try {
            const response = await axios.post(`${API_URL}/agent/run`, {
                profile: {
                    ...profile,
                    target_degree: profile.degree, // Mapping frontend field to backend enum
                    email: profile.email || "user@example.com" // Default if missing
                },
                query: query
            });
            return response.data;
        } catch (error) {
            console.error("API Error:", error);
            throw error;
        }
    },

    // Poll for status
    getStatus: async (runId) => {
        try {
            const response = await axios.get(`${API_URL}/agent/status/${runId}`);
            return response.data;
        } catch (error) {
            console.error("Status Error:", error);
            throw error;
        }
    }
};
