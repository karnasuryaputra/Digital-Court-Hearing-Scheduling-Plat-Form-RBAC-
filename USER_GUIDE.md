# Digital Court Hearing Scheduling Platform - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Court Administrator Guide](#court-administrator-guide)
3. [Lawyer Guide](#lawyer-guide)
4. [Client Guide](#client-guide)
5. [Security & Encryption](#security--encryption)
6. [Frequently Asked Questions](#frequently-asked-questions)

---

## Getting Started

### Creating Your Account

1. **Navigate to the Platform**
   - Open your web browser
   - Go to `http://localhost:5000`
   - You'll see the landing page with platform features

2. **Sign Up**
   - Click "Get Started" or "Create Account"
   - Fill in your details:
     - **Full Name**: Your complete legal name
     - **Email**: Valid email address (used for login)
     - **Password**: Secure password (minimum 6 characters)
     - **Role**: Select your role (Court, Lawyer, or Client)
   - Click "Create Account"

3. **Login**
   - After successful registration, you'll be redirected to login
   - Enter your email and password
   - Click "Sign In"
   - You'll be redirected to your role-specific dashboard

---

## Court Administrator Guide

### Dashboard Overview
The court dashboard provides:
- Total registered lawyers and clients
- Active cases count
- Scheduled hearings count
- Recent cases list
- Upcoming hearings timeline

### Managing Cases

#### Creating a New Case
1. Click **"Manage Cases"** in the navigation menu
2. Scroll to the "Create New Case" section
3. Fill in case details:
   - **Case Number**: Unique identifier (e.g., CASE-2026-001)
   - **Case Title**: Brief descriptive title
   - **Case Description**: Detailed information about the case
   - **Assign Lawyer**: Select from registered lawyers
   - **Assign Client**: Select from registered clients
4. Click **"Create Case"**
5. Success message will confirm case creation

#### Viewing Existing Cases
- Scroll down to see all cases in a table format
- View case number, title, assigned lawyer/client, status, and creation date

### Scheduling Hearings

1. Click **"Schedule Hearings"** in the navigation menu
2. Fill in hearing details:
   - **Select Case**: Choose from existing cases
   - **Hearing Date**: Pick date from calendar
   - **Hearing Time**: Select time
   - **Court Location**: Enter courtroom or building
   - **Presiding Judge**: Enter judge's name
   - **Additional Notes**: Any special instructions (optional)
3. Click **"Schedule Hearing"**
4. Hearing appears in the scheduled hearings table

### Viewing Users

1. Click **"View Users"** in navigation
2. View two sections:
   - **Lawyers**: All registered lawyers with ID, name, email, registration date
   - **Clients**: All registered clients with same details

### Sharing Information

#### Sending Messages
1. Click **"Share Info"** in navigation
2. Select recipient:
   - Choose from dropdown (grouped by Lawyers and Clients)
3. Type your message
4. Choose encryption:
   - ✅ Check "Encrypt this message" for sensitive information
   - ⬜ Uncheck for regular communications
5. Click **"Send Message"**

**Encryption Recommendations:**
- Use encryption for: Legal strategies, sensitive case details, confidential information
- Regular messages for: Scheduling confirmations, general updates

### Viewing Schedules

1. Click **"Schedules"** in navigation
2. View comprehensive overview:
   - **Court Hearings**: Timeline view of all hearings
   - **Lawyer-Client Appointments**: Table of all scheduled consultations

---

## Lawyer Guide

### Dashboard Overview
Your lawyer dashboard shows:
- Active cases assigned to you
- Uploaded files count
- Upcoming hearings count
- Messages from court count
- Quick access to all assigned cases
- Timeline of upcoming hearings

### Viewing Your Cases

1. Click **"My Cases"** in navigation
2. View detailed information for each case:
   - Case number and title
   - Full description
   - Status badge
   - Creation date
   - Client ID

### Uploading Files

1. Click **"Upload Files"** in navigation
2. Fill in upload form:
   - **Select Case**: Choose which case the file belongs to
   - **File Description**: Brief description of the document
   - **Select File**: Click the upload area to choose file
3. Choose encryption:
   - ✅ Recommended: Keep "Encrypt this file" checked for legal documents
   - ⬜ Uncheck only for non-sensitive files
4. Click **"Upload File"**

**File Upload Tips:**
- Maximum file size: 16MB
- Encrypted files are secure but require decryption to view
- Add descriptive names to help identify files later

### Downloading Files

1. Click **"Files"** in navigation
2. View all your uploaded files in a table
3. See:
   - Filename and case number
   - Description and encryption status
   - Upload date
4. Click **"Download"** button to get the file
5. Encrypted files are automatically decrypted during download

### Scheduling Consultations

1. Click **"Consultations"** in navigation
2. Fill in appointment form:
   - **Select Client**: Choose from your assigned clients
   - **Appointment Date**: Pick date
   - **Appointment Time**: Select time
   - **Consultation Purpose**: Describe the meeting purpose
3. Click **"Schedule Consultation"**
4. View all scheduled consultations in the table below

### Viewing Court Information

1. Click **"Court Info"** in navigation
2. View two sections:
   - **Hearing Schedules**: All hearings for your cases
   - **Messages from Court**: Communications from court administration
3. Encrypted messages are automatically decrypted for viewing

---

## Client Guide

### Dashboard Overview
Your client dashboard displays:
- Your cases count
- Documents uploaded
- Scheduled appointments count
- Table of all your cases
- Upcoming appointments schedule

### Tracking Case Status

1. Click **"Case Status"** in navigation
2. View detailed information for each of your cases:
   - Case number and title
   - Complete description
   - Status and creation date
   - Lawyer ID
   - Associated hearings with dates, times, locations, and judges

### Uploading Documents

1. Click **"Upload Docs"** in navigation
2. Fill in upload form:
   - **Select Case**: Choose relevant case
   - **File Description**: Describe the document
   - **Select File**: Click upload area to choose file
3. Click **"Upload Document"**

**Important Notes:**
- All client documents are automatically encrypted for security
- You cannot disable encryption (for your protection)
- Files are encrypted using military-grade encryption

### Downloading Files

1. Click **"Files"** in navigation
2. View all case-related files
3. See:
   - Filename and case number
   - Description and encryption status
   - Upload date and uploader
4. Click **"Download"** to get files
5. Files are automatically decrypted during download

### Scheduling Appointments

1. Click **"Appointments"** in navigation
2. Fill in appointment request:
   - **Select Lawyer**: Choose your assigned lawyer
   - **Preferred Date**: Pick your preferred date
   - **Preferred Time**: Select time
   - **Purpose of Consultation**: Describe what you want to discuss
3. Click **"Request Appointment"**
4. Status shows as "Requested" until lawyer confirms

**Appointment Tips:**
- Be specific about consultation purpose
- Request appointments at least 48 hours in advance
- Check your appointments table regularly for status updates

### Viewing Hearing Dates

1. Click **"Hearings"** in navigation
2. View timeline of all scheduled hearings
3. See:
   - Case number
   - Date and time
   - Court location
   - Presiding judge
   - Important notes from court

**Hearing Reminders:**
- Arrive 15 minutes early
- Bring necessary documents and identification
- Note any special instructions in the notes field

---

## Security & Encryption

### How Encryption Works

The platform uses **Affine Cipher with PBKDF2-SHA256** encryption:

1. **PBKDF2**: Password-Based Key Derivation Function 2
   - Uses SHA-256 hashing algorithm
   - Generates encryption keys from passwords
   - 100,000 iterations for security

2. **Affine Cipher**: Mathematical encryption method
   - Transforms text using modular arithmetic
   - Requires key for encryption/decryption
   - Files are encoded in base64 for storage

### What Gets Encrypted?

**Automatically Encrypted:**
- All client-uploaded documents (100%)
- Client personal information

**Optionally Encrypted:**
- Lawyer-uploaded files (checkbox option)
- Court messages to lawyers/clients (checkbox option)

**Never Encrypted:**
- Case numbers and titles
- User names and emails
- Hearing schedules
- Appointment times/dates

### Best Practices

1. **For Court Administrators:**
   - Encrypt sensitive legal communications
   - Use plain text for scheduling updates
   - Encrypt strategic case information

2. **For Lawyers:**
   - Always encrypt legal strategy documents
   - Encrypt client-sensitive information
   - Use plain text for general correspondence

3. **For Clients:**
   - All your documents are encrypted (no action needed)
   - Download files to your secure personal device
   - Delete downloaded files after viewing if highly sensitive

### Password Security

- Use strong passwords (mix of letters, numbers, symbols)
- Never share your password
- Different password from other sites
- Change password if compromised
- Passwords are hashed (not stored in plain text)

---

## Frequently Asked Questions

### General Questions

**Q: What browsers are supported?**
A: All modern browsers - Chrome, Firefox, Safari, Edge (latest versions)

**Q: Is the platform mobile-friendly?**
A: Yes, the responsive design works on phones and tablets

**Q: Can I change my role after registration?**
A: No, roles are permanent. Create a new account if needed.

**Q: How do I reset my password?**
A: Currently, contact the administrator. (Feature for future versions)

### For Court Administrators

**Q: Can I delete cases?**
A: Not in current version. Cases remain for record-keeping.

**Q: How many lawyers/clients can I register?**
A: Unlimited within system resources.

**Q: Can I edit a hearing after scheduling?**
A: Not currently. Schedule a new hearing if changes needed.

**Q: Can I see lawyer-client communications?**
A: No, those are private between lawyer and client.

### For Lawyers

**Q: Can I upload files larger than 16MB?**
A: No, 16MB is the maximum file size limit.

**Q: Can clients see all my files?**
A: Clients only see files for cases they're involved in.

**Q: How do I confirm client appointment requests?**
A: Current version shows requests; confirmation feature in development.

**Q: Can I be assigned to multiple cases?**
A: Yes, unlimited cases can be assigned to one lawyer.

### For Clients

**Q: Why are my files automatically encrypted?**
A: For maximum security of your sensitive legal documents.

**Q: Can I upload files to any case?**
A: Only cases you're assigned to appear in the dropdown.

**Q: Can I message my lawyer directly?**
A: Not in current version. Use appointment requests for communication.

**Q: Who can see my documents?**
A: Only you, your assigned lawyer, and court administrators.

### Technical Questions

**Q: Where is my data stored?**
A: Locally in a TinyDB JSON database (court_database.json)

**Q: Is my data backed up?**
A: Not automatically. Backup court_database.json file regularly.

**Q: Can I export my case data?**
A: Not built-in currently. Access database file directly if needed.

**Q: What if I accidentally close the browser?**
A: Your session is saved. Just log back in.

**Q: Why can't I download a file?**
A: Check file encryption status. Some files may require special permissions.

---

## Getting Help

### Error Messages

**"Invalid email or password"**
- Check email spelling
- Verify caps lock is off
- Try password reset (contact admin)

**"No file selected"**
- Ensure you clicked the upload area and chose a file
- Verify file exists and is accessible

**"Access denied"**
- You're trying to access a page for a different role
- Log in with correct account

**"File too large"**
- Maximum 16MB per file
- Compress or split large files

### Contact & Support

For technical issues:
1. Check this user guide
2. Review README.md file
3. Check system requirements
4. Verify internet connection
5. Clear browser cache
6. Try different browser

---

## Tips for Success

### Court Administrators
✓ Create cases before scheduling hearings  
✓ Keep case numbers consistent and organized  
✓ Use encrypted messages for sensitive information  
✓ Regularly review user registrations  
✓ Maintain organized hearing schedules  

### Lawyers
✓ Check dashboard daily for updates  
✓ Upload case files promptly  
✓ Encrypt sensitive legal documents  
✓ Schedule consultations in advance  
✓ Review court messages regularly  

### Clients
✓ Upload documents as soon as available  
✓ Check hearing dates frequently  
✓ Request appointments early  
✓ Keep track of case status  
✓ Note important hearing information  

---

**Platform Version**: 1.0.0  
**Last Updated**: February 2026  
**For**: Digital Court Hearing Scheduling Platform
