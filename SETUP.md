# BrightLearn Static Renderer - Setup Guide

Complete step-by-step guide to set up and run the BrightLearn Static Book Renderer.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Installation](#installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Testing the Output](#testing-the-output)
6. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.12+** - [Download Python](https://www.python.org/downloads/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **Web Browser** - Chrome, Firefox, Brave, or any modern browser

---

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/liamscott324/vibe-book-static-renderer.git
cd vibe-book-static-renderer
```

### Step 2: Create Virtual Environment

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

You should see output similar to:
```
Successfully installed jinja2-3.1.3 watchdog-4.0.0 httpx-0.27.0 pydantic-2.6.4 python-dotenv-1.0.1 json-repair-0.25.2
```

---

## Configuration

### Step 4: Set Up Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit the `.env` file with your LLM API credentials:

```bash
nano .env  # or use your preferred editor
```

**Recommended Configuration (DeepInfra):**

```env
LLM_PROVIDER=openai-compatible
LLM_BASE_URL=https://api.deepinfra.com/v1/openai
LLM_API_KEY=your_deepinfra_api_key_here
LLM_MODEL=Qwen/Qwen3-14B
LLM_TEMPERATURE=0.1
LLM_MAX_TOKENS=4096
LLM_TIMEOUT_SECONDS=300
LLM_MAX_RETRIES=5
```

**Alternative Configuration (Local LLM):**

```env
LLM_PROVIDER=openai-compatible
LLM_BASE_URL=http://10.0.168.92:8003/v1
LLM_API_KEY=your_api_key_here
LLM_MODEL=unsloth/Qwen2.5-14B-bnb-4bit
LLM_TEMPERATURE=0.1
LLM_MAX_TOKENS=4096
LLM_TIMEOUT_SECONDS=300
LLM_MAX_RETRIES=5
```

**Important:** Replace `your_deepinfra_api_key_here` with your actual API key.

---

## Running the Application

There are two ways to run the application:

### Method 1: Manual Processing (One-Time)

Process a single JSON file on demand.

**Command:**

```bash
./venv/bin/python -m src.main --input path/to/your/file.json
```

**Example:**

```bash
./venv/bin/python -m src.main --input brightlearn_books.json
```

**Expected Output:**

```
INFO     | Processing file: brightlearn_books.json
INFO     | Loading JSON from: brightlearn_books.json
INFO     | Successfully loaded 5 books from brightlearn_books.json
INFO     | Starting render for dataset: brightlearn_books
INFO     | Generated site index: .../rendered/brightlearn_books/index.html
INFO     | Rendering book: The Big Toe Dilemma...
INFO     | Successfully translated book_id=a506f692-ec32-4154-8220-92df17c18cb9
INFO     | Rendering book: The Hadron Collider Antimatter
INFO     | Successfully translated book_id=1e6cfabd-94a3-4714-b782-4e9a7e8ccab3
...
INFO     | Render complete. Output: .../rendered/brightlearn_books
INFO     | Successfully rendered 5 books to rendered/brightlearn_books/

✅ Render complete! Open in browser with:
   xdg-open /home/hello/Documents/Vibe_Test/vibe-book-static-renderer/rendered/brightlearn_books/index.html
```

**What happens:**
- ✅ Loads and validates the JSON file
- ✅ Translates book descriptions to Spanish, French, and German using LLM
- ✅ Generates static HTML pages for all books, chapters, and sections
- ✅ Copies CSS and JavaScript assets
- ✅ Saves translations to cache for future use

---

### Method 2: Batch Watcher (Automatic)

Monitor a folder and automatically process new JSON files.

**Command:**

```bash
./venv/bin/python -m src.watcher
```

**Expected Output:**

```
INFO     | Starting file watcher on: /home/hello/Documents/Vibe_Test/vibe-book-static-renderer/batch-process
INFO     | Watching for .json files...
INFO     | Press Ctrl+C to stop
```

**How to use:**

1. **Start the watcher** in one terminal:
   ```bash
   ./venv/bin/python -m src.watcher
   ```

2. **Copy JSON files** to the `batch-process/` folder in another terminal:
   ```bash
   cp brightlearn_books.json batch-process/
   ```

3. **Watch the automatic processing:**
   ```
   INFO     | New file detected: brightlearn_books.json
   INFO     | Waiting for file to be fully written...
   INFO     | File ready, processing: brightlearn_books.json
   INFO     | Processing file: batch-process/brightlearn_books.json
   INFO     | Successfully loaded 5 books from brightlearn_books.json
   ...
   INFO     | Successfully rendered 5 books to rendered/brightlearn_books/
   
   ✅ Render complete! Open in browser with:
      xdg-open /home/hello/Documents/Vibe_Test/vibe-book-static-renderer/rendered/brightlearn_books/index.html
   ```

4. **Stop the watcher** when done:
   ```
   Press Ctrl+C
   ```

**What happens:**
- 🔍 Monitors `batch-process/` folder continuously
- ⏳ Waits for files to be fully written (handles Windows file locking)
- 🔄 Automatically processes each new `.json` file
- 📁 Generates output to `rendered/<filename>/`
- ♻️ Keeps watching for more files

---

## Testing the Output

### Step 5: Open Generated Site in Browser

After successful rendering, you'll see a message like:

```
✅ Render complete! Open in browser with:
   xdg-open /home/hello/Documents/Vibe_Test/vibe-book-static-renderer/rendered/brightlearn_books/index.html
```

**Copy and run the command:**

**On Linux:**
```bash
xdg-open rendered/brightlearn_books/index.html
```

**On Mac:**
```bash
open rendered/brightlearn_books/index.html
```

**On Windows:**
```powershell
start rendered/brightlearn_books/index.html
```

**Or manually:**
- Navigate to the `rendered/brightlearn_books/` folder
- Double-click `index.html`

### Step 6: Test Language Switcher

1. **Open any book detail page** by clicking on a book card
2. **Look for the language switcher** with flag icons:
   - 🇬🇧 **English** - Original text
   - 🇪🇸 **Spanish** - Spanish translation
   - 🇫🇷 **French** - French translation
   - 🇩🇪 **German** - German translation
3. **Click each flag** to see the description change language
4. **Verify translations** are different from English

### Step 7: Test Navigation

- ✅ Click on books from the home page
- ✅ Navigate through chapters
- ✅ Browse sections
- ✅ Use breadcrumb navigation
- ✅ Test previous/next buttons
- ✅ Check related books links

---

## Folder Structure After Setup

```
vibe-book-static-renderer/
├── batch-process/          # Drop JSON files here for auto-processing
│   └── .gitkeep
├── rendered/               # Generated static sites appear here
│   ├── brightlearn_books/
│   │   ├── index.html
│   │   ├── assets/
│   │   └── books/
│   └── .gitkeep
├── logs/                   # Application logs and translation cache
│   ├── app_20260517.log
│   ├── translation_cache.json
│   └── .gitkeep
├── src/                    # Source code
├── venv/                   # Virtual environment (created during setup)
├── .env                    # Your configuration (created from .env.example)
├── requirements.txt
├── README.md
└── SETUP.md               # This file
```

---

## Quick Reference Commands

### One-Time Processing

```bash
# Activate virtual environment
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\Activate.ps1  # Windows PowerShell

# Process a JSON file
./venv/bin/python -m src.main --input brightlearn_books.json

# Open generated site
xdg-open rendered/brightlearn_books/index.html  # Linux
open rendered/brightlearn_books/index.html      # Mac
start rendered/brightlearn_books/index.html     # Windows
```

### Batch Processing

```bash
# Terminal 1: Start watcher
./venv/bin/python -m src.watcher

# Terminal 2: Copy JSON files
cp your_file.json batch-process/

# Watch Terminal 1 for automatic processing
# Copy the xdg-open command from output to view site
```

### Clear Cache (Force Re-translation)

```bash
# Remove translation cache to force fresh translations
rm logs/translation_cache.json

# Re-run processing
./venv/bin/python -m src.main --input brightlearn_books.json
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'dotenv'"

**Solution:** Virtual environment not activated or dependencies not installed.

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "HTTP error 404" or "Timeout"

**Solution:** LLM API endpoint not working. Check your `.env` configuration.

1. Verify `LLM_BASE_URL` is correct
2. Verify `LLM_API_KEY` is valid
3. Try the recommended DeepInfra configuration

### Issue: Translations showing only English

**Solution:** LLM API failed, using English fallback.

1. Check logs in `logs/app_YYYYMMDD.log`
2. Verify API key is valid
3. Check internet connection
4. Try clearing cache and re-running

### Issue: "Permission denied" when running commands

**Solution:** Make sure virtual environment is activated.

```bash
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\Activate.ps1  # Windows
```

### Issue: Browser doesn't open automatically

**Solution:** Use the manual command from the output.

Copy the `xdg-open` command shown after successful render and run it manually.

---

## Next Steps

- ✅ Read the full [README.md](README.md) for detailed documentation
- ✅ Check [DEVELOPMENT_PLAN.md](DEVELOPMENT_PLAN.md) for architecture details
- ✅ Review logs in `logs/` folder for debugging
- ✅ Experiment with different JSON files
- ✅ Customize templates in `src/templates/`
- ✅ Modify styles in `src/static/css/styles.css`

---

## Support

For issues or questions:
1. Check the logs in `logs/app_YYYYMMDD.log`
2. Review the troubleshooting section above
3. Consult the main [README.md](README.md)
4. Check the GitHub repository issues

---

**Happy rendering! 🚀**
