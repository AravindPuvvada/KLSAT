
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { projectAPI } from "../../services/api";

function Dashboard() {
  const navigate = useNavigate();

  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const [showCreateForm, setShowCreateForm] = useState(false);
  const [projectName, setProjectName] = useState("");
  const [creating, setCreating] = useState(false);

  // Fetch user's projects
  const fetchProjects = async () => {
    try {
      setError("");
      const data = await projectAPI.getAll();
      setProjects(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProjects();
  }, []);

  // Create a new project
  const handleCreateProject = async (e) => {
    e.preventDefault();

    if (!projectName.trim()) {
      setError("Please enter a project name.");
      return;
    }

    try {
      setCreating(true);
      setError("");

      const newProject = await projectAPI.create({
        project_name: projectName.trim(),
      });

      setProjects((prev) => [...prev, newProject]);

      setProjectName("");
      setShowCreateForm(false);

    } catch (err) {
      setError(err.message);
    } finally {
      setCreating(false);
    }
  };

  // Open individual project
  const handleOpenProject = (projectId) => {
    navigate(`/projects/${projectId}`);
  };

  return (
    <main className="mx-auto min-h-[80vh] max-w-7xl px-6 py-10">

      {/* Dashboard Header */}
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">

        <div>
          <h1 className="text-2xl font-bold text-gray-900">
            Dashboard
          </h1>

          <p className="mt-2 text-gray-600">
            Manage your IoT projects.
          </p>
        </div>

        <button
          onClick={() => {
            setError("");
            setShowCreateForm(true);
          }}
          className="rounded-lg bg-blue-600 px-5 py-2.5 font-medium text-white hover:bg-blue-700"
        >
          + New Project
        </button>

      </div>

      {/* Error Message */}
      {error && (
        <div className="mt-6 rounded-lg bg-red-50 p-3 text-red-600">
          {error}
        </div>
      )}

      {/* Create Project Form */}
      {showCreateForm && (
        <div className="mt-8 max-w-md rounded-lg border border-gray-200 bg-white p-6 shadow-sm">

          <h2 className="text-lg font-semibold text-gray-900">
            Create New Project
          </h2>

          <form onSubmit={handleCreateProject}>

            <label className="mt-5 block text-sm font-medium text-gray-700">
              Project Name
            </label>

            <input
              type="text"
              value={projectName}
              onChange={(e) => setProjectName(e.target.value)}
              placeholder="Enter project name"
              maxLength={100}
              required
              className="mt-2 w-full rounded-lg border border-gray-300 px-4 py-2.5 outline-none focus:border-blue-500"
            />

            <div className="mt-5 flex gap-3">

              <button
                type="submit"
                disabled={creating}
                className="rounded-lg bg-blue-600 px-5 py-2 text-white hover:bg-blue-700 disabled:opacity-50"
              >
                {creating ? "Creating..." : "Create Project"}
              </button>

              <button
                type="button"
                onClick={() => {
                  setShowCreateForm(false);
                  setProjectName("");
                  setError("");
                }}
                className="rounded-lg border border-gray-300 px-5 py-2 text-gray-700 hover:bg-gray-50"
              >
                Cancel
              </button>

            </div>
          </form>
        </div>
      )}

      {/* Loading */}
      {loading && (
        <p className="mt-8 text-gray-500">
          Loading projects...
        </p>
      )}

      {/* Empty State */}
      {!loading && projects.length === 0 && (
        <p className="mt-8 text-gray-500">
          No projects found. Create your first project to get started.
        </p>
      )}

      {/* Project List */}
      {!loading && projects.length > 0 && (
        <div className="mt-8 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">

          {projects.map((project) => (
            <button
              key={project.project_id}
              type="button"
              onClick={() => handleOpenProject(project.project_id)}
              className="rounded-lg border border-gray-200 bg-white p-5 text-left transition hover:border-blue-500 hover:shadow-md"
            >
              <h2 className="text-lg font-semibold text-gray-900">
                {project.project_name}
              </h2>

              <p className="mt-2 text-sm text-gray-500">
                Project ID: {project.project_id}
              </p>

              <p className="mt-1 text-sm text-gray-500">
                Created:{" "}
                {new Date(project.created_at).toLocaleDateString()}
              </p>

              <p className="mt-4 text-sm font-medium text-blue-600">
                Open Project →
              </p>
            </button>
          ))}

        </div>
      )}

    </main>
  );
}

export default Dashboard;
