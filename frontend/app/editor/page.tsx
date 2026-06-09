"use client";

import Editor from "@monaco-editor/react";

export default function EditorPage() {
  return (
    <div className="max-w-7xl mx-auto">
      <h1 className="text-4xl font-bold mb-6">
        Code Editor
      </h1>

      <div className="border border-gray-700 rounded-lg overflow-hidden">
        <Editor
          height="600px"
          defaultLanguage="python"
          defaultValue={`print("Hello Shriya")

for i in range(5):
    print(i)
`}
          theme="vs-dark"
          options={{
            minimap: {
              enabled: false,
            },
            fontSize: 16,
            automaticLayout: true,
            wordWrap: "on",
          }}
        />
      </div>
    </div>
  );
}