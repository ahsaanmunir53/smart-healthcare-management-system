import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { logout, isAuthenticated } from '../services/auth'
import useCurrentUser from '../hooks/useCurrentUser'

export default function Navbar(){
  const navigate = useNavigate()
  const { user, loading } = useCurrentUser()
  const handleLogout = () => { logout(); navigate('/login') }
  return (
    <div className='nav'>
      <div className='container flex items-center'>
        <Link to='/' className='font-bold mr-4'>Smart Healthcare</Link>
        <Link to='/' className='mr-3'>Dashboard</Link>
        <Link to='/patients' className='mr-3'>Patients</Link>
        <Link to='/doctors' className='mr-3'>Doctors</Link>
        <Link to='/appointments' className='mr-3'>Appointments</Link>
        <Link to='/resources' className='mr-3'>Resources</Link>
        <Link to='/ai' className='mr-3'>AI</Link>
        <div className='ml-auto'>
          {isAuthenticated() ? (
            <>
              {!loading && user && <span className='mr-3'>Hello, {user.username} ({user.role})</span>}
              <button onClick={handleLogout}>Logout</button>
            </>
          ) : (
            <>
              <Link to='/login' className='mr-2'>Login</Link>
              <Link to='/register'>Register</Link>
            </>
          )}
        </div>
      </div>
    </div>
  )
}
