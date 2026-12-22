import { useState } from "react";
import { Link, NavLink, Outlet } from "react-router-dom";

const navLinkClass = ({ isActive }) =>
  `rounded-full px-4 py-2 text-sm transition ${isActive ? "bg-[#F5F7FA] text-[#151922]" : "text-[#9CA3AF] hover:bg-[#9CA3AF] hover:text-[#F5F7FA]"}`;

export function AppShell() {
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  const closeMobileMenu = () => setIsMobileMenuOpen(false);

  return (
    <div className="min-h-screen text-[#F5F7FA]">
      <header className="sticky top-0 z-30 border-b border-[#2A303C] bg-[#151922] backdrop-blur-xl">
        <div className="flex items-center justify-between px-4 py-4 sm:px-6 lg:px-8">
          <Link to="/" className="flex items-center gap-3">
            <div className="logo">PTV</div>
            <div>
              <div className="text-lg font-bold tracking-wide">PhinuxTV</div>
              <div className="text-xs uppercase tracking-[0.3em] text-[#9CA3AF]">
                Stream & replay
              </div>
            </div>
          </Link>

          <nav className="hidden items-center gap-2 md:flex">
            <NavLink to="/" className={navLinkClass} end>
              Discover
            </NavLink>
            <NavLink to="/movies" className={navLinkClass}>
              Movies
            </NavLink>
            <NavLink to="/tv-series" className={navLinkClass}>
              TV Series
            </NavLink>
            <NavLink to="/#sports" className={navLinkClass}>
              Sports
            </NavLink>
          </nav>

          <div className="relative md:hidden">
            <button
              type="button"
              onClick={() => setIsMobileMenuOpen((open) => !open)}
              className="rounded-full border border-[#2A303C] bg-[#1F2430] px-4 py-2 text-sm text-[#F5F7FA] transition hover:bg-[#151922]"
              aria-haspopup="menu"
              aria-expanded={isMobileMenuOpen}
            >
              Menu
            </button>
            {isMobileMenuOpen && (
              <div className="absolute right-0 mt-3 w-52 overflow-hidden rounded-2xl border border-[#2A303C] bg-[#151922] shadow-2xl shadow-black/40">
                <div className="border-b border-[#2A303C] px-4 py-3 text-xs uppercase tracking-[0.25em] text-[#9CA3AF]">
                  Navigate
                </div>
                <div className="p-2">
                  <NavLink
                    to="/"
                    end
                    onClick={closeMobileMenu}
                    className={({ isActive }) =>
                      `block rounded-xl px-3 py-2 text-sm transition ${isActive ? "bg-[#F5F7FA] text-[#151922]" : "text-[#9CA3AF] hover:bg-[#151922] hover:text-[#F5F7FA]"}`
                    }
                  >
                    Discover
                  </NavLink>
                  <NavLink
                    to="/movies"
                    onClick={closeMobileMenu}
                    className={({ isActive }) =>
                      `block rounded-xl px-3 py-2 text-sm transition ${isActive ? "bg-white text-ink-950" : "text-white/75 hover:bg-white/10 hover:text-white"}`
                    }
                  >
                    Movies
                  </NavLink>
                  <NavLink
                    to="/tv-series"
                    onClick={closeMobileMenu}
                    className={({ isActive }) =>
                      `block rounded-xl px-3 py-2 text-sm transition ${isActive ? "bg-white text-ink-950" : "text-white/75 hover:bg-white/10 hover:text-white"}`
                    }
                  >
                    TV Series
                  </NavLink>
                  <NavLink
                    to="/#sports"
                    onClick={closeMobileMenu}
                    className={({ isActive }) =>
                      `block rounded-xl px-3 py-2 text-sm transition ${isActive ? "bg-white text-ink-950" : "text-white/75 hover:bg-white/10 hover:text-white"}`
                    }
                  >
                    Sports
                  </NavLink>
                </div>
              </div>
            )}
          </div>
        </div>
      </header>
      <main>
        <Outlet />
      </main>
      <footer className="border-t border-white/10 bg-ink-950/80 backdrop-blur-xl">
        <p className="mt-2 text-center text-xl text-[#ff6b00]">
          This web app uses TMDB and the TMDB APIs but is not endorsed,
          certified, or otherwise approved by TMDB.
        </p>
        <div className="container mx-auto px-4 py-6">
          <p className="text-center text-sm">
            &copy; {new Date().getFullYear()} PhinuxTV. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  );
}
