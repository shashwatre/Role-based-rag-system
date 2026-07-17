import React, { useState, useEffect } from 'react';
import { fetchCurrentUser } from './services/api';
import Login from './components/Login';
import Register from './components/Register';
import UploadPanel from './components/UploadPanel';
import ChatInterface from './components/ChatInterface';

const roleEmojis = {
  backend_dev: "⚙️",
  frontend_dev: "🎨",
  qa: "🧪",
  sales: "💼",
  hr: "👥",
  manager: "📊"
};

function App() {
  const [token, setToken] = useState(localStorage.getItem('token'));
  const [user, setUser] = useState(null);
  const [view, setView] = useState('login'); // 'login' | 'register'
  const [loading, setLoading] = useState(!!token);

  useEffect(() => {
    const loadUser = async () => {
      if (!token) {
        setUser(null);
        setLoading(false);
        return;
      }

      try {
        setLoading(true);
        const data = await fetchCurrentUser();
        setUser(data);
      } catch (err) {
        console.error('Session validation failed:', err);
        // Clean stale token
        localStorage.removeItem('token');
        setToken(null);
        setUser(null);
        setView('login');
      } finally {
        setLoading(false);
      }
    };
    loadUser();
  }, [token]);

  const handleLogout = () => {
    localStorage.removeItem('token');
    setToken(null);
    setUser(null);
    setView('login');
  };

  // Render loading state for session fetch
  if (loading) {
    return (
      <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col items-center justify-center font-sans">
        <div className="space-y-4 text-center">
          <svg className="animate-spin h-10 w-10 text-blue-500 mx-auto" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
          </svg>
          <p className="text-sm font-semibold text-slate-400">Securing your connection...</p>
        </div>
      </div>
    );
  }

  // Render Login or Register flow if not logged in
  if (!token || !user) {
    return (
      <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col items-center justify-center p-6 md:p-10 font-sans relative overflow-hidden">
        {/* Background ambient glowing gradients */}
        <div className="absolute top-1/4 left-1/4 -translate-x-1/2 -translate-y-1/2 w-[500px] h-[500px] bg-blue-600/10 rounded-full blur-3xl pointer-events-none"></div>
        <div className="absolute bottom-1/4 right-1/4 translate-x-1/2 translate-y-1/2 w-[500px] h-[500px] bg-indigo-600/10 rounded-full blur-3xl pointer-events-none"></div>
        
        <div className="mb-8 text-center space-y-2 relative">
          <h1 className="text-4xl font-extrabold bg-gradient-to-r from-blue-400 to-indigo-500 bg-clip-text text-transparent">
            AI Knowledge Assistant
          </h1>
          <p className="text-slate-500 text-sm font-medium">Role-Based Internal Intelligence System</p>
        </div>

        <div className="relative">
          {view === 'login' ? (
            <Login 
              onLoginSuccess={(tok) => setToken(tok)} 
              onNavigateToRegister={() => setView('register')} 
            />
          ) : (
            <Register 
              onRegisterSuccess={() => setView('login')} 
              onNavigateToLogin={() => setView('login')} 
            />
          )}
        </div>
      </div>
    );
  }

  // Render Main Protected Dashboard
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 p-6 md:p-10 font-sans">
      <div className="max-w-7xl mx-auto space-y-8">
        
        {/* Header */}
        <header className="flex flex-col md:flex-row md:items-center justify-between gap-6 pb-8 border-b border-slate-800">
          <div>
            <h1 className="text-4xl font-extrabold bg-gradient-to-r from-blue-400 to-indigo-500 bg-clip-text text-transparent">
              AI Knowledge Assistant
            </h1>
            <p className="text-slate-400 mt-2 font-medium">Role-Based Internal Intelligence System</p>
          </div>
          
          <div className="flex items-center gap-4 flex-wrap md:flex-nowrap">
            {/* Authenticated user profile badge */}
            <div className="flex items-center gap-3 px-4 py-2.5 bg-slate-900/60 border border-slate-800 rounded-2xl shadow-lg">
              <div className="w-9 h-9 rounded-xl bg-indigo-600/20 border border-indigo-500/30 flex items-center justify-center text-lg">
                {roleEmojis[user.role] || "👤"}
              </div>
              <div className="text-left">
                <p className="text-xs font-bold text-white leading-none">{user.name}</p>
                <p className="text-[9px] text-slate-400 font-semibold mt-1 leading-none">{user.email}</p>
              </div>
              <span className="ml-2 px-2.5 py-1 bg-blue-600/15 border border-blue-500/35 text-[9px] font-extrabold uppercase rounded-full text-blue-400 tracking-wider">
                {user.role.replace('_', ' ')}
              </span>
            </div>

            {/* Logout Action */}
            <button 
              onClick={handleLogout}
              className="px-4 py-3 bg-slate-900/40 hover:bg-slate-800/80 text-slate-300 hover:text-white rounded-xl border border-slate-800 hover:border-slate-700 text-xs font-bold transition-all hover:shadow-lg flex items-center gap-2 active:scale-95 cursor-pointer"
            >
              🚪 Logout
            </button>
          </div>
        </header>

        <main className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          
          {/* Sidebar Area */}
          <aside className="lg:col-span-4 space-y-8">
            <section className="bg-slate-900/40 p-5 rounded-2xl border border-slate-850 shadow-md">
              <h3 className="text-xs font-bold text-slate-500 uppercase tracking-widest mb-3">Identity Authorization Context</h3>
              <p className="text-slate-400 text-xs leading-relaxed">
                All document uploads and semantic inquiries are securely handled under your verified role <strong>{user.role.replace('_', ' ').toUpperCase()}</strong>. Information retrieval restricts cross-contamination of access.
              </p>
            </section>

            <section>
              <h2 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">1. Manage Knowledge</h2>
              <UploadPanel />
            </section>
          </aside>

          {/* Main Content Area */}
          <div className="lg:col-span-8 space-y-8">
            <section>
              <h2 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">2. Semantic Inquiry</h2>
              <ChatInterface />
            </section>
          </div>

        </main>

        {/* Footer */}
        <footer className="pt-10 border-t border-slate-900 flex justify-between items-center text-slate-600">
          <p className="text-xs font-medium">&copy; 2024 AI Internal Knowledge Assistant</p>
          <div className="flex gap-4">
            <div className="flex items-center gap-1.5">
              <div className="w-1.5 h-1.5 bg-blue-500 rounded-full"></div>
              <span className="text-[10px] uppercase font-bold tracking-tighter">FastAPI Backend</span>
            </div>
            <div className="flex items-center gap-1.5">
              <div className="w-1.5 h-1.5 bg-indigo-500 rounded-full"></div>
              <span className="text-[10px] uppercase font-bold tracking-tighter">FAISS Vector Engine</span>
            </div>
          </div>
        </footer>

      </div>
    </div>
  );
}

export default App;
