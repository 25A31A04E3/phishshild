PHISHSHIELD - LOCAL DEMONSTRATION PROTOTYPE

REQUIREMENTS
- Python 3.10 or newer
- VS Code (recommended)
- A modern web browser

SETUP
1. Extract the PhishShield folder.
2. Open the folder in VS Code.
3. Open Terminal > New Terminal.
4. (Optional but recommended) create a virtual environment:

   Windows:
   py -m venv .venv
   .venv\Scripts\activate

5. Install dependencies:

   py -m pip install -r requirements.txt

6. Start the app:

   py app.py

7. Open http://127.0.0.1:5000 in your browser.

DEMO TESTS
URL scanner:
- https://example.com
- http://192.0.2.10/login

Email scanner:
- URGENT! Verify your account password immediately.
- Hello, your meeting is scheduled for tomorrow.

IMPORTANT LIMITATIONS
- This is a rule-based educational demonstration, not a trained AI/ML model.
- It does not open websites, check live reputation, or verify sender identity.
- "No obvious warning signs" does not mean safe.
- Use fictional/sample content only. Never paste passwords, OTPs, or private emails.
- Flask debug mode is for local development only. Do not deploy it publicly as-is.
