
import { useEffect, useState } from "react";
import { projectAPI } from "../../services/api";

function Dashboard() {
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  // Fetch the user's projects
  useEffect(() => {
    const fetchProjects = async () => {
      try {
        const data = await projectAPI.getAll();
        setProjects(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchProjects();
  }, []);

  return (
    <main className="mx-auto min-h-[80vh] max-w-7xl px-6 py-10">

      <h1 className="text-2xl font-bold text-gray-900">
        Dashboard
      </h1>

      <p className="mt-2 text-gray-600">
        Manage your IoT projects.
      </p>

      {loading && (
        <p className="mt-8 text-gray-500">Loading projects...</p>
      )}

      {error && (
        <p className="mt-8 text-red-600">{error}</p>
      )}

      {!loading && !error && projects.length === 0 && (
        <p className="mt-8 text-gray-500">
          No projects found. Create your first project to get started.
        </p>
      )}

      {!loading && projects.length > 0 && (
        <div className="mt-8 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {projects.map((project) => (
            <div
              key={project.project_id}
              className="rounded-lg border border-gray-200 bg-white p-5"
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
            </div>
          ))}
        </div>
      )}

    </main>
  );
}

export default Dashboard;
