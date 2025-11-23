// Patient API Configuration
const API_BASE_URL = 'http://localhost:8000/api'; // Update with your actual API URL
let authToken = null;

// Helper function to get auth token from sessionStorage
function getAuthToken() {
  return sessionStorage.getItem('authToken');
}

// Helper function to set auth token
function setAuthToken(token) {
  authToken = token;
  sessionStorage.setItem('authToken', token);
}

// Helper function to logout
function logout() {
  sessionStorage.removeItem('authToken');
  window.location.href = 'login.html';
}

// Helper function to make API requests
async function apiRequest(endpoint, method = 'GET', data = null) {
  const headers = {
    'Content-Type': 'application/json'
  };

  const token = getAuthToken();
  if (token) {
    headers['Authorization'] = `Token ${token}`;
  }

  const config = {
    method,
    headers
  };

  if (data && (method === 'POST' || method === 'PUT')) {
    config.body = JSON.stringify(data);
  }

  try {
    const response = await fetch(`${API_BASE_URL}${endpoint}`, config);

    if (!response.ok) {
      // Handle unauthorized access
      if (response.status === 401) {
        sessionStorage.removeItem('authToken');
        window.location.href = 'login.html';
        return;
      }
      const errorData = await response.json();
      throw new Error(errorData.data?.error?.[0] || 'API request failed');
    }

    // Handle 204 No Content response
    if (response.status === 204) {
      return { success: true };
    }

    return await response.json();
  } catch (error) {
    console.error('API Error:', error);
    throw error;
  }
}

// Login function (call this first to get token)
async function login(username, password) {
  try {
    const response = await apiRequest('/auth/login/', 'POST', { username, password });
    if (response.token) {
      setAuthToken(response.token);
      return true;
    }
    return false;
  } catch (error) {
    console.error('Login failed:', error);
    return false;
  }
}

// CRUD Operations for Patients

// CREATE: Add new patient
async function createPatient(patientData) {
  try {
    const response = await apiRequest('/patients/', 'POST', patientData);
    // Handle wrapped response format: {code: 201, status: "CREATED", data: {...}}
    if (response.data && typeof response.data === 'object') {
      return response.data;
    }
    // Handle direct object response
    return response;
  } catch (error) {
    throw error;
  }
}

// READ: Get all patients
async function getAllPatients() {
  try {
    const response = await apiRequest('/patients/', 'GET');
    // Handle wrapped response format: {code: 200, status: "OK", data: [...]}
    if (response.data && Array.isArray(response.data)) {
      return response.data;
    }
    // Handle direct array response
    if (Array.isArray(response)) {
      return response;
    }
    console.error('Unexpected response format:', response);
    return [];
  } catch (error) {
    throw error;
  }
}

// READ: Get single patient by ID
async function getPatient(patientId) {
  try {
    const response = await apiRequest(`/patients/${patientId}/`, 'GET');
    // Handle wrapped response format: {code: 200, status: "OK", data: {...}}
    if (response.data && typeof response.data === 'object') {
      return response.data;
    }
    // Handle direct object response
    if (response.id) {
      return response;
    }
    console.error('Unexpected response format:', response);
    return response;
  } catch (error) {
    throw error;
  }
}

// UPDATE: Update patient
async function updatePatient(patientId, patientData) {
  try {
    const response = await apiRequest(`/patients/${patientId}/`, 'PUT', patientData);
    // Handle wrapped response format: {code: 200, status: "OK", data: {...}}
    if (response.data && typeof response.data === 'object') {
      return response.data;
    }
    // Handle direct object response
    return response;
  } catch (error) {
    throw error;
  }
}

// DELETE: Delete patient
async function deletePatient(patientId) {
  try {
    await apiRequest(`/patients/${patientId}/`, 'DELETE');
    return true;
  } catch (error) {
    throw error;
  }
}

// Utility Functions

// Convert form gender to API format
function convertGenderToAPI(gender) {
  const mapping = {
    'L': 'Male',
    'P': 'Female'
  };
  return mapping[gender] || 'Other';
}

// Convert API gender to form format
function convertGenderFromAPI(gender) {
  const mapping = {
    'Male': 'Laki - Laki',
    'Female': 'Perempuan',
    'Other': 'Other'
  };
  return mapping[gender] || gender;
}

// Format date from DD-MM-YYYY to YYYY-MM-DD (API format)
function formatDateToAPI(dateStr) {
  if (!dateStr) return '';

  // Remove any whitespace
  dateStr = dateStr.trim();

  // Check if already in YYYY-MM-DD format
  if (/^\d{4}-\d{2}-\d{2}$/.test(dateStr)) {
    return dateStr;
  }

  // Check if in DD-MM-YYYY format
  if (/^\d{2}-\d{2}-\d{4}$/.test(dateStr)) {
    const parts = dateStr.split('-');
    return `${parts[2]}-${parts[1]}-${parts[0]}`; // YYYY-MM-DD
  }

  // Check if in DD/MM/YYYY format
  if (/^\d{2}\/\d{2}\/\d{4}$/.test(dateStr)) {
    const parts = dateStr.split('/');
    return `${parts[2]}-${parts[1]}-${parts[0]}`; // YYYY-MM-DD
  }

  // Try to parse as Date object
  const date = new Date(dateStr);
  if (!isNaN(date.getTime())) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
  }

  console.error('Unable to parse date:', dateStr);
  return dateStr;
}

// Format date from YYYY-MM-DD to DD-MM-YYYY (Display format)
function formatDateFromAPI(dateStr) {
  if (!dateStr) return '';
  const parts = dateStr.split('-');
  if (parts.length === 3) {
    return `${parts[2]}-${parts[1]}-${parts[0]}`; // DD-MM-YYYY
  }
  return dateStr;
}

// UI Functions

// Display patients in table
function displayPatients(patients) {
  const tableBody = document.getElementById('tableBody');
  tableBody.innerHTML = '';

  console.log('Displaying patients:', patients);

  if (!Array.isArray(patients)) {
    console.error('Expected array but got:', typeof patients, patients);
    tableBody.innerHTML = '<tr><td colspan="6" style="text-align: center; color: red;">Kesalahan: Format data tidak valid</td></tr>';
    return;
  }

  if (patients.length === 0) {
    tableBody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 40px;"><i class="icon-info-sign" style="font-size: 48px; color: #ccc; display: block; margin-bottom: 10px;"></i><span style="color: #999; font-size: 16px;">Tidak ada data pasien</span></td></tr>';
    return;
  } patients.forEach((patient, index) => {
    const row = document.createElement('tr');
    row.dataset.patientId = patient.id;
    row.style.animationDelay = `${index * 0.05}s`;

    row.innerHTML = `
            <td><i class="icon-user" style="margin-right: 8px; color: #007bff;"></i>${patient.name}</td>
            <td><i class="icon-${patient.gender === 'Male' ? 'male' : 'female'}" style="margin-right: 8px; color: ${patient.gender === 'Male' ? '#4a90e2' : '#e24a8d'};"></i>${convertGenderFromAPI(patient.gender)}</td>
            <td><i class="icon-calendar" style="margin-right: 8px; color: #666;"></i>${formatDateFromAPI(patient.birth_date)}</td>
            <td><i class="icon-phone" style="margin-right: 8px; color: #28a745;"></i>${patient.phone}</td>
            <td><i class="icon-map-marker" style="margin-right: 8px; color: #dc3545;"></i>${patient.address}</td>
            <td style="white-space: nowrap;">
                <a class="action-btn btn-edit" onclick="editPatient('${patient.id}')" style="background: #007bff; color: white; padding: 6px 14px; border-radius: 6px; text-decoration: none; margin-right: 5px; display: inline-block; font-size: 13px;"><i class="icon-edit"></i> Edit</a>
                <a class="action-btn btn-delete" onclick="confirmDeletePatient('${patient.id}')" style="background: #dc3545; color: white; padding: 6px 14px; border-radius: 6px; text-decoration: none; display: inline-block; font-size: 13px;"><i class="icon-trash"></i> Hapus</a>
            </td>
        `;

    tableBody.appendChild(row);
  });

  // Update pagination
  updatePagination();
}

// Load all patients and display
async function loadPatients() {
  const tableBody = document.getElementById('tableBody');
  tableBody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 40px;" class="loading"><i class="icon-spinner icon-spin" style="font-size: 32px; color: #007bff;"></i><br><span style="margin-top: 10px; display: block;">Memuat data pasien...</span></td></tr>';

  try {
    const patients = await getAllPatients();
    window.patientsData = patients; // Store globally for pagination/sorting
    displayPatients(patients);
  } catch (error) {
    alert('Gagal memuat data pasien: ' + error.message);
    tableBody.innerHTML = '<tr><td colspan="6" style="text-align: center; padding: 40px; color: #dc3545;"><i class="icon-warning-sign" style="font-size: 48px; display: block; margin-bottom: 10px;"></i>Gagal memuat data pasien</td></tr>';
    console.error(error);
  }
}

// Handle form submission for creating patient
async function handlePatientFormSubmit(event) {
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
  console.log('Raw date from form:', rawDate);

  const convertedDate = formatDateToAPI(rawDate);
  console.log('Converted date for API:', convertedDate);

  const patientData = {
    name: formData.get('nama'),
    birth_date: convertedDate,
    gender: convertGenderToAPI(formData.get('jenis_kelamin')),
    phone: formData.get('telepon'),
    address: formData.get('alamat')
  };

  console.log('Patient data being sent:', patientData);

  try {
    await createPatient(patientData);
    alert('✓ Pasien berhasil ditambahkan!');
    form.reset();
    await loadPatients(); // Reload the patient list
  } catch (error) {
    alert('✗ Gagal menambahkan pasien: ' + error.message);
    console.error(error);
  } finally {
    // Restore button state
    submitButton.disabled = false;
    submitButton.value = originalButtonValue;
    submitButton.style.opacity = '1';
  }
}

// Edit patient
async function editPatient(patientId) {
  try {
    const patient = await getPatient(patientId);

    // Populate form with patient data
    const form = document.querySelector('#add-pasien form');
    form.querySelector('input[name="nama"]').value = patient.name;
    form.querySelector('input[name="tanggal"]').value = formatDateFromAPI(patient.birth_date);
    form.querySelector('select[name="jenis_kelamin"]').value = patient.gender === 'Male' ? 'L' : 'P';
    form.querySelector('input[name="telepon"]').value = patient.phone;
    form.querySelector('input[name="alamat"]').value = patient.address;

    // Change form to update mode
    form.dataset.editMode = 'true';
    form.dataset.patientId = patientId;

    // Change button text
    const submitBtn = form.querySelector('input[type="submit"]');
    submitBtn.value = 'Update Pasien';

    // Scroll to form
    form.scrollIntoView({ behavior: 'smooth' });

  } catch (error) {
    alert('Gagal memuat data pasien: ' + error.message);
    console.error(error);
  }
}

// Handle update patient
async function handlePatientUpdate(event, patientId) {
  event.preventDefault();

  const form = event.target;
  const formData = new FormData(form);

  const patientData = {
    name: formData.get('nama'),
    birth_date: formatDateToAPI(formData.get('tanggal')),
    gender: convertGenderToAPI(formData.get('jenis_kelamin')),
    phone: formData.get('telepon'),
    address: formData.get('alamat')
  };

  try {
    await updatePatient(patientId, patientData);
    alert('Pasien berhasil diupdate!');

    // Reset form to create mode
    form.reset();
    delete form.dataset.editMode;
    delete form.dataset.patientId;
    form.querySelector('input[type="submit"]').value = 'Tambah Pasien';

    await loadPatients(); // Reload the patient list
  } catch (error) {
    alert('Gagal mengupdate pasien: ' + error.message);
    console.error(error);
  }
}

// Confirm and delete patient
async function confirmDeletePatient(patientId) {
  if (confirm('Apakah Anda yakin ingin menghapus pasien ini?')) {
    try {
      await deletePatient(patientId);
      alert('Pasien berhasil dihapus!');
      await loadPatients(); // Reload the patient list
    } catch (error) {
      alert('Gagal menghapus pasien: ' + error.message);
      console.error(error);
    }
  }
}

// Initialize when document is ready
document.addEventListener('DOMContentLoaded', function () {
  // Verify we have auth token before proceeding
  const token = getAuthToken();
  if (!token) {
    console.log('No auth token found, waiting for redirect...');
    return;
  }

  console.log('Auth token found, loading patients...');
  // Load patients
  loadPatients();

  // Attach form submit handler
  const patientForm = document.querySelector('#add-pasien form');
  if (patientForm) {
    patientForm.addEventListener('submit', function (event) {
      if (this.dataset.editMode === 'true') {
        handlePatientUpdate(event, this.dataset.patientId);
      } else {
        handlePatientFormSubmit(event);
      }
    });
  }
});

// Pagination support
let currentPage = 1;
const rowsPerPage = 5;

function updatePagination() {
  const tableBody = document.getElementById('tableBody');
  const rows = Array.from(tableBody.getElementsByTagName('tr'));
  const totalPages = Math.ceil(rows.length / rowsPerPage);

  // Hide all rows
  rows.forEach(row => row.style.display = 'none');

  // Show only rows for current page
  const start = (currentPage - 1) * rowsPerPage;
  const end = start + rowsPerPage;
  rows.slice(start, end).forEach(row => row.style.display = '');

  // Update pagination buttons
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');

  if (prevBtn) prevBtn.disabled = currentPage === 1;
  if (nextBtn) nextBtn.disabled = currentPage === totalPages || rows.length === 0;
}

function prevPage() {
  if (currentPage > 1) {
    currentPage--;
    updatePagination();
  }
}

function nextPage() {
  const tableBody = document.getElementById('tableBody');
  const rows = tableBody.getElementsByTagName('tr').length;
  const totalPages = Math.ceil(rows / rowsPerPage);

  if (currentPage < totalPages) {
    currentPage++;
    updatePagination();
  }
}
