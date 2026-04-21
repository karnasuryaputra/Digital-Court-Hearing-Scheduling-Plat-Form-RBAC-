# Digital Court Hearing Scheduling Platform

A comprehensive Flask-based web application for managing court proceedings with role-based access control, encrypted communications, and secure file handling.

## Features

### 🔐 Security
- **Affine Cipher Encryption** with PBKDF2-SHA256 key derivation
- **Role-Based Access Control** (Court, Lawyer, Client)
- **Password Hashing** using Werkzeug security
- **Encrypted File Storage** for sensitive documents
- **Secure Message Exchange** between users

### ⚖️ Court Administration
- Create and manage legal cases
- Schedule hearings with detailed information
- View all registered lawyers and clients
- Send encrypted/plain messages to lawyers and clients
- Comprehensive scheduling overview

### 👨‍⚖️ Lawyer Portal
- View assigned cases
- Upload encrypted case documents
- Download and decrypt files
- Schedule consultations with clients
- Receive court information and encrypted messages
- Track upcoming hearings

### 👤 Client Access
- View case status and progress
- Upload encrypted documents
- Download case-related files
- Schedule appointments with lawyers
- Track hearing dates
- Secure case updates

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: TinyDB (JSON-based)
- **Authentication**: Flask-Login
- **Encryption**: Affine Cipher with PBKDF2-SHA256
- **Frontend**: HTML5, CSS3, JavaScript
- **UI/UX**: Custom responsive design with animations

## Installation

1. **Clone or extract the project**
```bash
cd court_platform
```

2. **Create a virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
python app.py
```

5. **Access the application**
Open your browser and navigate to: `http://localhost:5000`

## User Roles

### Court Administrator
- Email: `court@example.com`
- Manages the entire system
- Creates cases and assigns lawyers/clients
- Schedules hearings
- Sends official communications

### Lawyer
- Email: `lawyer@example.com`
- Handles assigned cases
- Uploads legal documents
- Schedules consultations
- Receives court notifications

### Client
- Email: `client@example.com`
- Tracks case progress
- Uploads supporting documents
- Requests lawyer consultations
- Views hearing schedules

## Project Structure

```
court_platform/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── court_system.json          # TinyDB database (auto-created)
├── uploads/                   # File storage directory
├── static/
│   ├── css/
│   │   └── style.css         # Advanced UI styling
│   └── js/
│       └── main.js           # Interactive features
└── templates/
    ├── base.html             # Base template
    ├── index.html            # Landing page
    ├── login.html            # Login page
    ├── signup.html           # Registration page
    ├── court/                # Court templates
    │   ├── dashboard.html
    │   ├── manage_cases.html
    │   ├── schedule_hearings.html
    │   ├── view_users.html
    │   ├── share_info.html
    │   └── view_schedules.html
    ├── lawyer/               # Lawyer templates
    │   ├── dashboard.html
    │   ├── view_cases.html
    │   ├── upload_files.html
    │   ├── download_files.html
    │   ├── schedule_consultations.html
    │   └── court_info.html
    └── client/               # Client templates
        ├── dashboard.html
        ├── case_status.html
        ├── upload_documents.html
        ├── download_files.html
        ├── schedule_appointments.html
        └── hearing_dates.html
```

## Encryption Details

### Affine Cipher Implementation
The system uses an enhanced Affine Cipher with PBKDF2-SHA256 key derivation:

1. **Key Derivation**: PBKDF2-HMAC-SHA256 with 100,000 iterations
2. **Encryption Formula**: `E(x) = (a*x + b) mod m`
3. **Decryption Formula**: `D(y) = a^(-1) * (y - b) mod m`
4. **Character Range**: Printable ASCII (32-126)

### File Encryption
- Files are read as bytes
- Converted to base64
- Encrypted using Affine Cipher
- Stored with encryption salt
- Decrypted on download

### Message Encryption
- Optional encryption for court messages
- Uses same Affine Cipher system
- Transparent decryption on display

## Database Schema

### Users Table
```json
{
    "id": "unique_id",
    "username": "string",
    "email": "string",
    "password": "hashed_password",
    "role": "court|lawyer|client",
    "created_at": "ISO datetime"
}
```

### Cases Table
```json
{
    "id": "unique_id",
    "title": "string",
    "description": "string",
    "case_number": "string",
    "lawyer_id": "string",
    "client_id": "string",
    "status": "string",
    "created_at": "ISO datetime",
    "created_by": "court_user_id"
}
```

### Hearings Table
```json
{
    "id": "unique_id",
    "case_id": "string",
    "date": "YYYY-MM-DD",
    "time": "HH:MM",
    "location": "string",
    "judge": "string",
    "notes": "string",
    "created_at": "ISO datetime"
}
```

### Files Table
```json
{
    "id": "unique_id",
    "filename": "string",
    "case_id": "string",
    "encrypted_content": {
        "encrypted": "encrypted_string",
        "salt": "base64_salt"
    },
    "uploaded_by": "user_id",
    "uploader_name": "string",
    "description": "string",
    "timestamp": "ISO datetime"
}
```

### Messages Table
```json
{
    "id": "unique_id",
    "sender_id": "user_id",
    "sender_name": "string",
    "recipient_id": "user_id",
    "subject": "string",
    "content": "string or encrypted object",
    "is_encrypted": "boolean",
    "timestamp": "ISO datetime"
}
```

### Appointments Table
```json
{
    "id": "unique_id",
    "lawyer_id": "string",
    "lawyer_name": "string",
    "client_id": "string",
    "client_name": "string",
    "date": "YYYY-MM-DD",
    "time": "HH:MM",
    "purpose": "string",
    "status": "Requested|Scheduled|Completed",
    "created_at": "ISO datetime"
}
```

## UI/UX Features

### Design System
- **Typography**: Crimson Pro (display) + DM Sans (body)
- **Color Palette**: Justice Blue theme with gold accents
- **Responsive**: Mobile-first design approach
- **Animations**: Smooth transitions and hover effects
- **Accessibility**: High contrast ratios and semantic HTML

### Interactive Features
- Auto-dismissing alerts
- Modal dialogs
- Form validation
- Drag-and-drop file upload
- Search functionality
- Smooth scrolling
- Loading indicators
- Tooltips

### Visual Elements
- Gradient stat cards with hover effects
- Card-based layout
- Timeline views
- Calendar events
- Badge indicators
- Table sorting
- Responsive navigation

## API Endpoints

### Authentication
- `GET /` - Landing page
- `GET/POST /signup` - User registration
- `GET/POST /login` - User login
- `GET /logout` - User logout

### Court Routes
- `GET /court/dashboard` - Court dashboard
- `GET/POST /court/manage-cases` - Case management
- `GET/POST /court/schedule-hearings` - Hearing scheduling
- `GET /court/view-users` - User listing
- `GET/POST /court/share-info` - Send messages
- `GET /court/view-schedules` - Schedule overview

### Lawyer Routes
- `GET /lawyer/dashboard` - Lawyer dashboard
- `GET /lawyer/view-cases` - View assigned cases
- `GET/POST /lawyer/upload-files` - File upload
- `GET /lawyer/download-files` - File download
- `GET/POST /lawyer/schedule-consultations` - Consultation scheduling
- `GET /lawyer/court-info` - Court information

### Client Routes
- `GET /client/dashboard` - Client dashboard
- `GET /client/case-status` - Case details
- `GET/POST /client/upload-documents` - Document upload
- `GET /client/download-files` - File download
- `GET/POST /client/schedule-appointments` - Appointment requests
- `GET /client/hearing-dates` - Hearing schedule

### Utility Routes
- `GET /download/<file_id>` - Download and decrypt file
- `GET /api/case/<case_id>` - Get case details (JSON)

## Security Considerations

### Production Deployment
1. Change the `SECRET_KEY` in `app.py`
2. Use HTTPS for all communications
3. Implement rate limiting
4. Add CSRF protection
5. Use environment variables for sensitive data
6. Implement session timeout
7. Add audit logging
8. Regular security updates

### Password Policy
- Minimum 8 characters recommended
- Hashed using Werkzeug's secure methods
- Consider adding complexity requirements

### File Upload Security
- File size limited to 16MB
- Filename sanitization using `secure_filename`
- Files stored encrypted
- Access control based on user roles

## Testing

### Test User Creation
1. Register three users (one for each role)
2. Login as court admin
3. Create a case and assign lawyer/client
4. Schedule a hearing
5. Test file uploads and downloads
6. Test messaging system

### Encryption Testing
1. Upload a file as a lawyer
2. Check the database - content should be encrypted
3. Download the file - should decrypt properly
4. Send an encrypted message
5. Verify decryption on recipient's end

## Troubleshooting

### Common Issues

**Port already in use**
```bash
# Change port in app.py
app.run(debug=True, port=5001)
```

**Database not found**
- The database is auto-created on first run
- Check file permissions in the project directory

**File upload fails**
- Ensure `uploads/` directory exists
- Check file size (max 16MB)
- Verify form enctype is `multipart/form-data`

**Encryption errors**
- Check that salt is properly stored/retrieved
- Verify PBKDF2 iterations match
- Ensure consistent password usage

## Future Enhancements

- [ ] Email notifications
- [ ] Document versioning
- [ ] Advanced search and filters
- [ ] Calendar integration
- [ ] Video conferencing integration
- [ ] Mobile app
- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Backup and restore functionality
- [ ] Audit trail logging

## License

This project is created for educational purposes. Modify and use as needed.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Verify all dependencies are installed
4. Ensure Python 3.8+ is being used

## Credits

Developed using:
- Flask framework
- TinyDB for data persistence
- Custom CSS and JavaScript
- Modern web design principles

---

**Note**: This is a demonstration project. For production use, additional security hardening, testing, and compliance measures should be implemented based on your jurisdiction's legal requirements.
