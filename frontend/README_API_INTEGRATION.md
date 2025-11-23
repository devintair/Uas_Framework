# Frontend Integration with Backend API

This frontend application is now integrated with the Clinic Appointment System API for full CRUD operations on patients.

## Features Implemented

### Patient Management (CRUD)

- ✅ **Create**: Add new patients via form
- ✅ **Read**: View all patients in table with pagination
- ✅ **Update**: Edit existing patient information
- ✅ **Delete**: Remove patients with confirmation

### Authentication

- ✅ Token-based authentication
- ✅ Login page with API integration
- ✅ Token stored in localStorage

## Setup Instructions

### 1. Configure API URL

Edit `js/config.js` or `js/patient-api.js` and update the API URL:

```javascript
const API_BASE_URL = "http://localhost:8000/api"; // Change to your API URL
```

If your backend is running on a different host/port, update accordingly:

- Local: `http://localhost:8000/api`
- Production: `https://your-domain.com/api`

### 2. Enable CORS in Backend

Your Django backend must allow CORS requests from this frontend. The backend should already have `django-cors-headers` configured, but ensure these settings in your Django `settings.py`:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8080",
    # Add your frontend URL here
]

# Or for development, allow all:
CORS_ALLOW_ALL_ORIGINS = True
```

### 3. Start the Backend Server

Make sure your Django backend is running:

```bash
cd backend
python manage.py runserver
```

### 4. Serve the Frontend

You can use any local web server. Here are some options:

**Option A: Python HTTP Server**

```bash
python -m http.server 8080
```

**Option B: Node.js http-server**

```bash
npx http-server -p 8080
```

**Option C: PHP Built-in Server**

```bash
php -S localhost:8080
```

Then open `http://localhost:8080` in your browser.

### 5. Login

1. Visit `login.html` first or you'll be prompted on `index.html`
2. Use credentials you created with `python manage.py createsuperuser`
3. Default test credentials (if you followed the quickstart):
   - Username: `admin` or `clinic_staff`
   - Password: (your chosen password)

## Usage

### Adding a Patient

1. Navigate to the "Tambah Pasien" section
2. Fill in the form:
   - Nama Lengkap (Full Name)
   - Jenis Kelamin (Gender): Male/Female
   - Tanggal Lahir (Birth Date): Format DD-MM-YYYY
   - No Telepon (Phone Number)
   - Alamat (Address)
3. Click "Tambah Pasien"
4. Patient will be added to the database and appear in the table

### Viewing Patients

- All patients are displayed in the "Daftar Pasien" table
- Supports pagination (5 patients per page)
- Click table headers to sort by column

### Editing a Patient

1. Click the "Edit" button next to a patient
2. The form will populate with their current data
3. Modify the fields as needed
4. Click "Update Pasien" (button text changes automatically)
5. Patient information will be updated in the database

### Deleting a Patient

1. Click the "Hapus" (Delete) button next to a patient
2. Confirm the deletion in the popup
3. Patient will be removed from the database

## File Structure

```
frontend/
├── index.html              # Main page with patient management
├── login.html              # Login page (now with API integration)
├── js/
│   ├── patient-api.js      # Main API integration for patients
│   ├── config.js           # API configuration
│   └── ...                 # Other existing JS files
└── contracts/
    ├── openapi.yaml        # API specification
    └── README.md           # Backend API documentation
```

## API Integration Details

### Authentication

- Uses Token-based authentication
- Token stored in `localStorage` after login
- Token sent in `Authorization: Token <token>` header for all API requests

### API Endpoints Used

| Method | Endpoint              | Description         |
| ------ | --------------------- | ------------------- |
| POST   | `/api/auth/login/`    | User login          |
| GET    | `/api/patients/`      | List all patients   |
| POST   | `/api/patients/`      | Create new patient  |
| GET    | `/api/patients/{id}/` | Get patient details |
| PUT    | `/api/patients/{id}/` | Update patient      |
| DELETE | `/api/patients/{id}/` | Delete patient      |

### Data Format

**API expects (for create/update):**

```json
{
  "name": "John Doe",
  "birth_date": "1990-01-15",
  "gender": "Male",
  "phone": "+1234567890",
  "address": "123 Main St"
}
```

**Form uses different format, automatically converted:**

- Gender: `L`/`P` → `Male`/`Female`
- Date: `DD-MM-YYYY` → `YYYY-MM-DD`

## Troubleshooting

### CORS Errors

- Error: `Access-Control-Allow-Origin`
- Solution: Enable CORS in Django backend (see Setup #2)

### 401 Unauthorized

- Error: `401 Unauthorized` on API requests
- Solution: Login again at `login.html`

### Connection Refused

- Error: `Failed to fetch` or `Connection refused`
- Solution: Ensure backend server is running on correct URL/port

### Token Invalid

- Error: `Invalid token`
- Solution: Clear localStorage and login again:
  ```javascript
  localStorage.removeItem("authToken");
  ```

## Next Steps

To add Appointment CRUD functionality:

1. Similar pattern can be applied to appointments
2. Update `js/patient-api.js` or create `js/appointment-api.js`
3. Use endpoints `/api/appointments/` with same CRUD operations

## Notes

- The pagination and sorting functions are client-side only
- All data operations use the backend API
- Patient IDs are UUIDs generated by the backend
- Form validation is handled both client-side (HTML5) and server-side (Django)

## Support

For API documentation, see:

- OpenAPI spec: `contracts/openapi.yaml`
- Backend README: `contracts/README.md`
- API Swagger UI: `http://localhost:8000/api/schema/swagger-ui/` (when backend is running)
