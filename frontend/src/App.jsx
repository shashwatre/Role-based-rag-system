import React, { useState } from 'react';
import RoleSelector from './components/RoleSelector';
import UploadPanel from './components/UploadPanel';
import ChatInterface from './components/ChatInterface';

function App() {
  const [selectedRole, setSelectedRole] = useState(null);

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
          
          <div className="flex items-center gap-3 px-4 py-2 bg-slate-800/50 rounded-full border border-slate-700">
            <span className="text-xs font-bold text-slate-500 uppercase">Current Session</span>
            <span className="text-xs font-bold text-blue-400">{selectedRole ? selectedRole.replace('_', ' ').toUpperCase() : 'NO ROLE SELECTED'}</span>
          </div>
        </header>

        <main className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          
          {/* Sidebar Area */}
          <aside className="lg:col-span-4 space-y-8">
            <section>
              <h2 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">1. Identity</h2>
              <RoleSelector 
                selectedRole={selectedRole} 
                onRoleSelect={setSelectedRole} 
              />
            </section>

            <section>
              <h2 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">2. Manage Knowledge</h2>
              <UploadPanel selectedRole={selectedRole} />
            </section>
          </aside>

          {/* Main Content Area */}
          <div className="lg:col-span-8 space-y-8">
            <section>
              <h2 className="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">3. Semantic Inquiry</h2>
              <ChatInterface selectedRole={selectedRole} />
            </section>
          </div>

        </main>

        {/* Footer */}
        <footer className="pt-10 border-t border-slate-900 flex justify-between items-center text-slate-600">
          <p className="text-xs font-medium">&copy; 2024 AI Internal Knowledge Assistant MVP</p>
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
