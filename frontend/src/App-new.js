import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider } from './hooks/useAuth-new';
import { PrivateRoute } from './components/PrivateRoute-new';
import { RoleRoute } from './components/RoleRoute-new';
import Navbar from './components/Navbar-new';

// Pages
import Login from './pages/Login-new';
import Register from './pages/Register-new';
import Dashboard from './pages/Dashboard-new';

function App() {
  return (
    <Router>
      <AuthProvider>
        <Navbar />
        <Routes>
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          
          <Route
            path="/dashboard"
            element={
              <PrivateRoute>
                <Dashboard />
              </PrivateRoute>
            }
          />

          {/* Patient Routes */}
          <Route
            path="/find-doctor"
            element={
              <RoleRoute roles={['PATIENT']}>
                <div className="text-center py-20">Find Doctor Page (Coming Soon)</div>
              </RoleRoute>
            }
          />
          <Route
            path="/my-appointments"
            element={
              <RoleRoute roles={['PATIENT']}>
                <div className="text-center py-20">My Appointments Page (Coming Soon)</div>
              </RoleRoute>
            }
          />
          <Route
            path="/medical-records"
            element={
              <RoleRoute roles={['PATIENT']}>
                <div className="text-center py-20">Medical Records Page (Coming Soon)</div>
              </RoleRoute>
            }
          />

          {/* Doctor Routes */}
          <Route
            path="/doctor-appointments"
            element={
              <RoleRoute roles={['DOCTOR']}>
                <div className="text-center py-20">Doctor Appointments Page (Coming Soon)</div>
              </RoleRoute>
            }
          />
          <Route
            path="/doctor-patients"
            element={
              <RoleRoute roles={['DOCTOR']}>
                <div className="text-center py-20">Doctor Patients Page (Coming Soon)</div>
              </RoleRoute>
            }
          />

          {/* Admin Routes */}
          <Route
            path="/hospitals"
            element={
              <RoleRoute roles={['ADMIN']}>
                <div className="text-center py-20">Hospitals Management Page (Coming Soon)</div>
              </RoleRoute>
            }
          />
          <Route
            path="/doctors"
            element={
              <RoleRoute roles={['ADMIN']}>
                <div className="text-center py-20">Doctors Management Page (Coming Soon)</div>
              </RoleRoute>
            }
          />
          <Route
            path="/patients"
            element={
              <RoleRoute roles={['ADMIN']}>
                <div className="text-center py-20">Patients Management Page (Coming Soon)</div>
              </RoleRoute>
            }
          />

          <Route path="/" element={<Navigate to="/dashboard" />} />
        </Routes>
      </AuthProvider>
    </Router>
  );
}

export default App;
