import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth-new';
import { FiMenu, FiX, FiLogOut } from 'react-icons/fi';

const Navbar = () => {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const [isOpen, setIsOpen] = React.useState(false);

  const handleLogout = async () => {
    await logout();
    navigate('/login');
  };

  const roleLinks = {
    ADMIN: [
      { label: 'Hospitals', href: '/hospitals' },
      { label: 'Doctors', href: '/doctors' },
      { label: 'Patients', href: '/patients' },
    ],
    HOSPITAL: [
      { label: 'Doctors', href: '/doctors' },
      { label: 'Appointments', href: '/appointments' },
    ],
    DOCTOR: [
      { label: 'Appointments', href: '/doctor-appointments' },
      { label: 'Patients', href: '/doctor-patients' },
    ],
    PATIENT: [
      { label: 'Find Doctor', href: '/find-doctor' },
      { label: 'Appointments', href: '/my-appointments' },
      { label: 'Medical Records', href: '/medical-records' },
    ],
  };

  const links = user ? roleLinks[user.role] || [] : [];

  return (
    <nav className="bg-blue-600 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-4">
        <div className="flex justify-between items-center h-16">
          <Link to={user ? '/dashboard' : '/'} className="text-2xl font-bold">
            🏥 HealthHub
          </Link>

          <button
            className="md:hidden"
            onClick={() => setIsOpen(!isOpen)}
          >
            {isOpen ? <FiX size={24} /> : <FiMenu size={24} />}
          </button>

          <div className={`${isOpen ? 'block' : 'hidden'} md:flex gap-6 absolute md:static top-16 left-0 right-0 bg-blue-600 md:bg-transparent flex-col md:flex-row p-4 md:p-0`}>
            {links.map((link) => (
              <Link
                key={link.href}
                to={link.href}
                className="hover:bg-blue-700 px-3 py-2 rounded transition"
              >
                {link.label}
              </Link>
            ))}
          </div>

          {user && (
            <div className="flex items-center gap-4">
              <span className="text-sm">{user.email}</span>
              <button
                onClick={handleLogout}
                className="flex items-center gap-2 bg-red-500 hover:bg-red-600 px-4 py-2 rounded transition"
              >
                <FiLogOut /> Logout
              </button>
            </div>
          )}
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
