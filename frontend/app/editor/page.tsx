export default function EditorPage() {
  return (
    <div>
      <h1 className="text-4xl font-bold mb-6">
        Code Editor
      </h1>

      <textarea
        className="
          w-full
          h-96
          border
          border-gray-600
          rounded-lg
          p-4
          bg-black
          text-white
        "
        placeholder="Write code here..."
      />
    </div>
  );
}