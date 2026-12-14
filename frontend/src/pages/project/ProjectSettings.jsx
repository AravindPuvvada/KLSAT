
import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { fieldAPI, apiKeyAPI } from "../../services/api";

const DEFAULT_FIELDS = Array.from(
  { length: 10 },
  (_, index) => `field${index + 1}`
);

function ProjectSettings() {
  const { projectId } = useParams();
  const navigate = useNavigate();

  const [fields, setFields] = useState([]);
  const [apiKey, setApiKey] = useState("");
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [generating, setGenerating] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  useEffect(() => {
    const fetchFields = async () => {
      try {
        const data = await fieldAPI.getAll(projectId);
        setFields(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    fetchFields();
  }, [projectId]);

  const updateFieldName = (index, name) => {
    setFields((previous) =>
      previous.map((field, i) =>
        i === index ? { ...field, field_name: name } : field
      )
    );
    setError("");
    setSuccess("");
  };

  const addField = () => {
    if (fields.length >= 10) {
      setError("Maximum 10 fields are allowed.");
      return;
    }

    const usedNames = new Set(
      fields.map((field) => field.field_name.toLowerCase())
    );

    const defaultName = DEFAULT_FIELDS.find(
      (name) => !usedNames.has(name.toLowerCase())
    );

    if (!defaultName) {
      setError("No default field names are available.");
      return;
    }

    setFields((previous) => [
      ...previous,
      {
        field_id: null,
        project_id: Number(projectId),
        field_name: defaultName,
      },
    ]);

    setError("");
    setSuccess("");
  };

  const removeField = (index) => {
    setFields((previous) =>
      previous.filter((_, i) => i !== index)
    );
    setError("");
    setSuccess("");
  };

  const saveFields = async () => {
    try {
      setSaving(true);
      setError("");
      setSuccess("");

      const names = fields.map((field) =>
        field.field_name.trim().toLowerCase()
      );

      if (fields.some((field) => !field.field_name.trim())) {
        throw new Error("Field names cannot be empty.");
      }

      if (new Set(names).size !== names.length) {
        throw new Error("Duplicate field names are not allowed.");
      }

      const payload = fields.map((field) => ({
        field_id: field.field_id,
        field_name: field.field_name.trim(),
      }));

      const updatedFields = await fieldAPI.updateSettings(
        projectId,
        payload
      );

      setFields(updatedFields);
      setSuccess("Fields saved successfully.");
    } catch (err) {
      setError(err.message);
    } finally {
      setSaving(false);
    }
  };

  const generateAPIKey = async () => {
    if (fields.length === 0) {
      setError("Add at least one field before generating an API key.");
      return;
    }

    try {
      setGenerating(true);
      setError("");
      setSuccess("");
      setApiKey("");

      const names = fields.map((field) =>
        field.field_name.trim().toLowerCase()
      );

      if (fields.some((field) => !field.field_name.trim())) {
        throw new Error("Field names cannot be empty.");
      }

      if (new Set(names).size !== names.length) {
        throw new Error("Duplicate field names are not allowed.");
      }

      const payload = fields.map((field) => ({
        field_id: field.field_id,
        field_name: field.field_name.trim(),
      }));

      const updatedFields = await fieldAPI.updateSettings(
        projectId,
        payload
      );

      setFields(updatedFields);

      const response = await apiKeyAPI.generate(projectId);

      if (!response?.api_key) {
        throw new Error("API key was not returned by the server.");
      }

      setApiKey(response.api_key);
      setSuccess("API key generated successfully.");
    } catch (err) {
      setError(err.message);
    } finally {
      setGenerating(false);
    }
  };

  if (loading) {
    return (
      <main className="mx-auto max-w-7xl px-6 py-10">
        Loading project settings...
      </main>
    );
  }

  return (
    <main className="mx-auto min-h-[80vh] max-w-7xl px-6 py-10">
      <button
        onClick={() => navigate(`/projects/${projectId}`)}
        className="mb-4 text-sm text-blue-600 hover:underline"
      >
        ← Back to Project
      </button>

      <h1 className="text-2xl font-bold text-gray-900">
        Project Settings
      </h1>

      <p className="mt-2 text-gray-600">
        Project ID: {projectId}
      </p>

      {error && (
        <p className="mt-5 rounded-lg bg-red-50 p-4 text-red-600">
          {error}
        </p>
      )}

      {success && (
        <p className="mt-5 rounded-lg bg-green-50 p-4 text-green-700">
          {success}
        </p>
      )}

      <section className="mt-8 max-w-xl rounded-lg border border-gray-200 bg-white p-6">
        <h2 className="text-lg font-semibold">
          Project Fields
        </h2>

        <p className="mt-2 text-sm text-gray-500">
          Add up to 10 fields and edit their names.
        </p>

        <div className="mt-6 space-y-4">
          {fields.map((field, index) => (
            <div
              key={field.field_id ?? `new-${index}`}
              className="flex items-center gap-3"
            >
              <input
                type="checkbox"
                checked
                onChange={() => removeField(index)}
                className="h-4 w-4 accent-blue-600"
                aria-label={`Remove ${field.field_name}`}
              />

              <input
                type="text"
                value={field.field_name}
                onChange={(e) =>
                  updateFieldName(index, e.target.value)
                }
                maxLength={100}
                placeholder="Enter field name"
                className="min-w-0 flex-1 rounded-lg border border-gray-300 px-3 py-2"
              />

              <button
                type="button"
                onClick={() => removeField(index)}
                className="text-sm text-red-600 hover:underline"
              >
                Remove
              </button>
            </div>
          ))}
        </div>

        <p className="mt-4 text-sm text-gray-500">
          {fields.length}/10 fields selected
        </p>

        <button
          onClick={addField}
          disabled={fields.length >= 10 || saving || generating}
          className="mt-5 rounded-lg border border-blue-600 px-4 py-2 text-blue-600 disabled:opacity-50"
        >
          + Add Field
        </button>

        <button
          onClick={saveFields}
          disabled={saving || generating}
          className="ml-3 mt-5 rounded-lg bg-gray-800 px-5 py-2 text-white disabled:opacity-50"
        >
          {saving ? "Saving..." : "Save Fields"}
        </button>
      </section>

      <section className="mt-8 max-w-xl rounded-lg border border-gray-200 bg-white p-6">
        <h2 className="text-lg font-semibold">
          Project API Key
        </h2>

        <p className="mt-2 text-sm text-gray-500">
          Generate a unique key for your ESP32 device.
        </p>

        <button
          onClick={generateAPIKey}
          disabled={generating || saving}
          className="mt-5 rounded-lg bg-blue-600 px-5 py-2.5 text-white disabled:opacity-50"
        >
          {generating ? "Generating..." : "Generate API Key"}
        </button>

        {apiKey && (
          <div className="mt-5">
            <label className="text-sm font-medium">
              Generated API Key
            </label>

            <div className="mt-2 flex gap-2">
              <input
                value={apiKey}
                readOnly
                className="min-w-0 flex-1 rounded-lg border border-gray-300 bg-gray-50 px-3 py-2 text-sm"
              />

              <button
                onClick={() => {
                  navigator.clipboard.writeText(apiKey);
                  setSuccess("API key copied.");
                }}
                className="rounded-lg bg-gray-800 px-4 py-2 text-white"
              >
                Copy
              </button>
            </div>

            <p className="mt-3 text-sm text-red-600">
              Save this key securely. It will not be shown again.
            </p>
          </div>
        )}
      </section>
    </main>
  );
}

export default ProjectSettings;
