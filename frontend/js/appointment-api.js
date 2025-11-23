// Appointment API Integration
// Assumes patient-api.js is already loaded for shared functions

// CRUD Operations for Appointments

// CREATE: Add new appointment
async function createAppointment(appointmentData) {
  try {
    const response = await apiRequest('/appointments/', 'POST', appointmentData);
    // Handle wrapped response format
    if (response.data && typeof response.data === 'object') {
      return response.data;
    }
    return response;
  } catch (error) {
    throw error;
  }
}

// READ: Get all appointments
async function getAllAppointments() {
  try {
    const response = await apiRequest('/appointments/', 'GET');
    // Handle wrapped response format
    if (response.data && Array.isArray(response.data)) {
      return response.data;
    }
    if (Array.isArray(response)) {
      return response;
    }
    console.error('Unexpected response format:', response);
    return [];
  } catch (error) {
    throw error;
  }
}

// READ: Get single appointment by ID
async function getAppointment(appointmentId) {
  try {
    const response = await apiRequest(`/appointments/${appointmentId}/`, 'GET');
    // Handle wrapped response format
    if (response.data && typeof response.data === 'object') {
      return response.data;
    }
    if (response.id) {
      return response;
    }
    return response;
  } catch (error) {
    throw error;
  }
}

// UPDATE: Update appointment
async function updateAppointment(appointmentId, appointmentData) {
  try {
    const response = await apiRequest(`/appointments/${appointmentId}/`, 'PUT', appointmentData);
    // Handle wrapped response format
    if (response.data && typeof response.data === 'object') {
      return response.data;
    }
    return response;
  } catch (error) {
    throw error;
  }
}

// DELETE: Delete appointment
async function deleteAppointment(appointmentId) {
  try {
    await apiRequest(`/appointments/${appointmentId}/`, 'DELETE');
    return true;
  } catch (error) {
    throw error;
  }
}

// Utility Functions for Appointments

// Convert form status to API format
function convertStatusToAPI(status) {
  const mapping = {
    'Terjadwal': 'Scheduled',
    'Selesai': 'Completed',
    'Dibatalkan': 'Cancelled'
  };
  return mapping[status] || status;
}

// Convert API status to form format
function convertStatusFromAPI(status) {
  const mapping = {
    'Scheduled': 'Terjadwal',
    'Completed': 'Selesai',
    'Cancelled': 'Dibatalkan'
  };
  return mapping[status] || status;
}

// Format time from HH:MM to HH:MM:SS (API format)
function formatTimeToAPI(timeStr) {
  if (!timeStr) return '';

  // If already in HH:MM:SS format
  if (/^\d{2}:\d{2}:\d{2}$/.test(timeStr)) {
    return timeStr;
  }

  // If in HH:MM format, add :00
  if (/^\d{2}:\d{2}$/.test(timeStr)) {
    return `${timeStr}:00`;
  }

  return timeStr;
}

// Format time from HH:MM:SS to HH:MM (Display format)
function formatTimeFromAPI(timeStr) {
  if (!timeStr) return '';

  // Extract HH:MM from HH:MM:SS
  if (/^\d{2}:\d{2}:\d{2}$/.test(timeStr)) {
    return timeStr.substring(0, 5);
  }

  return timeStr;
}

// UI Functions for Appointments

// Display appointments in table
function displayAppointments(appointments) {
  const tableBody = document.querySelector('#list-janji #tableBody');
  if (!tableBody) return;

  tableBody.innerHTML = '';

  console.log('Displaying appointments:', appointments);

  if (!Array.isArray(appointments)) {
    console.error('Expected array but got:', typeof appointments, appointments);
    tableBody.innerHTML = '<tr><td colspan="7" style="text-align: center; color: red;">Kesalahan: Format data tidak valid</td></tr>';
    return;
  }

  if (appointments.length === 0) {
    tableBody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px;"><i class="icon-calendar" style="font-size: 48px; color: #ccc; display: block; margin-bottom: 10px;"></i><span style="color: #999; font-size: 16px;">Tidak ada janji temu</span></td></tr>';
    return;
  } appointments.forEach((appointment, index) => {
    const row = document.createElement('tr');
    row.dataset.appointmentId = appointment.id;
    row.style.animationDelay = `${index * 0.05}s`;

    // Get patient name from ID (we'll need to fetch or cache patient data)
    const patientName = appointment.patient_name || 'Loading...';

    // Status styling
    let statusClass = 'status-badge ';
    if (appointment.status === 'Scheduled') statusClass += 'status-scheduled';
    else if (appointment.status === 'Completed') statusClass += 'status-completed';
    else if (appointment.status === 'Cancelled') statusClass += 'status-cancelled';

    row.innerHTML = `
      <td><i class="icon-user" style="margin-right: 8px; color: #007bff;"></i>${patientName}</td>
      <td><i class="icon-user-md" style="margin-right: 8px; color: #28a745;"></i>${appointment.doctor_name}</td>
      <td><i class="icon-calendar" style="margin-right: 8px; color: #666;"></i>${formatDateFromAPI(appointment.date)}</td>
      <td><i class="icon-time" style="margin-right: 8px; color: #17a2b8;"></i>${formatTimeFromAPI(appointment.time)}</td>
      <td><span class="${statusClass}">${convertStatusFromAPI(appointment.status)}</span></td>
      <td><i class="icon-file-text" style="margin-right: 8px; color: #6c757d;"></i>${appointment.notes || '-'}</td>
      <td style="white-space: nowrap;">
        <a class="action-btn btn-edit" onclick="editAppointment('${appointment.id}')" style="background: #007bff; color: white; padding: 6px 14px; border-radius: 6px; text-decoration: none; margin-right: 5px; display: inline-block; font-size: 13px;"><i class="icon-edit"></i> Edit</a>
        <a class="action-btn btn-delete" onclick="confirmDeleteAppointment('${appointment.id}')" style="background: #dc3545; color: white; padding: 6px 14px; border-radius: 6px; text-decoration: none; display: inline-block; font-size: 13px;"><i class="icon-trash"></i> Hapus</a>
      </td>
    `;

    tableBody.appendChild(row);

    // Fetch patient name asynchronously
    if (!appointment.patient_name && appointment.patient) {
      fetchPatientName(appointment.patient, row);
    }
  });
}

// Fetch patient name and update the row
async function fetchPatientName(patientId, row) {
  try {
    const patient = await getPatient(patientId);
    const nameCell = row.querySelector('td:first-child');
    if (nameCell && patient.name) {
      nameCell.textContent = patient.name;
    }
  } catch (error) {
    console.error('Error fetching patient name:', error);
  }
}

// Load all appointments and display
async function loadAppointments() {
  const tableBody = document.querySelector('#list-janji #tableBody');
  if (tableBody) {
    tableBody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px;" class="loading"><i class="icon-spinner icon-spin" style="font-size: 32px; color: #007bff;"></i><br><span style="margin-top: 10px; display: block;">Memuat data janji temu...</span></td></tr>';
  }

  try {
    const appointments = await getAllAppointments();
    window.appointmentsData = appointments;
    displayAppointments(appointments);
  } catch (error) {
    console.error('Error loading appointments:', error);
    if (tableBody) {
      tableBody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px; color: #dc3545;"><i class="icon-warning-sign" style="font-size: 48px; display: block; margin-bottom: 10px;"></i>Gagal memuat data janji temu</td></tr>';
    }
  }
}

// Populate patient dropdown
async function populatePatientDropdown() {
  try {
    const patients = await getAllPatients();
    const select = document.querySelector('#add-janji select[name="pilih_pasien"]');
    if (!select) return;

    // Clear existing options except the first one
    select.innerHTML = '<option value="" disabled selected hidden>Pilih Pasien</option>';

    patients.forEach(patient => {
      const option = document.createElement('option');
      option.value = patient.id;
      option.textContent = patient.name;
      select.appendChild(option);
    });
  } catch (error) {
    console.error('Gagal memuat daftar pasien:', error);
  }
}

// Handle form submission for creating appointment
async function handleAppointmentFormSubmit(event) {
  event.preventDefault();

  const form = event.target;
  const submitButton = form.querySelector('input[type="submit"]');
  const originalButtonValue = submitButton.value;

  // Add loading state
  submitButton.disabled = true;
  submitButton.value = 'Menyimpan...';
  submitButton.style.opacity = '0.7';

  const formData = new FormData(form);

  const rawDate = formData.get('tanggal');
  const rawTime = formData.get('waktu');

  console.log('Raw appointment data:', {
    date: rawDate,
    time: rawTime
  });

  const appointmentData = {
    patient: formData.get('pilih_pasien'),
    doctor_name: formData.get('nama_dokter'),
    date: formatDateToAPI(rawDate),
    time: formatTimeToAPI(rawTime),
    status: convertStatusToAPI(formData.get('status')),
    notes: formData.get('notes') || ''
  };

  console.log('Appointment data being sent:', appointmentData);

  // Validation
  if (!appointmentData.patient) {
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
    alert('Silakan pilih pasien');
    return;
  }
  if (!appointmentData.doctor_name) {
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
    alert('Silakan masukkan nama dokter');
    return;
  }
  if (!appointmentData.date) {
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
    alert('Silakan pilih tanggal');
    return;
  }
  if (!appointmentData.time) {
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
    alert('Silakan pilih waktu');
    return;
  }
  if (!appointmentData.status) {
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
    alert('Silakan pilih status');
    return;
  }

  try {
    await createAppointment(appointmentData);
    alert('✓ Janji temu berhasil ditambahkan!');
    form.reset();
    await loadAppointments();
  } catch (error) {
    alert('✗ Gagal menambahkan janji temu: ' + error.message);
    console.error(error);
  } finally {
    // Restore button state
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
  }
}

// Edit appointment
async function editAppointment(appointmentId) {
  try {
    const appointment = await getAppointment(appointmentId);

    // Populate form with appointment data
    const form = document.querySelector('#add-janji form');
    form.querySelector('select[name="pilih_pasien"]').value = appointment.patient;
    form.querySelector('input[name="tanggal"]').value = appointment.date;

    // Use ID for waktu input since it's the timepicker
    const waktuInput = document.getElementById('waktu-input');
    if (waktuInput) {
      waktuInput.value = formatTimeFromAPI(appointment.time);
    }

    // Set status dropdown
    const statusSelect = form.querySelector('select[name="status"]');
    const statusValue = appointment.status;
    // Find the option that matches the status
    Array.from(statusSelect.options).forEach(option => {
      if (convertStatusToAPI(option.textContent) === statusValue || option.value === statusValue) {
        statusSelect.value = option.value;
      }
    });

    form.querySelector('input[name="nama_dokter"]').value = appointment.doctor_name;

    // Notes is now a textarea
    const notesField = form.querySelector('textarea[name="notes"]');
    if (notesField) {
      notesField.value = appointment.notes || '';
    }

    // Change form to update mode
    form.dataset.editMode = 'true';
    form.dataset.appointmentId = appointmentId;

    // Change button text
    const submitBtn = form.querySelector('input[type="submit"]');
    submitBtn.value = 'Update Janji';

    // Scroll to form
    form.scrollIntoView({ behavior: 'smooth' });

  } catch (error) {
    alert('Gagal memuat data janji temu: ' + error.message);
    console.error(error);
  }
}

// Handle update appointment
async function handleAppointmentUpdate(event, appointmentId) {
  event.preventDefault();

  const form = event.target;
  const formData = new FormData(form);

  const appointmentData = {
    patient: formData.get('pilih_pasien'),
    doctor_name: formData.get('nama_dokter'),
    date: formatDateToAPI(formData.get('tanggal')),
    time: formatTimeToAPI(formData.get('waktu')),
    status: convertStatusToAPI(formData.get('status')),
    notes: formData.get('notes') || ''
  };

  try {
    await updateAppointment(appointmentId, appointmentData);
    alert('Janji temu berhasil diupdate!');

    // Reset form to create mode
    form.reset();
    delete form.dataset.editMode;
    delete form.dataset.appointmentId;
    form.querySelector('input[type="submit"]').value = 'Tambah Janji';

    await loadAppointments();
  } catch (error) {
    alert('Gagal mengupdate janji temu: ' + error.message);
    console.error(error);
  }
}

// Confirm and delete appointment
async function confirmDeleteAppointment(appointmentId) {
  if (confirm('Apakah Anda yakin ingin menghapus janji temu ini?')) {
    try {
      await deleteAppointment(appointmentId);
      alert('Janji temu berhasil dihapus!');
      await loadAppointments();
    } catch (error) {
      alert('Gagal menghapus janji temu: ' + error.message);
      console.error(error);
    }
  }
}

// Initialize appointments when document is ready
document.addEventListener('DOMContentLoaded', function () {
  // Load appointments
  loadAppointments();

  // Populate patient dropdown
  populatePatientDropdown();

  // Attach form submit handler
  const appointmentForm = document.querySelector('#add-janji form');
  if (appointmentForm) {
    appointmentForm.addEventListener('submit', function (event) {
      if (this.dataset.editMode === 'true') {
        handleAppointmentUpdate(event, this.dataset.appointmentId);
      } else {
        handleAppointmentFormSubmit(event);
      }
    });
  }
});
