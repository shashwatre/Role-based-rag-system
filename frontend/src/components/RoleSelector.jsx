import React, { useEffect, useState } from 'react';
import { fetchRoles } from '../services/api';

const RoleSelector = ({ selectedRole, onRoleSelect }) => {
  const [roles, setRoles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const loadRoles = async () => {
      try {
        const data = await fetchRoles();
        setRoles(data);
      } catch (err) {
        setError('Failed to load roles from server.');
      } finally {
        setLoading(false);
      }
    };
    loadRoles();
  }, []);

  if (loading) return <div className="animate-pulse text-gray-400">Loading roles...</div>;
  if (error) return <div className="text-red-400">{error}</div>;

  return (
    <div className="flex flex-col gap-3">
      <label className="text-sm font-medium text-gray-300">Select Your Role</label>
      <div className="grid grid-cols-2 gap-2">
        {roles.map((role) => (
          <button
            key={role.id}
            onClick={() => onRoleSelect(role.id)}
            className={`flex items-center gap-3 p-3 rounded-xl border transition-all ${
              selectedRole === role.id
                ? 'bg-blue-600/20 border-blue-500 text-blue-100'
                : 'bg-slate-800/50 border-slate-700 text-slate-400 hover:border-slate-500'
            }`}
          >
            <span className="text-xl">{role.icon}</span>
            <span className="text-sm font-medium">{role.label}</span>
          </button>
        ))}
      </div>
    </div>
  );
};

export default RoleSelector;
