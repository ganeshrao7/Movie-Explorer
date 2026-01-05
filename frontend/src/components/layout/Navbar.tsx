import { NavLink } from "react-router-dom";

export default function Navbar() {
  return (
    <header className="bg-gray-900 text-white">
      <nav
        className="max-w-7xl mx-auto px-6 py-4 flex gap-6"
        aria-label="Main navigation"
      >
        <NavLink
          to="/"
          className="font-semibold focus-visible:outline-none"
        >
          Movie Explorer
        </NavLink>

        <NavLink
          to="/favorites"
          className={({ isActive }) =>
            isActive ? "underline" : "hover:underline"
          }
        >
          Favorites
        </NavLink>
      </nav>
    </header>
  );
}
