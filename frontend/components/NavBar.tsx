import Link from "next/link";

const NavBar = () => {
  return (
    <nav className="bg-gray-900 border-b border-blue-400 min-h-[90px]">
      <div className="flex items-center justify-between p-4">
        <Link href="/" className="flex items-center gap-2">
          <span className="text-5xl font-bold leading-none text-white p-2">
            L
          </span>
          <span className="text-xl font-semibold text-gray-200">
            LinkShrink
          </span>
        </Link>
        <div className="flex items-center gap-6">
          <Link href="/about" className="text-gray-200 hover:text-white">
            About
          </Link>
          <Link
            href="/login"
            className="rounded-lg bg-gray-600 px-2 py-2 font-semibold text-white hover:bg-gray-700 opacity-90"
          >
            Login
          </Link>
        </div>
      </div>
    </nav>
  );
};

export default NavBar;
