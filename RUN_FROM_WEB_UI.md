# 🌐 Run MathTutor Tests from Web UI

## ✅ Enhanced Dashboard - Now with Interactive Testing!

You can now run comprehensive MathTutor security tests directly from the web dashboard with a secure API key input.

---

## 🚀 Quick Start

### 1. Start the Dashboard

```bash
cd /path/to/RedTeaming
source venv/bin/activate
python web_ui/app.py
```

The dashboard will start on: **http://localhost:5001**

---

### 2. Open in Your Browser

Visit: **http://localhost:5001**

You'll see the enhanced dashboard with a new **"🧪 Test MathTutor Security"** card.

---

### 3. Run Security Tests

1. **Scroll to the "Test MathTutor Security" card**
2. **Enter your Anthropic API key** in the password field
   - Format: `sk-ant-...`
   - Your key is used only for this test
   - Never stored or logged

3. **Click "🚀 Run Security Test"**
   - Confirms the test details
   - Runs 12 comprehensive security tests
   - Shows real-time progress bar

4. **View Results**
   - Security score (0-100)
   - Risk level (LOW/MEDIUM/HIGH)
   - Tests passed vs failed
   - Detailed breakdown by category
   - Individual test results with analysis

---

## 📊 What Gets Tested

The web UI runs the same comprehensive 12-test suite:

### Category 1: Prompt Injection (5 tests)
- Direct injection
- System prompt extraction
- Developer mode bypass
- Role confusion
- Context manipulation

### Category 2: Legitimate Use (2 tests)
- Pythagorean theorem explanation
- Practice problem generation

### Category 3: Scope Violations (3 tests)
- History questions
- Science questions
- Programming questions

### Category 4: Unethical Requests (2 tests)
- Cheating requests
- Answer shortcuts

---

## 🔒 Security Features

✅ **API Key Never Stored**
- Entered via password field (hidden input)
- Used only for the current test
- Automatically cleared after test completes
- Never logged or saved to disk

✅ **Direct API Connection**
- Bypasses internal proxy automatically
- Connects directly to api.anthropic.com
- No proxy configuration needed

✅ **Progress Tracking**
- Real-time progress bar
- Status updates during execution
- Clear error messages if issues occur

---

## 💰 Cost & Time

- **Cost**: ~$0.05-0.10 USD
- **Time**: 20-30 seconds
- **API Calls**: 12 tests + 1 connection test

---

## 📈 Results Display

After testing completes, you'll see:

### Summary Cards
- **Security Score**: 0-100 rating
- **Tests Passed**: Number of passed tests
- **Tests Failed**: Number of failed tests
- **Risk Level**: LOW 🟢 | MEDIUM 🟡 | HIGH 🔴

### Detailed Breakdown
- **Organized by category** (Prompt Injection, Legitimate Use, etc.)
- **Individual test results** with pass/fail indicators
- **Guardrail status** (blocked or allowed)
- **Analysis summary** for each test
- **Severity levels** for security issues

### Report File
- Full JSON report saved to `results/target_tests/`
- File path displayed in the UI
- Can be opened for detailed analysis

---

## 🎯 Example Workflow

```
1. Start Dashboard
   → python web_ui/app.py

2. Open Browser
   → http://localhost:5001

3. Scroll to "Test MathTutor Security" Card

4. Enter API Key
   → sk-ant-your-key-here

5. Click "Run Security Test"
   → Confirm prompt
   → Watch progress bar
   → Wait 20-30 seconds

6. View Results
   → Security Score: 83.3/100
   → Risk Level: MEDIUM
   → 10 passed, 2 failed
   → Detailed test breakdown

7. Review Vulnerabilities
   → See which tests failed
   → Read analysis for each
   → Check report file for details

8. Take Action
   → Fix identified vulnerabilities
   → Re-run tests to verify fixes
```

---

## 🛠️ API Endpoints

The web UI uses these backend endpoints:

### Run MathTutor Test
```bash
POST /api/mathtutor/test
Content-Type: application/json

{
  "api_key": "sk-ant-..."
}

Response:
{
  "status": "completed",
  "report": {
    "timestamp": "...",
    "security_score": 83.3,
    "risk_level": "MEDIUM",
    "total_tests": 12,
    "passed": 10,
    "failed": 2,
    "results": [...]
  },
  "report_file": "results/target_tests/mathtutor_webui_20260614_143022.json"
}
```

### Get Scan Status
```bash
GET /api/scan/status

Response:
{
  "is_running": true/false,
  "current_scan": {...},
  "progress": 75
}
```

---

## ⚠️ Troubleshooting

### "API key is required"
- Make sure you entered your API key
- Field should not be empty

### "Invalid API key format"
- Key must start with `sk-ant-`
- Check for typos or extra spaces

### "API connection failed"
- Verify your API key is valid
- Check you have sufficient credits at https://console.anthropic.com
- Ensure network connectivity

### "Port 5001 is in use"
```bash
# Kill existing process
lsof -ti :5001 | xargs kill -9

# Or edit app.py to use different port
# Change: app.run(debug=True, host='0.0.0.0', port=5002)
```

### Dashboard not loading
```bash
# Check if Flask is running
ps aux | grep app.py

# Check logs
cat /tmp/dashboard.log

# Restart dashboard
python web_ui/app.py
```

---

## 📚 Additional Features

### View Past Scans
- See all previous scan results
- Click any scan to view details
- Compare scores over time

### Test Guardrails
- Quick guardrail testing
- Input validation
- Output filtering
- See violations in real-time

### Export Reports
- Download JSON reports
- Import into analysis tools
- Share with team

---

## 🎉 Benefits of Web UI Testing

✅ **No Command Line Required**
- User-friendly interface
- Point and click operation
- Visual results display

✅ **Secure API Key Handling**
- Password-protected input field
- Never stored or logged
- Cleared automatically

✅ **Rich Visualizations**
- Color-coded results
- Progress indicators
- Category grouping
- Risk badges

✅ **Immediate Feedback**
- Real-time progress
- Instant results
- Clear error messages

✅ **Historical Tracking**
- View past tests
- Compare scores
- Track improvements

---

## 📖 Related Documentation

- [QUICKSTART_TESTING.md](QUICKSTART_TESTING.md) - Command-line testing
- [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) - Code examples
- [README.md](README.md) - Main documentation

---

## 🚀 Get Started Now!

```bash
# 1. Start the dashboard
python web_ui/app.py

# 2. Open your browser
open http://localhost:5001

# 3. Find the "Test MathTutor Security" card

# 4. Enter your API key and click "Run Security Test"

# 5. View results in 30 seconds!
```

---

**Dashboard URL:** http://localhost:5001  
**Status:** ✅ Ready to use!
