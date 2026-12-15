
function Home() {
  return (
    <main className="mx-auto flex min-h-[80vh] max-w-7xl flex-col items-center justify-center px-6 text-center">

      <h1 className="text-4xl font-bold text-gray-900">
        Welcome to KL SAT IoT
      </h1>

      <p className="mt-4 max-w-xl text-gray-600">
        Monitor your IoT projects, manage sensor fields,
        and visualize real-time sensor data in one place.
      </p>

      <div className="mt-8 flex gap-4">
        <a
          href="/register"
          className="rounded-md bg-blue-600 px-6 py-3 text-white hover:bg-blue-700"
        >
          Get Started
        </a>

        <a
          href="/login"
          className="rounded-md border border-gray-300 px-6 py-3 text-gray-700 hover:bg-gray-100"
        >
          Login
        </a>
      </div>

    </main>
  );
}

export default Home;
