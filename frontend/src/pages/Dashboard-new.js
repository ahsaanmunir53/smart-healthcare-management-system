import React, { useEffect, useState } from 'react';
import { useAuth } from '../hooks/useAuth-new';

const Dashboard = () => {
  const { user } = useAuth();
  const [stats, setStats] = useState({});

  useEffect(() => {
    // Load dashboard data based on role
    if (!user) return;

    // Mock stats for now
    const dashboardStats = {
      ADMIN: {
        title: 'Admin Dashboard',
        items: [
          { label: 'Total Hospitals', value: '15', color: 'bg-blue-500' },
          { label: 'Total Doctors', value: '250', color: 'bg-green-500' },
          { label: 'Total Patients', value: '1200', color: 'bg-yellow-500' },
          { label: 'Pending Verifications', value: '8', color: 'bg-red-500' },
        ],
      },
      HOSPITAL: {
        title: 'Hospital Dashboard',
        items: [
          { label: 'Doctors', value: '45', color: 'bg-blue-500' },
          { label: 'Patients', value: '320', color: 'bg-green-500' },
          { label: 'Appointments Today', value: '12', color: 'bg-yellow-500' },
          { label: 'Revenue', value: '₹2.5L', color: 'bg-indigo-500' },
        ],
      },
      DOCTOR: {
        title: 'Doctor Dashboard',
        items: [
          { label: 'Patients', value: '85', color: 'bg-blue-500' },
          { label: 'Today Appointments', value: '6', color: 'bg-green-500' },
          { label: 'Pending Records', value: '3', color: 'bg-yellow-500' },
          { label: 'Rating', value: '4.8/5', color: 'bg-indigo-500' },
        ],
      },
      PATIENT: {
        title: 'Patient Dashboard',
        items: [
          { label: 'Upcoming Appointments', value: '2', color: 'bg-blue-500' },
          { label: 'Medical Records', value: '8', color: 'bg-green-500' },
          { label: 'Prescriptions', value: '5', color: 'bg-yellow-500' },
          { label: 'Last Visit', value: '5 days ago', color: 'bg-indigo-500' },
        ],
      },
    };

    setStats(dashboardStats[user.role] || {});
  }, [user]);

  return (
    <div className="bg-gray-100 min-h-screen py-8 px-4">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-800 mb-2">
          Welcome back, {user?.first_name || user?.email}!
        </h1>
        <p className="text-gray-600 mb-8">{stats.title}</p>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {stats.items?.map((item, index) => (
            <div key={index} className={`${item.color} text-white rounded-lg shadow-lg p-6`}>
              <h3 className="text-gray-100 text-sm font-semibold uppercase">{item.label}</h3>
              <p className="text-4xl font-bold mt-2">{item.value}</p>
            </div>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="bg-white rounded-lg shadow-lg p-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Quick Actions</h2>
          
          {user?.role === 'PATIENT' && (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              <a href="/find-doctor" className="bg-blue-500 hover:bg-blue-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Find Doctor
              </a>
              <a href="/my-appointments" className="bg-green-500 hover:bg-green-600 text-white p-4 rounded-lg text-center font-semibold transition">
                My Appointments
              </a>
              <a href="/medical-records" className="bg-yellow-500 hover:bg-yellow-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Medical Records
              </a>
              <a href="/prescriptions" className="bg-purple-500 hover:bg-purple-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Prescriptions
              </a>
            </div>
          )}

          {user?.role === 'DOCTOR' && (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              <a href="/doctor-appointments" className="bg-blue-500 hover:bg-blue-600 text-white p-4 rounded-lg text-center font-semibold transition">
                View Appointments
              </a>
              <a href="/doctor-patients" className="bg-green-500 hover:bg-green-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Patients
              </a>
              <a href="/add-medical-record" className="bg-yellow-500 hover:bg-yellow-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Add Record
              </a>
              <a href="/doctor-profile" className="bg-purple-500 hover:bg-purple-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Profile
              </a>
            </div>
          )}

          {user?.role === 'ADMIN' && (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              <a href="/hospitals" className="bg-blue-500 hover:bg-blue-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Manage Hospitals
              </a>
              <a href="/doctors" className="bg-green-500 hover:bg-green-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Manage Doctors
              </a>
              <a href="/patients" className="bg-yellow-500 hover:bg-yellow-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Manage Patients
              </a>
              <a href="/reports" className="bg-purple-500 hover:bg-purple-600 text-white p-4 rounded-lg text-center font-semibold transition">
                Reports
              </a>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
