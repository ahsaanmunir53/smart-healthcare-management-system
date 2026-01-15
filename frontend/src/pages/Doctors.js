import React, {useEffect, useState} from 'react'
import API from '../services/api'

export default function Doctors(){
  const [doctors, setDoctors] = useState([])
  const [form, setForm] = useState({user:'', specialization:'General'})

  const fetchDoctors = async ()=>{
    try{ const res = await API.get('/api/doctors/'); setDoctors(res.data) }catch(e){ }
  }
  useEffect(()=>{ fetchDoctors() }, [])

  const submit = async (e)=>{
    e.preventDefault()
    try{ await API.post('/api/doctors/', form); fetchDoctors() }catch(e){ }
  }

  return (
    <div className='container py-6'>
      <h2 className='text-xl font-semibold mb-4'>Doctors</h2>
      <div className='grid grid-cols-2 gap-6'>
        <div>
          <form onSubmit={submit} className='bg-white p-4 shadow rounded'>
            <div><input placeholder='user id' value={form.user} onChange={e=>setForm({...form, user:e.target.value})} /></div>
            <div><input placeholder='specialization' value={form.specialization} onChange={e=>setForm({...form, specialization:e.target.value})} /></div>
            <button type='submit' className='mt-2'>Create Doctor</button>
          </form>
        </div>
        <div>
          <div className='bg-white p-4 shadow rounded'>
            <ul>
              {doctors.map(d=> <li key={d.id} className='py-2 border-b'>Dr. {d.user} — {d.specialization}</li>)}
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
