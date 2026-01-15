import api from './api-new';

// Auth Services
export const authService = {
  register: (userData) => api.post('/auth/register/', userData),
  login: (email, password) => api.post('/auth/login/', { email, password }),
  logout: () => api.post('/auth/logout/'),
  getProfile: () => api.get('/auth/profile/'),
  updateProfile: (data) => api.put('/auth/profile/', data),
};

// Hospitals
export const hospitalService = {
  list: (params = {}) => api.get('/hospitals/hospitals/', { params }),
  get: (id) => api.get(`/hospitals/hospitals/${id}/`),
  create: (data) => api.post('/hospitals/hospitals/', data),
  update: (id, data) => api.put(`/hospitals/hospitals/${id}/`, data),
  delete: (id) => api.delete(`/hospitals/hospitals/${id}/`),
  verify: (id) => api.post(`/hospitals/hospitals/${id}/verify/`),
  getDepartments: (id) => api.get(`/hospitals/hospitals/${id}/departments/`),
  addDepartment: (id, data) => api.post(`/hospitals/hospitals/${id}/add_department/`, data),
};

// Doctors
export const doctorService = {
  list: (params = {}) => api.get('/doctors/doctors/', { params }),
  get: (id) => api.get(`/doctors/doctors/${id}/`),
  create: (data) => api.post('/doctors/doctors/', data),
  update: (id, data) => api.put(`/doctors/doctors/${id}/`, data),
  search: (params) => api.get('/doctors/doctors/search/', { params }),
  getAvailabilities: (id) => api.get(`/doctors/doctors/${id}/availabilities/`),
  setAvailability: (id, data) => api.post(`/doctors/doctors/${id}/set_availability/`, data),
};

// Patients
export const patientService = {
  list: (params = {}) => api.get('/patients/patients/', { params }),
  get: (id) => api.get(`/patients/patients/${id}/`),
  create: (data) => api.post('/patients/patients/', data),
  update: (id, data) => api.put(`/patients/patients/${id}/`, data),
  getMe: () => api.get('/patients/patients/me/'),
};

// Medical Records
export const recordService = {
  list: (params = {}) => api.get('/records/records/', { params }),
  get: (id) => api.get(`/records/records/${id}/`),
  create: (data) => api.post('/records/records/', data),
  update: (id, data) => api.put(`/records/records/${id}/`, data),
  addPrescription: (id, data) => api.post(`/records/records/${id}/add_prescription/`, data),
  addLabTest: (id, data) => api.post(`/records/records/${id}/add_lab_test/`, data),
};

// Appointments
export const appointmentService = {
  list: (params = {}) => api.get('/appointments/appointments/', { params }),
  get: (id) => api.get(`/appointments/appointments/${id}/`),
  create: (data) => api.post('/appointments/appointments/', data),
  update: (id, data) => api.put(`/appointments/appointments/${id}/`, data),
  approve: (id) => api.post(`/appointments/appointments/${id}/approve/`),
  reject: (id, data) => api.post(`/appointments/appointments/${id}/reject/`, data),
  complete: (id) => api.post(`/appointments/appointments/${id}/complete/`),
  rate: (id, data) => api.post(`/appointments/appointments/${id}/rate/`, data),
  getSlots: (params) => api.get('/appointments/slots/', { params }),
};
