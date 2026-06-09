export default function DashboardPage() {
  return (
    <div>
      <h1 className="text-4xl font-bold mb-6">
        Dashboard
      </h1>

      <div
        className="
          grid
          md:grid-cols-3
          gap-4
        "
      >
        <div className="bg-gray-800 p-6 rounded-lg">
          Total Jobs
        </div>

        <div className="bg-gray-800 p-6 rounded-lg">
          Success Rate
        </div>

        <div className="bg-gray-800 p-6 rounded-lg">
          Executions
        </div>
      </div>
    </div>
  );
}