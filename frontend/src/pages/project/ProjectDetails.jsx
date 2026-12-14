
import { useCallback, useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import {
  projectAPI,
  fieldAPI,
  readingAPI,
} from "../../services/api";

function ProjectDetails() {
  const { projectId } = useParams();
  const navigate = useNavigate();

  const [project, setProject] = useState(null);
  const [fields, setFields] = useState([]);
  const [readings, setReadings] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const fetchProjectDetails = useCallback(async () => {
    try {
      setError("");

      const [projectData, fieldData] = await Promise.all([
        projectAPI.getById(projectId),
        fieldAPI.getAll(projectId),
      ]);

      setProject(projectData);
      setFields(fieldData);

      const readingResults = await Promise.all(
        fieldData.map(async (field) => {
          const data = await readingAPI.getAll(
            projectId,
            field.field_id,
            1,
            0
          );

          return {
            fieldId: field.field_id,
            reading: data.length > 0 ? data[0] : null,
          };
        })
      );

      const latestReadings = {};

      readingResults.forEach(({ fieldId, reading }) => {
        latestReadings[fieldId] = reading;
      });

      setReadings(latestReadings);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, [projectId]);

  useEffect(() => {
    fetchProjectDetails();

    const interval = setInterval(() => {
      fetchProjectDetails();
    }, 5000);

    return () => clearInterval(interval);
  }, [fetchProjectDetails]);

  if (loading) {
    return (
      <main className="mx-auto max-w-7xl px-6 py-10">
        Loading project...
      </main>
    );
  }

  if (error && !project) {
    return (
      <main className="mx-auto max-w-7xl px-6 py-10">
        <p className="text-red-600">{error}</p>

        <button
          onClick={() => navigate("/dashboard")}
          className="mt-4 text-blue-600"
        >
          Back to Dashboard
        </button>
      </main>
    );
  }

  if (!project) return null;

  return (
    <main className="mx-auto min-h-[80vh] max-w-7xl px-6 py-10">

      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">
            {project.project_name}
          </h1>

          <p className="mt-2 text-gray-500">
            Project ID: {project.project_id}
          </p>
        </div>

        <button
          onClick={() => navigate(`/projects/${projectId}/settings`)}
          className="rounded-lg bg-blue-600 px-5 py-2.5 text-white hover:bg-blue-700"
        >
          Settings
        </button>
      </div>

      {error && (
        <p className="mt-5 text-red-600">
          Some readings could not be refreshed: {error}
        </p>
      )}

      <section className="mt-10">
        <h2 className="text-xl font-semibold text-gray-900">
          Project Fields
        </h2>

        {fields.length === 0 ? (
          <p className="mt-4 text-gray-500">
            No fields selected. Go to Settings to add fields.
          </p>
        ) : (
          <div className="mt-5 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {fields.map((field) => {
              const reading = readings[field.field_id];

              return (
                <div
                  key={field.field_id}
                  className="rounded-lg border border-gray-200 bg-white p-5"
                >
                  <h3 className="font-semibold text-gray-900">
                    {field.field_name}
                  </h3>

                  <p className="mt-4 text-sm text-gray-500">
                    Latest Value
                  </p>

                  <p className="mt-1 text-3xl font-bold text-blue-600">
                    {reading
                      ? reading.field_value
                      : "--"}
                  </p>

                  <p className="mt-3 text-xs text-gray-500">
                    {reading
                      ? `Last updated: ${new Date(
                          reading.recorded_at
                        ).toLocaleString()}`
                      : "Waiting for sensor data..."}
                  </p>

                  <p className="mt-2 text-xs text-gray-400">
                    Field ID: {field.field_id}
                  </p>
                </div>
              );
            })}
          </div>
        )}
      </section>

    </main>
  );
}

export default ProjectDetails;
