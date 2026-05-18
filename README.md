# BrightLearn Static Book Renderer

A production-ready Python application that converts BrightLearn.AI book metadata JSON files into beautiful, browsable static websites with LLM-powered multilingual translations.

## Features

- **Static Site Generation**: Converts JSON book data into fully navigable HTML pages
- **LLM Translation**: Automatically translates book descriptions into Spanish, French, and German using OpenAI-compatible LLM API
- **Interactive Language Switcher**: Flag-based UI to switch between languages on book pages
- **Batch Processing**: Watches a folder for new JSON files and processes them automatically
- **Resilient LLM Integration**:
  - HTTP 429 rate limit detection and handling
  - Exponential backoff with jitter for retries
  - JSON validation and repair for malformed responses
  - Timeout and disconnect recovery
  - Graceful fallback to English on translation failure
- **Translation Caching**: Avoids redundant LLM calls by caching translations
- **Responsive Design**: Mobile-friendly layout that works on all devices
- **Comprehensive Logging**: Structured logs with rotation for debugging and monitoring
- **Windows Compatible**: Uses `pathlib` for cross-platform file handling

## Tech Stack

- **Python 3.12**
- **Jinja2**: HTML templating
- **watchdog**: File system monitoring
- **httpx**: HTTP client for LLM API calls
- **pydantic**: Data validation
- **python-dotenv**: Environment variable management
- **json-repair**: Malformed JSON repair
- **Vanilla HTML/CSS/JavaScript**: No heavy frontend frameworks

## Project Structure

```
vibe-book-static-renderer/
├── README.md
├── DEVELOPMENT_PLAN.md
├── requirements.txt
├── .env.example
├── .gitignore
│
├── batch-process/          # Drop JSON files here for automatic processing
├── rendered/               # Generated static sites appear here
├── logs/                   # Application logs and translation cache
│
└── src/
    ├── main.py             # One-time processing CLI
    ├── watcher.py          # Batch watcher entry point
    ├── config.py           # Configuration and environment loading
    │
    ├── models/
    │   ├── book.py         # Pydantic models for books, chapters, sections
    │   └── translation.py  # Translation request/response models
    │
    ├── services/
    │   ├── json_loader.py  # JSON file loading and validation
    │   ├── translator.py   # Translation orchestration
    │   ├── llm_client.py   # LLM API client with retry logic
    │   ├── renderer.py     # Static HTML generation
    │   ├── slugify.py      # URL-safe slug generation
    │   ├── file_watcher.py # Batch folder monitoring
    │   ├── cache.py        # Translation caching
    │   └── logging_config.py # Logging setup
    │
    ├── templates/          # Jinja2 HTML templates
    │   ├── base.html
    │   ├── site_index.html
    │   ├── book_index.html
    │   ├── chapter.html
    │   └── section.html
    │
    └── static/             # CSS and JavaScript
        ├── css/styles.css
        └── js/app.js
```

## Prerequisites

- **Python 3.12+**
- **LLM API Key**: OpenAI-compatible endpoint (default: Qwen model)
- **Brave or Chromium-based browser** (for viewing generated sites)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/vibe-book-static-renderer.git
cd vibe-book-static-renderer
```

### 2. Create Virtual Environment (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` and add your LLM API key:

```env
LLM_PROVIDER=openai-compatible
LLM_BASE_URL=http://qwen.printyourfood.com/v1
LLM_API_KEY=your_actual_api_key_here
LLM_MODEL=cyankiwi/Qwen3.5-27B-AWQ-4bit
LLM_TEMPERATURE=0.1
LLM_MAX_TOKENS=4096
LLM_TIMEOUT_SECONDS=300
LLM_MAX_RETRIES=5
```

**Important**: Never commit your real API key to Git. The `.env` file is already in `.gitignore`.

## Usage

### One-Time Processing

Process a specific JSON file:

```bash
python -m src.main --input path/to/your/books.json
```

Example:

```bash
python -m src.main --input /home/hello/Documents/Vibe_Test/Vibe_coder_package/brightlearn_books\ \(2\).json
```

Output will be generated in `rendered/<filename>/`

### Batch Watcher Mode

Start the automatic file watcher:

```bash
python -m src.watcher
```

The watcher will:
1. Monitor the `batch-process/` folder
2. Detect new `.json` files
3. Wait for files to be fully written (handles Windows file locking)
4. Process each file automatically
5. Generate output to `rendered/<filename>/`

Press `Ctrl+C` to stop the watcher.

### Viewing the Generated Site

After processing, open the generated site in your browser:

```
rendered/<dataset-name>/index.html
```

For example:
```
rendered/brightlearn_books/index.html
```

Simply double-click the `index.html` file or open it in Brave/Chrome.

## Environment Variables Explained

| Variable | Description | Default |
|----------|-------------|---------|
| `LLM_PROVIDER` | LLM provider type | `openai-compatible` |
| `LLM_BASE_URL` | Base URL for LLM API | `https://api.deepinfra.com/v1/openai` |
| `LLM_API_KEY` | Your LLM API key | **(Required)** |
| `LLM_MODEL` | Model identifier | `Qwen/Qwen3-14B` |
| `LLM_TEMPERATURE` | Sampling temperature | `0.1` |
| `LLM_MAX_TOKENS` | Maximum tokens in response | `4096` |
| `LLM_TIMEOUT_SECONDS` | Request timeout | `300` |
| `LLM_MAX_RETRIES` | Maximum retry attempts | `5` |

## Features Explained

### Global Index Page

Shows all books in a responsive grid with:
- Cover images
- Book titles and authors
- Statistics (chapters, sections, reads, downloads)
- Short description excerpt
- Links to book detail pages

### Book Detail Page

Each book has a dedicated page with:
- Large cover image
- Full book metadata
- **Language switcher** with flag icons (🇬🇧 🇪🇸 🇫🇷 🇩🇪)
- Book description in selected language
- Statistics panel
- Table of contents (expandable chapters and sections)
- Related books (if available)
- Links to original BrightLearn page and PDF download

### Chapter Pages

Each chapter has:
- Chapter title and number
- List of all sections in the chapter
- Breadcrumb navigation
- Previous/Next chapter navigation
- Link back to book index

### Section Pages

Each section has:
- Section title
- Parent chapter and book context
- **Important notice**: This is a generated navigation page
- Link to full content on BrightLearn.AI
- Previous/Next section navigation
- Breadcrumb navigation

**Note**: Section pages only show metadata because the JSON doesn't contain full section body content.

### Language Switcher

On each book detail page:
1. Click a flag icon (🇪🇸 Spanish, 🇫🇷 French, 🇩🇪 German)
2. The book description switches to that language
3. Click 🇬🇧 English to return to the original

Translations are embedded in the page as JSON, so no backend is needed.

### Translation Caching

- Translations are cached in `logs/translation_cache.json`
- Cache key is based on `book_id` + description hash
- Re-processing the same JSON reuses cached translations
- Saves time and API costs

### Batch Folder Watching

The watcher:
- Monitors `batch-process/` continuously
- Detects new `.json` files
- Waits for files to be fully written (important on Windows)
- Processes each file automatically
- Continues running even if one file fails
- Logs all activity

### Logging

Logs are written to:
- **Console**: INFO level and above (colored output)
- **File**: `logs/app_YYYYMMDD.log` - all levels (rotated at 10MB, keeps 5 backups)

Log format:
```
2026-05-17 10:30:45 | INFO | renderer.py:45 | Generated book index for 'The Big Toe Dilemma'
```

### Error Recovery

The application handles:
- **Invalid JSON**: Logs error, skips file, continues watching
- **Missing fields**: Uses defaults or hides optional elements
- **LLM failures**: Retries with exponential backoff, falls back to English
- **Rate limits (429)**: Respects `Retry-After` header or uses backoff
- **Timeouts**: Retries with backoff
- **Disconnects**: Retries with backoff
- **Malformed LLM JSON**: Attempts repair, retries if repair fails
- **Translation failures**: Uses English fallback, continues rendering

## How Translation Works

### LLM API Configuration

The app uses an OpenAI-compatible chat completions endpoint.

**Default runtime configuration**:
- **Base URL**: `https://api.deepinfra.com/v1/openai`
- **Model**: `Qwen/Qwen3-14B`
- **Temperature**: `0.1` (low for consistent translations)
- **Max Tokens**: `4096` (enough for thinking tokens + response)

### Translation Prompt

**System Prompt**:
```
You are a professional translator. Translate the provided English text into Spanish, French, and German.
Return ONLY valid JSON in this exact format, with no markdown, no explanation, no reasoning:
{
  "translations": {
    "es": "Spanish translation here",
    "fr": "French translation here",
    "de": "German translation here"
  }
}
```

**User Prompt**:
```
Translate this book description:

<book description text>
```

### JSON Validation and Repair

1. **Parse response** with `json.loads()`
2. **Validate schema** with Pydantic:
   - Has `translations` key
   - Has `es`, `fr`, `de` keys
   - All values are non-empty strings
3. **If parsing fails**: Attempt JSON repair with `json-repair` library
4. **If repair fails**: Retry LLM call
5. **If validation fails**: Retry LLM call

### Retry Behavior

**Exponential Backoff with Jitter**:
```
Attempt 1: 2-3 seconds
Attempt 2: 4-5 seconds
Attempt 3: 8-9 seconds
Attempt 4: 16-17 seconds
Attempt 5: 32-33 seconds
```

**Retry Triggers**:
- HTTP 429 (rate limit)
- HTTP 5xx (server error)
- Timeout
- Connection error
- JSON parse failure
- JSON validation failure

**Max Retries**: 5 attempts per book

**HTTP 429 Handling**:
- Check for `Retry-After` header
- If present, wait specified seconds
- If absent, use exponential backoff
- Log rate limit event

**Fallback on Failure**:
- If all retries fail, use English description for all languages
- Log error with book_id
- Continue processing other books
- **Do not crash the pipeline**

## Testing Guide

### Test 1: Manual JSON Processing

**Command**:
```bash
python -m src.main --input /path/to/brightlearn_books.json
```

**Expected**:
- Console shows processing progress
- Logs appear in `logs/app_YYYYMMDD.log`
- Output folder created: `rendered/brightlearn_books/`
- Files generated:
  - `rendered/brightlearn_books/index.html`
  - `rendered/brightlearn_books/assets/css/styles.css`
  - `rendered/brightlearn_books/assets/js/app.js`
  - `rendered/brightlearn_books/books/<book-slug>/index.html`
  - Chapter and section pages

### Test 2: Global Index Page

**Steps**:
1. Open `rendered/brightlearn_books/index.html` in Brave browser
2. Verify you see:
   - Page title: "BrightLearn Books Collection"
   - Grid of 5 book cards
   - Each card has cover image, title, author, stats, excerpt
   - Clicking a book title navigates to book detail page

### Test 3: Book Detail Page

**Steps**:
1. Click on a book from the global index
2. Verify you see:
   - Large cover image
   - Book title and author
   - Language switcher with 4 flags
   - Book description (English by default)
   - Statistics panel (chapters, sections, reads, downloads)
   - Table of contents with chapters and sections
   - Related books (if available)
   - Links to BrightLearn and PDF download

### Test 4: Chapter Pages

**Steps**:
1. From a book detail page, click on a chapter in the table of contents
2. Verify you see:
   - Chapter number and title
   - Parent book title (linked)
   - List of sections in the chapter
   - Breadcrumb navigation
   - Previous/Next chapter buttons (if applicable)
   - "Back to Book" button

### Test 5: Section Pages

**Steps**:
1. From a chapter page, click on a section
2. Verify you see:
   - Section title
   - Parent chapter and book (linked)
   - Notice: "This is a generated navigation page"
   - Link to full content on BrightLearn.AI
   - Previous/Next section buttons (if applicable)
   - Breadcrumb navigation

### Test 6: Language Switcher

**Steps**:
1. Open a book detail page
2. Click the 🇪🇸 Spanish flag
3. Verify the description text changes to Spanish
4. Click the 🇫🇷 French flag
5. Verify the description text changes to French
6. Click the 🇩🇪 German flag
7. Verify the description text changes to German
8. Click the 🇬🇧 English flag
9. Verify the description text returns to English

**Note**: If translation failed, all languages will show English (check logs for errors).

### Test 7: Translation Cache

**Steps**:
1. Process a JSON file: `python -m src.main --input books.json`
2. Check logs for "Translating description for book_id=..."
3. Process the same file again: `python -m src.main --input books.json`
4. Check logs for "Using cached translations for book_id=..."
5. Verify `logs/translation_cache.json` exists and contains translations

### Test 8: Batch Watcher

**Steps**:
1. Start watcher: `python -m src.watcher`
2. Copy a JSON file into `batch-process/`: `cp books.json batch-process/`
3. Verify console shows:
   - "Detected new file: books.json"
   - "Processing file: books.json"
   - "Successfully rendered X books to rendered/books/"
4. Verify output appears in `rendered/books/`
5. Press `Ctrl+C` to stop watcher

### Test 9: Invalid JSON Handling

**Steps**:
1. Create an invalid JSON file: `echo "{ invalid json" > batch-process/bad.json`
2. Start watcher: `python -m src.watcher`
3. Verify console shows:
   - "Detected new file: bad.json"
   - "Invalid JSON in bad.json: ..."
   - Watcher continues running (does not crash)

### Test 10: LLM Failure Handling

**Steps**:
1. Temporarily set invalid API key in `.env`: `LLM_API_KEY=invalid_key`
2. Process a JSON file: `python -m src.main --input books.json`
3. Verify logs show:
   - "LLM call attempt 1/5 for book_id=..."
   - "LLM call attempt 2/5 for book_id=..."
   - ... (up to 5 attempts)
   - "Translation failed for book_id=..., using English fallback"
4. Verify site still renders with English descriptions
5. Restore correct API key

### Test 11: Browser Compatibility

**Steps**:
1. Open `rendered/brightlearn_books/index.html` in **Brave browser on Windows**
2. Verify:
   - Layout is responsive (resize window)
   - Images load (or gracefully hide if broken)
   - Navigation works (click links)
   - Language switcher works
   - No horizontal scrolling
   - No console errors (press F12)

### Test 12: Logs

**Steps**:
1. Process a JSON file
2. Open `logs/app_YYYYMMDD.log`
3. Verify you see:
   - INFO: Processing start/end
   - INFO: Successful translations
   - DEBUG: Detailed processing steps
   - ERROR: Any failures (if applicable)
4. Verify log format is readable and timestamps are correct

## Troubleshooting

### LLM 429 Rate Limit

**Symptom**: Logs show "Rate limit (429) for book_id=..."

**Solution**:
- The app automatically retries with backoff
- If persistent, wait a few minutes and try again
- Consider reducing batch size or processing one book at a time

### Invalid JSON Input

**Symptom**: "Invalid JSON in file.json: ..."

**Solution**:
- Validate your JSON with a tool like `jsonlint.com`
- Ensure the JSON matches the expected schema (see `src/models/book.py`)
- Check for trailing commas, missing quotes, etc.

### Missing API Key

**Symptom**: "LLM_API_KEY is required in .env file"

**Solution**:
- Create a `.env` file from `.env.example`
- Add your actual API key: `LLM_API_KEY=your_key_here`
- Ensure `.env` is in the project root directory

### Windows File Lock

**Symptom**: Watcher detects file but processing fails

**Solution**:
- The app waits up to 30 seconds for files to be fully written
- If copying large files, ensure the copy completes before the watcher processes
- Check logs for "File not ready after timeout"

### Broken Image URLs

**Symptom**: Book covers don't load

**Solution**:
- This is expected if BrightLearn.AI URLs are unavailable
- Images have `onerror="this.style.display='none'"` to hide gracefully
- The site still works without images

### Malformed LLM JSON

**Symptom**: "JSON decode error: ... Attempting repair..."

**Solution**:
- The app automatically attempts JSON repair
- If repair fails, it retries the LLM call
- After 5 retries, it falls back to English
- Check logs for details

### Translation Fallback

**Symptom**: All languages show English text

**Solution**:
- Check logs for "Translation failed for book_id=..."
- Verify LLM API key is correct
- Verify LLM endpoint is reachable
- Check network connectivity
- The site still works with English fallback

## Browser Compatibility

**Tested on**:
- Brave (Chromium) on Windows ✅
- Chrome on Windows ✅
- Edge on Windows ✅

**Should work on**:
- Firefox
- Safari
- Any modern browser with JavaScript enabled

**Requirements**:
- JavaScript must be enabled (for language switcher)
- No backend server required
- All assets are local

## Limitations

1. **Section Content**: Section pages only show metadata because the JSON doesn't contain full section body content. Full content is available on BrightLearn.AI via the provided links.

2. **Remote Images**: Cover images and related book images are fetched from BrightLearn.AI URLs. If those URLs are unavailable, images won't load (but the site still works).

3. **Translation Quality**: Translation quality depends on the LLM model. The default Qwen model provides good translations, but results may vary.

4. **Single Language per Book**: Only the book description is translated, not chapter/section titles or other metadata.

5. **No Search**: The generated site doesn't include search functionality (could be added as a future enhancement).

## Future Improvements

- **Section Content Scraping**: Fetch full section content from BrightLearn.AI URLs
- **PDF Generation**: Generate PDF versions of books
- **Search Functionality**: Add client-side search across all books
- **Dark Mode**: Add dark mode toggle
- **Offline Images**: Download and cache cover images locally
- **More Languages**: Add support for additional languages
- **Progress Indicators**: Show progress during batch processing
- **Unit Tests**: Add comprehensive test suite

## AI Disclosure

### Coding LLM

This project was developed with coding assistance from **Windsurf (Cascade)**.

### Runtime Translation LLM

The application uses the following LLM for runtime book description translations:

- **Model**: `Qwen/Qwen3-14B`
- **Endpoint**: OpenAI-compatible API at `https://api.deepinfra.com/v1/openai`
- **Purpose**: Translate book descriptions from English to Spanish, French, and German

The LLM configuration can be changed by updating the `.env` file to use any OpenAI-compatible endpoint.

## License

MIT License

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

For issues or questions:

1. Check the **Troubleshooting** section above
2. Review the logs in `logs/app_YYYYMMDD.log`
3. Open an issue on GitHub with:
   - Error message
   - Steps to reproduce
   - Log excerpts (remove any API keys!)

---

**Built for the Vibe Coding Assessment** | **Powered by BrightLearn.AI Data**