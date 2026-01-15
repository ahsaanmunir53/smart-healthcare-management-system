import React, {useEffect, useState} from 'react'
import API from '../services/api'
import { Bar } from 'react-chartjs-2'
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

export default function Dashboard(){
  const [patients, setPatients] = useState([])
  useEffect(()=>{ API.get('/api/patients/').then(r=>setPatients(r.data)).catch(()=>{}) }, [])

  const ageBuckets = [0,18,35,50,65,120]
  const labels = ['0-17','18-34','35-49','50-64','65+']
  const counts = labels.map((_,i)=>{
    const min = ageBuckets[i]
    const max = ageBuckets[i+1]
    return patients.filter(p=>p.age>=min && p.age<max).length
  })

  const data = {
    labels,
    datasets: [{ label: 'Patients by age', data: counts, backgroundColor: 'rgba(99,102,241,0.8)' }]
  }

  return (
    <div className='container py-6'>
      <h2 className='text-xl font-semibold mb-4'>Dashboard</h2>
      <div className='grid grid-cols-2 gap-6'>
        <div className='bg-white p-4 shadow rounded'>
          <h3 className='font-semibold mb-2'>Patient Age Distribution</h3>
          <Bar data={data} />
        </div>
        <div className='bg-white p-4 shadow rounded'>
          <h3 className='font-semibold mb-2'>Quick Actions</h3>
          <ul>
            <li>Create patient / doctor / appointment from their pages</li>
            <li>Train AI model: run `python -m ai.train`</li>
          </ul>
        </div>
      </div>
    </div>
  )
}
