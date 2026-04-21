# 🚀 QUICK START GUIDE

## Get Your Court Platform Running in 5 Minutes!

### Step 1: Install Dependencies
```bash
cd court_platform
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

### Step 4: Create Test Users

#### Register Court Administrator
1. Click "Sign Up"
2. Name: Court Admin
3. Email: court@example.com
4. Password: court123
5. Role: Court Administrator

#### Register Lawyer
1. Name: John Lawyer
2. Email: lawyer@example.com
3. Password: lawyer123
4. Role: Lawyer

#### Register Client
1. Name: Jane Client
2. Email: client@example.com
3. Password: client123
4. Role: Client

### Step 5: Test the System

#### As Court Administrator (court@example.com)
1. Login and go to Dashboard
2. Create a new case:
   - Case Number: CASE-2025-001
   - Title: Sample Legal Case
   - Assign Lawyer and Client
3. Schedule a hearing:
   - Select the case
   - Pick a date and time
   - Add location and judge

#### As Lawyer (lawyer@example.com)
1. Login and view assigned cases
2. Upload an encrypted file to a case
3. Schedule a consultation with the client
4. Check court information

#### As Client (client@example.com)
1. Login and view case status
2. Upload a document to your case
3. Request an appointment with your lawyer
4. View hearing dates

## 🎨 Features to Explore

### Encryption
- Upload a file - it's automatically encrypted
- Send an encrypted message from court
- Download a file - automatic decryption

### Role-Based Access
- Try accessing court routes as a lawyer (access denied!)
- Each role sees only their relevant data
- Secure and isolated workflows

### UI/UX
- Hover over cards for smooth animations
- Drag and drop files for upload
- Auto-dismissing notifications
- Responsive design - try on mobile!

## 📊 Sample Workflow

1. **Court Admin** creates case → assigns lawyer & client
2. **Court Admin** schedules hearing → date, time, location
3. **Lawyer** views case → uploads legal documents (encrypted)
4. **Client** views case status → sees hearing date
5. **Client** uploads supporting docs → encrypted automatically
6. **Lawyer** downloads client docs → decrypts automatically
7. **Court Admin** sends encrypted message → both parties receive
8. **Client** requests appointment → lawyer can schedule
9. **Everyone** tracks progress via dashboards

## 🔒 Security Features

- **Passwords**: Hashed using Werkzeug
- **Files**: Encrypted with Affine Cipher + PBKDF2-SHA256
- **Messages**: Optional encryption with same system
- **Access**: Strict role-based control
- **Sessions**: Flask-Login management

## 💡 Tips

1. **File Upload**: Max 16MB per file
2. **Encryption**: All files auto-encrypted, no action needed
3. **Messages**: Choose encrypted for sensitive info
4. **Search**: Use search box in tables for quick filtering
5. **Mobile**: Fully responsive, works on all devices

## 🎯 Key URLs

- Landing: http://localhost:5000/
- Login: http://localhost:5000/login
- Signup: http://localhost:5000/signup
- Court Dashboard: http://localhost:5000/court/dashboard
- Lawyer Dashboard: http://localhost:5000/lawyer/dashboard
- Client Dashboard: http://localhost:5000/client/dashboard

## 🛠️ Customization

### Change Colors
Edit `/static/css/style.css` - look for CSS variables:
```css
:root {
    --primary-color: #1a365d;  /* Change this */
    --accent-color: #d4af37;   /* And this */
}
```

### Change Port
Edit `app.py`:
```python
app.run(debug=True, port=5001)  # Change port here
```

### Change Secret Key
Edit `app.py`:
```python
app.config['SECRET_KEY'] = 'your-new-secret-key'
```

## ⚠️ Important Notes

- This is a demo project - enhance security for production
- Database is auto-created as `court_system.json`
- Files stored in `uploads/` directory
- All data persists between sessions

## 🆘 Need Help?

Check `README.md` for:
- Complete documentation
- API endpoints
- Database schema
- Security guidelines
- Troubleshooting tips

---

**Happy Testing! ⚖️**
