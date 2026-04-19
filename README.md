# 🤖 DemoQA Web Automation

A Python-based web automation tool built with **Selenium** and **Tkinter** that automates login, form submission, and file download workflows on [DemoQA](https://demoqa.com) — a practice web application for QA testing.

---

## ✨ Features

- **Automated Login** — Authenticates to DemoQA using credentials stored securely in a `.env` file
- **Form Filling** — Automatically populates and submits the Text Box form with user details (full name, email, current and permanent address)
- **File Download** — Navigates to the Upload & Download section and triggers a file download
- **GUI Interface** — A clean Tkinter desktop interface for running the automation without touching the terminal

---

## 🖥️ GUI Preview

![GUI Preview](gui_preview.png)

---

## 📁 Project Structure

```
web_automation/
├── main.py                  # Core automation logic (WebAutomation class)
├── gui.py                   # Tkinter GUI frontend
├── env_test.py              # Utility to verify .env loading
├── testing.py               # Quick browser connectivity test
├── .env.example             # Template for environment variables
├── .gitignore               # Git ignore rules
├── sampleFile.jpeg          # Sample file used during testing
└── chromedriver-win64/
    └── chromedriver.exe     # ChromeDriver binary for Windows
```

---

## ⚙️ Prerequisites

- Python 3.8+
- Google Chrome browser (Windows)
- ChromeDriver matching your Chrome version (included for Windows in `chromedriver-win64/`)

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/web-automation.git
cd web-automation
```

### 2. Install Dependencies

```bash
pip install selenium python-dotenv
```

### 3. Configure Environment Variables

Copy the example file and fill in your DemoQA credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```env
USERNAME=your_demoqa_username
PASSWORD=your_demoqa_password
```

> 💡 Don't have a DemoQA account? Register for free at [demoqa.com/register](https://demoqa.com/register).

### 4. Run the Application

**GUI mode (recommended):**

```bash
python gui.py
```

**Headless / script mode:**

```bash
python main.py
```

---

## 🧪 Running Tests

To verify your ChromeDriver setup and browser connectivity:

```bash
python testing.py
```

To confirm your `.env` credentials are loading correctly:

```bash
python env_test.py
```

---

## 🔧 Configuration

| Variable   | Description                    |
|------------|--------------------------------|
| `USERNAME` | Your DemoQA login username     |
| `PASSWORD` | Your DemoQA login password     |

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

---

## 📦 Dependencies

| Package          | Purpose                              |
|------------------|--------------------------------------|
| `selenium`       | Browser automation                   |
| `python-dotenv`  | Load credentials from `.env` file    |
| `tkinter`        | Built-in GUI framework (stdlib)      |

---

## 🪟 Platform Support

This project is currently configured for **Windows** and uses the bundled `chromedriver-win64/chromedriver.exe`. For macOS or Linux, download the appropriate ChromeDriver from [googlechromelabs.github.io/chrome-for-testing](https://googlechromelabs.github.io/chrome-for-testing/) and update the `Service` path in `main.py`.

---

## 📄 License

This project is intended for educational and practice purposes using the DemoQA demo site.
