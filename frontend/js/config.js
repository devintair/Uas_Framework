// API Configuration
// Update this URL to match your backend API server
const API_CONFIG = {
  BASE_URL: 'http://localhost:8000/api',
  TIMEOUT: 30000, // 30 seconds

  // CORS settings - ensure your backend allows requests from this origin
  CORS_ENABLED: true
};

// Export for use in other modules
if (typeof module !== 'undefined' && module.exports) {
  module.exports = API_CONFIG;
}
