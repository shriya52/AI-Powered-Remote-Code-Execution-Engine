"use client";

import { useState } from "react";
import Editor from "@monaco-editor/react";

export default function EditorPage() {
  const [code, setCode] = useState(
`print("Hello Shriya")

for i in range(5):
    print(i)
`
  );

  const [output, setOutput] = useState("");

  async function runCode() {
    try {
      const response = await fetch(
        "http://localhost:8000/execute",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            code,
            stdin: "",
          }),
        }
      );

      const data = await response.json();

      setOutput(
        data.stdout ||
        data.stderr ||
        "No Output"
      );

    } catch (error) {

      setOutput(
        "Failed to connect to backend"
      );
    }
  }

  return (
    <div className="max-w-7xl mx-auto">

      <h1 className="text-4xl font-bold mb-6">
        Code Editor
      </h1>

      <button
        onClick={runCode}
        className="
          bg-blue-600
          px-4
          py-2
          rounded
          mb-4
        "
      >
        Run Code
      </button>

      <div className="border border-gray-700 rounded-lg overflow-hidden">

        <Editor
          height="500px"
          language="python"
          theme="vs-dark"
          value={code}
          onChange={(value) =>
            setCode(value || "")
          }
        />

      </div>

      <div
        className="
          mt-6
          bg-gray-900
          p-4
          rounded-lg
        "
      >

        <h2 className="font-bold mb-2">
          Output
        </h2>

        <pre>{output}</pre>

      </div>

    </div>
  );
}