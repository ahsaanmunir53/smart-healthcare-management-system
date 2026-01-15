import React, {useEffect, useState} from 'react'
import API from '../services/api'

export default function Appointments(){
  const [appointments, setAppointments] = useState([])
  const [form, setForm] = useState({patient:'', doctor:'', date:''})

  const fetch = async()=>{ try{ const res = await API.get('/api/appointments/'); setAppointments(res.data) }catch(e){} }
  useEffect(()=>{ fetch() }, [])

  const submit = async e =>{ e.preventDefault(); try{ await API.post('/api/appointments/', form); fetch() }catch(e){} }

  return (
    <div className='container py-6'>
      <h2 className='text-xl font-semibold mb-4'>Appointments</h2>
      <div className='grid grid-cols-2 gap-6'>
        <div>
          <form onSubmit={submit} className='bg-white p-4 shadow rounded'>
            <div><input placeholder='patient id' value={form.patient} onChange={e=>setForm({...form, patient:e.target.value})} /></div>
            <div><input placeholder='doctor id' value={form.doctor} onChange={e=>setForm({...form, doctor:e.target.value})} /></div>
            <div><input placeholder='2026-01-15T09:00' value={form.date} onChange={e=>setForm({...form, date:e.target.value})} /></div>
            <button type='submit' className='mt-2'>Create</button>
          </form>
        </div>
        <div>
          <div className='bg-white p-4 shadow rounded'>
            <ul>
              {appointments.map(a=> <li key={a.id} className='py-2 border-b'>{a.id} — {a.patient} with {a.doctor} at {a.date}</li>)}
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
