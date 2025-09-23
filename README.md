# OpenAI Web Search Script

This script uses OpenAI's API to search for news articles about climate and environmental topics from English-language newspapers across Asia.


![Screenshot](../screenshot.png)

## Prerequisites

### 1. Get an OpenAI API Key

1. Go to [OpenAI's website](https://platform.openai.com/) and create an account (or log in)
2. Navigate to [API Keys](https://platform.openai.com/api-keys)
3. Click "Create new secret key"
4. Give it a name (e.g., "Web Search Project") and copy the key (starts with `sk-`)
5. **Important**: Save this key somewhere safe - you won't be able to see it again!

### 2. Set Up Billing (Required)

⚠️ **You must set up billing to use the OpenAI API**, even for small usage:

1. Go to [Billing Settings](https://platform.openai.com/settings/organization/billing/overview)
2. Add a payment method (credit card)
3. Set a usage limit/budget (recommended: start with $5-10)
4. This protects you from unexpected charges

### 3. Install Python

If you don't have Python installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/) and install
- **Mac**: Use Homebrew: `brew install python` or download from python.org
- **Linux**: Use your package manager: `sudo apt install python3 python3-pip` (Ubuntu/Debian)

## Setup Instructions

### Step 1: Create a Virtual Environment (Recommended)

A virtual environment keeps this project's dependencies separate from your system Python.

**Open your terminal/command prompt** and navigate to this folder:
```bash
cd path/to/openai_web_search
```

**Create and activate a virtual environment:**

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the beginning of your command prompt when the virtual environment is active.

### Step 2: Install Dependencies

With your virtual environment activated, install the required packages:

```bash
pip install -r requirements.txt
```

This will install:
- `openai` - The OpenAI Python library
- `python-dotenv` - For loading environment variables from .env files

### Step 3: Configure Your API Key

You need to create your own `.env` file from the template provided:

**Option A: Using File Explorer (Easiest for beginners)**
1. In this folder, you'll see a file called `.env.example`
2. Right-click on `.env.example` and select "Copy"
3. Right-click in an empty area and select "Paste"
4. You'll now have a file called `.env.example - Copy`
5. Right-click on `.env.example - Copy` and select "Rename"
6. Change the name to just `.env` (remove everything after the dot, including the word "example")
7. Double-click the `.env` file to open it in a text editor
8. Replace `REPLACE_WITH_YOUR_KEY` with your actual OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```
9. Save the file (Ctrl+S or File → Save)

**Option B: Using Command Line**
1. Copy the example file:
   - **Windows**: `copy .env.example .env`
   - **Mac/Linux**: `cp .env.example .env`
2. Open the `.env` file in a text editor:
   - **Windows**: `notepad .env`
   - **Mac**: `open -a TextEdit .env`
   - **Linux**: `nano .env` or `gedit .env`
3. Replace `REPLACE_WITH_YOUR_KEY` with your actual OpenAI API key
4. Save and close the file

**Important Notes:**
- The `.env` file (without "example") is where your real API key goes
- The `.env.example` file is just a template - don't put your real key there
- Never share your `.env` file or commit it to version control
- The `.gitignore` file is already set up to keep your `.env` file private

## Running the Script

1. Make sure your virtual environment is activated (you should see `(venv)` in your terminal)
2. Run the script:
   ```bash
   python openai_web_search.py
   ```

The script will search for recent climate and environmental news from English-language newspapers in Asia and display the results.

## Understanding the Code

This script uses OpenAI's experimental web search capabilities. For more technical details about how this works, see the official documentation:
[OpenAI Tools - Web Search](https://platform.openai.com/docs/guides/tools-web-search?api-mode=responses&lang=python)

## Troubleshooting

### "OPENAI_API_KEY not set" Error
- Check that you've edited the `.env` file correctly
- Make sure you replaced the placeholder text with your actual API key
- Verify the `.env` file is in the same folder as the script

### "Authentication failed" Error
- Your API key might be incorrect or expired
- Check your API key in the [OpenAI dashboard](https://platform.openai.com/api-keys)
- Make sure you have billing set up

### "Insufficient credits" Error
- You've used up your API credits
- Add more funds in [Billing Settings](https://platform.openai.com/settings/organization/billing/overview)
- Check your usage in the dashboard

### "ModuleNotFoundError" Error
- Make sure your virtual environment is activated
- Run `pip install -r requirements.txt` again

### Virtual Environment Issues
- **To deactivate**: Type `deactivate` in your terminal
- **To reactivate**: Use the activation command from Step 1 again
- **To delete and start over**: Delete the `venv` folder and repeat Step 1

## Cost Information

- Each API call costs a small amount (typically a few cents)
- The exact cost depends on the model used and response length
- Monitor your usage in the [OpenAI dashboard](https://platform.openai.com/usage)
- Set spending limits in billing settings to control costs

## Additional Notes

- The script is configured to search for climate/environmental news in Asia, but you can modify the search query in the code
- Keep your API key secure and never share it publicly

## Need Help?

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [OpenAI Community Forum](https://community.openai.com/)
- Check the [OpenAI Status Page](https://status.openai.com/) if the service seems down