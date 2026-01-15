import React from 'react'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import AIPredict from './pages/AIPredict'
import Patients from './pages/Patients'
import Doctors from './pages/Doctors'
import Appointments from './pages/Appointments'
import Resources from './pages/Resources'
import Navbar from './components/Navbar'
import PrivateRoute from './components/PrivateRoute'

export default function App(){
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path='/' element={<PrivateRoute><Dashboard/></PrivateRoute>} />
        <Route path='/login' element={<Login/>} />
        <Route path='/register' element={<Register/>} />
        <Route path='/ai' element={<PrivateRoute><AIPredict/></PrivateRoute>} />
        <Route path='/patients' element={<PrivateRoute><RoleRoute allowedRoles={['admin','doctor']}><Patients/></RoleRoute></PrivateRoute>} />
        <Route path='/doctors' element={<PrivateRoute><RoleRoute allowedRoles={['admin']}><Doctors/></RoleRoute></PrivateRoute>} />
        <Route path='/appointments' element={<PrivateRoute><RoleRoute allowedRoles={['admin','doctor','patient']}><Appointments/></RoleRoute></PrivateRoute>} />
        <Route path='/resources' element={<PrivateRoute><RoleRoute allowedRoles={['admin']}><Resources/></RoleRoute></PrivateRoute>} />
      </Routes>
    </BrowserRouter>
  )
}
