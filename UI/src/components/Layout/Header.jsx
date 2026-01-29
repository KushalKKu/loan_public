export default function Header({ user }) {
  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.href = '/login';
  };

  return (
    <div
      style={{ backgroundColor: 'var(--westpac-red)' }}
      className="text-white p-4 font-semibold flex items-center gap-3"
    >
      {/* Logo */}
      <div className="bg-white p-1 rounded">
        <div className="w-8 h-8 flex items-center justify-center text-red-600 font-bold">
          WB
        </div>
      </div>

      {/* Title */}
      <div className="flex-1 text-center text-lg">
        <span>Westpac Loan Assistant</span>
      </div>

      {/* User + Logout */}
      <div className="flex items-center gap-3 text-sm">
        <span>{user?.username}</span>
        <button
          onClick={logout}
          className="hover:opacity-80 transition"
          title="Logout"
        >
          <svg
            width="20"
            height="20"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
          >
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" />
            <polyline points="16 17 21 12 16 7" />
            <line x1="21" y1="12" x2="9" y2="12" />
          </svg>
        </button>
      </div>
    </div>
  );
}