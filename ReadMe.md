# Creating a Virtual Environment with uv

## 1. Install uv (skip if already installed)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or, if you already have pip
pip install uv
```

Open a new terminal, then confirm the install:

```bash
uv --version
```

## 2. Go to your project folder

```bash
cd path/to/your/project
```

## 3. Create the virtual environment

```bash
uv venv
```

This creates a `.venv` folder in the current directory.

Other options:

```bash
uv venv myenv              # custom name
uv venv --python 3.12      # specific Python version
```

## 4. Activate it

| OS / Shell                | Command                      |
| ------------------------- | ---------------------------- |
| macOS / Linux (bash, zsh) | `source .venv/bin/activate`  |
| Windows PowerShell        | `.venv\Scripts\Activate.ps1` |
| Windows cmd               | `.venv\Scripts\activate.bat` |

Your prompt should now show `(.venv)`.

## 5. Install packages

```bash
uv pip install requests numpy          # specific packages
uv pip install -r requirements.txt     # from a requirements file
```

## 6. Deactivate when finished

```bash
deactivate
```

## Optional: Skip activation

Run commands against the environment directly:

```bash
uv pip install requests
uv run python main.py
```

`uv run` uses the `.venv` automatically.
