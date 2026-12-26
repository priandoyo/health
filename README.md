# Personal Health Assistant
### Python, Flask REST API, HTML/JavaScript, and Google Cloud Shell Workshop

A hands-on workshop for building, running, testing, and troubleshooting a web application using Python and Google Cloud Shell.

This project demonstrates how a browser-based frontend communicates with a Python backend through REST APIs. It also introduces virtual environments, dependency management, HTTP ports, JSON, browser developer tools, CORS, authentication, and Cloud Shell web preview.

**Workshop outcome:** Deploy a working web application with separate frontend and backend processes, test REST APIs independently, troubleshoot browser connectivity, and understand the infrastructure behind application deployment.

---

## 1. Application Overview

Personal Health Assistant provides three functions:

1. **Greeting** — accepts a name and returns a time-aware greeting using the `Asia/Jakarta` timezone.
2. **Age Calculator** — calculates age from a supplied birth year.
3. **Ideal Weight Calculator** — calculates a reference weight using BMI 22 and a supplied height in centimetres.

This application is designed as an educational programming and infrastructure demonstration.

The ideal-weight result is a mathematical reference, not a personalised medical recommendation.

### Application Screenshots

**Personal Health Assistant**

![Personal Health Assistant](health.jpg)

**Application Results**

![Personal Health Assistant Results](health-result.jpg)

---

## 2. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Runtime | Python 3 | Application runtime |
| Backend | Flask | HTTP server and REST API |
| CORS | Flask-CORS | Cross-origin response headers |
| Frontend | HTML | Browser interface |
| Frontend logic | JavaScript | Input processing and API requests |
| Data format | JSON | API request and response |
| Timezone | zoneinfo | Jakarta local time |
| Environment | Python venv | Dependency isolation |
| Hosting | Google Cloud Shell | Linux environment and web preview |

No database is required. Calculations are performed in memory.

---

## 3. Repository Structure

```text
health/
├── README.md
├── health.py
├── healthapi.py
├── index.html
├── health.jpg
└── health-result.jpg
```

| File | Description |
|---|---|
| `health.py` | Native Python application |
| `healthapi.py` | Flask backend exposing REST API endpoints |
| `index.html` | HTML/JavaScript frontend |
| `health.jpg` | Application screenshot |
| `health-result.jpg` | Application results screenshot |
| `README.md` | Workshop documentation |

This workshop focuses on `healthapi.py` and `index.html`.

`health.py` is a separate native Python implementation and is not required to run the REST API version.

---

## 4. Application Architecture

The application uses two independent processes:

- Flask backend on port **8080**.
- Python HTTP frontend server on port **8081**.

```text
                  USER BROWSER
                       |
                       |
             Google Cloud Shell
                       |
          +------------+------------+
          |                         |
          v                         v
     PORT 8081                 PORT 8080
     FRONTEND                  BACKEND
          |                         |
     Python HTTP                 Flask
       Server                    API
          |                         |
     index.html              healthapi.py
          |                         |
          |                   REST Endpoints
          |                         |
          |               /api/greeting
          |               /api/age
          |               /api/ideal-weight
          |               /api/health
          |                         |
          +------ HTTP / JSON ------+
```

### Request Flow

1. The browser requests the frontend through port 8081.
2. Python HTTP Server delivers `index.html`.
3. JavaScript identifies the corresponding API hostname on port 8080.
4. JavaScript sends HTTP POST requests containing JSON.
5. Flask receives and validates the input.
6. Python functions perform the calculations.
7. Flask returns JSON.
8. JavaScript displays the results in the browser.

### Why Two Ports?

The frontend and backend are separate processes with separate responsibilities.

This approach makes it possible to start, stop, test, and troubleshoot each component independently.

The browser treats different ports as different origins. Therefore, a frontend on port 8081 calling an API on port 8080 is a cross-origin request, even though both processes run in the same Cloud Shell environment.

---

## 5. Prerequisites

You need:

- Google account with Google Cloud Shell access.
- Web browser.
- Basic knowledge of Linux terminal commands.
- Basic Python, HTML, and JavaScript knowledge.

Google Cloud Shell provides the Linux environment and Python runtime.

---

## 6. Step-by-Step Installation

### Step 1. Open Google Cloud Shell

Open:

https://console.cloud.google.com/

Activate Cloud Shell using the terminal icon.

Check your current location:

```bash
pwd
```

Expected output:

```text
/home/username
```

### Step 2. Clone the Repository

```bash
git clone https://github.com/priandoyo/health.git
```

Git automatically creates a directory called `health`.

Enter the directory:

```bash
cd health
```

Check the files:

```bash
ls -l
```

### Step 3. Check Python

```bash
python3 --version
```

Check pip:

```bash
python3 -m pip --version
```

The workshop was tested using Python 3.12.

### Step 4. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Your terminal should display:

```text
(venv) username@cloudshell:~/health$
```

The `(venv)` prefix indicates that your virtual environment is active.

### Step 5. Install Dependencies

Install Flask:

```bash
python3 -m pip install flask flask-cors
```

Verify:

```bash
python3 -m pip show flask
python3 -m pip show flask-cors
```

The workshop environment used:

- Flask 3.1.3
- Flask-CORS 6.0.5

The `datetime` and `zoneinfo` modules are part of Python's standard library.

---

## 7. Deploy the Backend API

### Step 1. Start Flask

In the first terminal:

```bash
python3 healthapi.py
```

Expected output:

```text
================================
   PERSONAL HEALTH ASSISTANT API
================================
Running on port 8080

 * Serving Flask app 'healthapi'
 * Debug mode: off
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:8080
Press CTRL+C to quit
```

Keep this terminal running.

### Step 2. Test API Health

Open a second Cloud Shell terminal.

Run:

```bash
curl http://127.0.0.1:8080/api/health
```

Expected response:

```json
{
  "application": "Personal Health Assistant API",
  "status": "ok",
  "timezone": "Asia/Jakarta"
}
```

This confirms that the Flask API responds locally.

### Step 3. Test Greeting

```bash
curl -X POST http://127.0.0.1:8080/api/greeting \
-H "Content-Type: application/json" \
-d '{"name":"Anjar"}'
```

### Step 4. Test Age Calculator

```bash
curl -X POST http://127.0.0.1:8080/api/age \
-H "Content-Type: application/json" \
-d '{"year":1982}'
```

### Step 5. Test Ideal Weight

```bash
curl -X POST http://127.0.0.1:8080/api/ideal-weight \
-H "Content-Type: application/json" \
-d '{"height":163}'
```

Expected response:

```json
{
  "height_cm": 163.0,
  "reference_bmi": 22,
  "ideal_weight_kg": 58.5
}
```

These tests validate the backend independently of the frontend.

---

## 8. Deploy the Frontend

Keep the Flask API running in the first terminal.

Open a third terminal.

Enter the project directory:

```bash
cd ~/health
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

Start the Python HTTP server:

```bash
python3 -m http.server 8081 --bind 0.0.0.0
```

Expected output:

```text
Serving HTTP on 0.0.0.0 port 8081
```

Keep this terminal running.

### Open the application

In Google Cloud Shell:

1. Select Web Preview.
2. Select Preview on port 8081.
3. A new browser tab opens.
4. Personal Health Assistant should appear.

The URL will resemble:

```text
https://8081-<cloud-shell-instance>.cloudshell.dev/
```

Use the actual URL generated by your Cloud Shell environment.

---

## 9. REST API Reference

The Flask application provides four endpoints.

| Endpoint | Method | Description |
|---|---|---|
| `/api/health` | GET | Check API availability |
| `/api/greeting` | POST | Generate greeting |
| `/api/age` | POST | Calculate age |
| `/api/ideal-weight` | POST | Calculate reference weight |

### Greeting API

Input:

```json
{
  "name": "Anjar"
}
```

Output example:

```json
{
  "name": "Anjar",
  "greeting": "Hello Anjar, Good morning!",
  "current_time": "Saturday 26 December 08:34",
  "timezone": "Asia/Jakarta"
}
```

The greeting is determined by Jakarta local time:

- Before 12:00: Good morning.
- 12:00 to before 18:00: Good afternoon.
- From 18:00: Good night.

### Age API

Input:

```json
{
  "year": 1982
}
```

Output example in 2026:

```json
{
  "birth_year": 1982,
  "age": 44,
  "message": "You are 44 years old."
}
```

Note: this application calculates age using the current year minus the birth year. It does not check whether the birthday has occurred yet in the current year.

### Ideal Weight API

Input:

```json
{
  "height": 163
}
```

Output:

```json
{
  "height_cm": 163.0,
  "reference_bmi": 22,
  "ideal_weight_kg": 58.5
}
```

Formula:

```text
Height in metres = Height in centimetres / 100

Reference weight = 22 x Height in metres²
```

Example:

```text
Height = 163 cm

Height in metres = 163 / 100

Height in metres = 1.63

Reference weight = 22 x (1.63 x 1.63)

Reference weight = 58.5 kg
```

BMI 22 is a fixed reference value used for this programming exercise, not an individual medical target.

---

## 10. Understanding the Frontend and API Connection

The frontend uses JavaScript `fetch()` to communicate with Flask.

### Dynamic API Hostname

The frontend runs on port 8081, while the backend runs on port 8080.

The hostname is derived dynamically:

```javascript
const API_HOST = window.location.host.replace(
    /^8081-/,
    "8080-"
);

const API_URL =
    window.location.protocol + "//" + API_HOST;
```

For example:

```text
Frontend:
https://8081-example.cloudshell.dev

Backend:
https://8080-example.cloudshell.dev
```

This removes the need to hardcode the Cloud Shell hostname.

### Shared API Request Function

The frontend uses the following shared function:

```javascript
async function callAPI(endpoint, payload) {

    let response;

    try {
        response = await fetch(API_URL + endpoint, {
            method: "POST",

            credentials: "include",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(payload)
        });

    } catch (error) {
        throw new Error(
            "Cannot connect to API. Check whether port 8080 is running."
        );
    }

    const data = await response.json();

    if (!response.ok) {
        throw new Error(
            data.error || "API request failed."
        );
    }

    return data;
}
```

Important elements:

- `fetch()` sends the HTTP request.
- `method: "POST"` specifies the HTTP method.
- `credentials: "include"` includes applicable browser credentials, such as cookies.
- `Content-Type: application/json` identifies the request format.
- `JSON.stringify()` converts the JavaScript payload to JSON.
- `response.json()` parses the JSON response.
- `response.ok` checks the HTTP response status.

### Understanding credentials: include

During the deployment, the browser initially reported:

```text
Access to fetch ... has been blocked by CORS policy:
No 'Access-Control-Allow-Origin' header is present.

net::ERR_FAILED 302 (Found)
```

The API itself was working.

The local health endpoint returned JSON, and the external API health URL was also accessible.

However, JavaScript requests from port 8081 to port 8080 failed.

A browser POST request using:

```javascript
credentials: "include",
```

succeeded and returned the greeting JSON.

Adding the same option to the shared `callAPI()` function resolved the observed frontend connection issue.

**Technical lesson:** CORS and authentication are different mechanisms. The 302 response indicated a redirect, while the missing CORS response header was the browser-visible failure. Including credentials resolved the observed Cloud Shell preview request. It is not a universal CORS solution. Credentialed cross-origin requests still require compatible CORS response headers and browser cookie policies.

---

## 11. Troubleshooting

This section documents the actual troubleshooting process.

### Problem 1. Directory already exists

Check:

```bash
pwd
ls -la
```

If the repository is already cloned:

```bash
cd ~/health
```

Do not clone it into the same directory again.

### Problem 2. Flask module not found

Activate the environment:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
python3 -m pip install flask flask-cors
```

### Problem 3. Check whether port 8080 is listening

Run:

```bash
ss -ltnp | grep :8080
```

Expected output:

```text
LISTEN 0 128 0.0.0.0:8080 0.0.0.0:* users:(("python3",pid=12345,fd=3))
```

The important indicator is:

```text
LISTEN ... 0.0.0.0:8080
```

This confirms that a process is listening on port 8080.

### Problem 4. Check whether port 8081 is listening

```bash
ss -ltnp | grep :8081
```

Expected output should show Python listening on port 8081.

### Problem 5. Check both ports

```bash
ss -ltnp | grep -E ':8080|:8081'
```

Expected architecture:

| Port | Application |
|---|---|
| 8080 | Flask API |
| 8081 | Python HTTP server |

### Problem 6. API works locally but browser cannot connect

Use a layered troubleshooting approach.

**A. Test local API**

```bash
curl http://127.0.0.1:8080/api/health
```

**B. Check both ports**

```bash
ss -ltnp | grep -E ':8080|:8081'
```

**C. Open the external API URL**

Change the port prefix in your Cloud Shell preview hostname from 8081 to 8080 and add:

```text
/api/health
```

**D. Inspect generated API URL**

Open browser Developer Tools with F12, select Console, and execute:

```javascript
window.location.protocol + "//" +
window.location.host.replace(/^8081-/, "8080-")
```

**E. Test a direct POST request**

Using your actual Cloud Shell hostname:

```javascript
fetch("https://8080-YOUR-CLOUD-SHELL-HOST/api/greeting", {
    method: "POST",
    credentials: "include",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({name: "Anjar"})
})
.then(response => response.json())
.then(data => console.log("SUCCESS:", data))
.catch(error => console.error("FAILED:", error));
```

**F. Inspect Network and Console**

Look for:

- Request URL.
- HTTP status.
- Redirect response.
- CORS error.
- Request and response headers.

Do not assume every `Failed to fetch` message means Flask is stopped.

### Problem 7. Ideal weight seems incorrect

The input must be in centimetres.

For example:

```text
Input: 63

22 x 0.63 x 0.63

Result: 8.7 kg
```

Correct input:

```text
Input: 163

22 x 1.63 x 1.63

Result: 58.5 kg
```

The calculation was correct; the initial input was not the intended height.

---

## 12. Useful Diagnostic Commands

| Purpose | Command |
|---|---|
| Show directory | `pwd` |
| List files | `ls -l` |
| Check Python | `python3 --version` |
| Activate environment | `source venv/bin/activate` |
| Check Flask | `python3 -m pip show flask` |
| Check Flask-CORS | `python3 -m pip show flask-cors` |
| Start API | `python3 healthapi.py` |
| Start frontend | `python3 -m http.server 8081 --bind 0.0.0.0` |
| Check port 8080 | `ss -ltnp \| grep :8080` |
| Check port 8081 | `ss -ltnp \| grep :8081` |
| Check both ports | `ss -ltnp \| grep -E ':8080\|:8081'` |
| Test API | `curl http://127.0.0.1:8080/api/health` |

Stop a server using:

```text
Ctrl + C
```

Deactivate the virtual environment:

```bash
deactivate
```

---

## 13. Workshop Exercises

### Exercise 1. Python Environment

1. Check Python version.
2. Create a virtual environment.
3. Activate the environment.
4. Install Flask and Flask-CORS.
5. Verify installed packages.

**Learning objective:** Understand Python runtime and dependency management.

### Exercise 2. Backend API

1. Start Flask.
2. Check port 8080.
3. Call the health endpoint.
4. Test all three API endpoints.
5. Inspect JSON responses.

**Learning objective:** Understand HTTP, REST, endpoints, JSON, and backend validation.

### Exercise 3. Frontend

1. Start the Python HTTP server.
2. Open port 8081.
3. Inspect HTML elements.
4. Inspect JavaScript functions.
5. Submit data through the browser.

**Learning objective:** Understand frontend and backend integration.

### Exercise 4. Infrastructure Troubleshooting

1. Stop the Flask process.
2. Observe the frontend behaviour.
3. Restart Flask.
4. Check port 8080.
5. Check port 8081.
6. Test the API from curl.
7. Test the API from the browser.
8. Inspect CORS and authentication behaviour.

**Learning objective:** Understand how to isolate application, process, network, proxy, and browser-level problems.

### Exercise 5. Extend the Application

Possible improvements:

- Add a BMI calculator.
- Add input validation.
- Add birthday-aware age calculation.
- Add additional API endpoints.
- Improve HTML styling using CSS.
- Add automated API testing.
- Introduce a production WSGI server.

**Learning objective:** Extend an application while preserving separation of concerns.

---

## 14. Lessons Learned

### Lesson 1. Application functionality and infrastructure are different

The backend was functioning correctly, but the complete browser application initially failed.

A working Python function does not automatically mean that the complete application is accessible.

**Takeaway:** Test the application layer and infrastructure layer independently.

### Lesson 2. Listening port does not mean end-to-end connectivity

The command:

```bash
ss -ltnp | grep :8080
```

confirmed that Python was listening on port 8080.

However, it did not prove that browser requests would succeed.

**Takeaway:** Distinguish process availability, local connectivity, external accessibility, and browser connectivity.

### Lesson 3. Localhost and external preview are different

The local request:

```bash
curl http://127.0.0.1:8080/api/health
```

worked.

The browser used a Cloud Shell HTTPS preview URL.

These are different networking paths with different proxy and authentication behaviour.

**Takeaway:** A successful localhost test is necessary but insufficient for an externally accessed application.

### Lesson 4. Different ports create different browser origins

The frontend used port 8081 and the backend used port 8080.

Although they were hosted in the same Cloud Shell instance, the browser considered them different origins.

**Takeaway:** Understand the same-origin policy and CORS.

### Lesson 5. Authentication can affect application connectivity

The browser POST initially failed without credentials.

It succeeded with:

```javascript
credentials: "include",
```

This was the critical diagnostic finding.

**Takeaway:** Investigate browser authentication and proxy behaviour when an API works directly but fails through JavaScript.

### Lesson 6. Browser Developer Tools are infrastructure troubleshooting tools

The Console exposed the CORS error and HTTP 302 redirect.

The Network tab can reveal request URLs, response codes, headers, and redirects.

**Takeaway:** Developer Tools are useful for troubleshooting application integration, not only frontend coding.

### Lesson 7. Separate processes make troubleshooting easier

The application used two separate processes:

- Port 8080: Flask backend.
- Port 8081: HTML frontend.

Each could be independently started and tested.

**Takeaway:** Separation of concerns improves troubleshooting and observability.

### Lesson 8. Correct inputs matter

The ideal-weight function initially returned 8.7 kg because the input was 63 rather than 163.

The calculation was correct.

**Takeaway:** Validate units, assumptions, and input values before changing code.

### Lesson 9. Generic errors can hide the real problem

The frontend displayed:

```text
Cannot connect to API.
Check whether port 8080 is running.
```

The actual error was a browser CORS/authentication redirect problem.

**Takeaway:** Use detailed diagnostics rather than relying only on application-level error messages.

### Lesson 10. A workshop deployment is not production hosting

Flask's built-in development server and Python HTTP server are appropriate for this demonstration.

They are not a production hosting architecture.

**Takeaway:** Understand the difference between development, testing, and production deployment.

---

## 15. Security Considerations

This is an educational application.

- Flask development server is not intended for production.
- Cloud Shell preview access is tied to the authenticated environment.
- `credentials: "include"` sends applicable credentials and should only be used with trusted endpoints.
- Credentialed cross-origin requests require compatible server-side CORS configuration.
- The current `CORS(app)` configuration is permissive and intended for learning.
- Production deployments should restrict allowed origins.
- Production deployments should use an appropriate WSGI server.
- Do not expose sensitive personal or health data through this demonstration.
- Ideal weight is a mathematical reference, not medical advice.

---

## 16. Further Learning

Suggested next topics:

1. Python functions and modules.
2. Python virtual environments.
3. Flask application development.
4. REST API design.
5. HTTP methods and status codes.
6. JSON request and response.
7. JavaScript asynchronous functions and fetch.
8. CORS and same-origin policy.
9. Cookies and authentication.
10. Reverse proxies.
11. Linux process and port management.
12. Production deployment using Gunicorn.
13. Docker containerisation.
14. Logging and monitoring.
15. Automated API testing.

---

## 17. Quick Start

**Terminal 1 — Backend**

```bash
cd ~/health
python3 -m venv venv
source venv/bin/activate
python3 -m pip install flask flask-cors
python3 healthapi.py
```

**Terminal 2 — Frontend**

```bash
cd ~/health
source venv/bin/activate
python3 -m http.server 8081 --bind 0.0.0.0
```

**Terminal 3 — API test**

```bash
curl http://127.0.0.1:8080/api/health
```

Then open:

**Google Cloud Shell → Web Preview → Preview on port 8081**

Both server processes must remain running.

---

## 18. Conclusion

Personal Health Assistant demonstrates the complete process of building and deploying a browser-based application:

- Develop Python functions.
- Expose functionality through Flask REST APIs.
- Exchange data using JSON.
- Build an HTML and JavaScript frontend.
- Run separate frontend and backend processes.
- Deploy through Google Cloud Shell.
- Troubleshoot application, port, proxy, authentication, and CORS issues.

The most important lesson is that application functionality, process availability, network reachability, authentication, and browser security are distinct concerns.

A systematic approach to testing each layer makes infrastructure troubleshooting much more effective.

**Repository:** https://github.com/priandoyo/health
