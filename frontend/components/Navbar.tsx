import Link from "next/link";


export default function Navbar() {
  return (
    <nav className="bg-gray-900 text-white p-4 flex gap-6">
      <Link href="/">Home</Link>
      <Link href="/execute">Execute</Link>
      <Link href="/jobs">Jobs</Link>
      <Link href="/editor">Editor</Link>
      <Link href="/results">Results</Link>
      <Link href="/dashboard">Dashboard</Link>
    </nav>
  );
}