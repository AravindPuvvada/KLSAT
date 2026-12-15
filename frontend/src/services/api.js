
const API_BASE_URL = "https://klsat-backend.onrender.com/api/v1";

// Store JWT for the current browser session
export const setAccessToken = (token) => {
  sessionStorage.setItem("access_token", token);
};

// Remove JWT during logout
export const clearAccessToken = () => {
  sessionStorage.removeItem("access_token");
};

// Common API request handler
async function request(endpoint, options = {}) {
  const token = sessionStorage.getItem("access_token");

  const headers = {
    ...options.headers,
  };

  if (options.body) {
    headers["Content-Type"] = "application/json";
  }

  if (token) {
    headers["Authorization"] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  // Safely parse response
  const responseText = await response.text();

  let data = null;

  if (responseText) {
    try {
      data = JSON.parse(responseText);
    } catch {
      data = null;
    }
  }

  // Handle API errors
  if (!response.ok) {
    throw new Error(
      typeof data?.detail === "string"
        ? data.detail
        : `Request failed with status ${response.status}`
    );
  }

  return data;
}

// Authentication APIs
export const authAPI = {
  register: (userData) =>
    request("/auth/register", {
      method: "POST",
      body: JSON.stringify(userData),
    }),

  login: (credentials) =>
    request("/auth/login", {
      method: "POST",
      body: JSON.stringify(credentials),
    }),
};

// Project APIs
export const projectAPI = {
  getAll: () =>
    request("/projects/"),

  create: (projectData) =>
    request("/projects/", {
      method: "POST",
      body: JSON.stringify(projectData),
    }),

  getById: (projectId) =>
    request(`/projects/${projectId}`),

  update: (projectId, projectData) =>
    request(`/projects/${projectId}`, {
      method: "PATCH",
      body: JSON.stringify(projectData),
    }),

  delete: (projectId) =>
    request(`/projects/${projectId}`, {
      method: "DELETE",
    }),
};

// Project field APIs
export const fieldAPI = {
  getAll: (projectId) =>
    request(`/projects/${projectId}/fields`),

  create: (projectId, fieldData) =>
    request(`/projects/${projectId}/fields`, {
      method: "POST",
      body: JSON.stringify(fieldData),
    }),

  delete: (projectId, fieldId) =>
    request(`/projects/${projectId}/fields/${fieldId}`, {
      method: "DELETE",
    }),

  // Save selected fields and their editable names
  updateSettings: (projectId, selectedFields) =>
    request(`/projects/${projectId}/settings`, {
      method: "PUT",
      body: JSON.stringify({
        selected_fields: selectedFields,
      }),
    }),
};

// Project API key APIs
export const apiKeyAPI = {
  generate: (projectId) =>
    request(`/projects/${projectId}/api-key`, {
      method: "POST",
    }),

  revoke: (projectId) =>
    request(`/projects/${projectId}/api-key`, {
      method: "DELETE",
    }),
};

// Sensor reading APIs
export const readingAPI = {
  getAll: (projectId, fieldId, limit = 100, offset = 0) =>
    request(
      `/projects/${projectId}/fields/${fieldId}/readings?limit=${limit}&offset=${offset}`
    ),
};
