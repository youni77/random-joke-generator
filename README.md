# Random Joke Generator

A Python project that fetches random jokes from multiple online APIs using Object-Oriented Programming principles.

## Features

- Uses Abstract Base Classes (ABC)
- Demonstrates Inheritance and Polymorphism
- Fetches jokes from multiple APIs
- Handles API errors gracefully
- Uses the requests library

## APIs Used

- Official Joke API
- API Ninjas Joke API
- API Ninjas Chuck Norris API

## Project Structure

```text
random-joke-generator/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd random-joke-generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create an API key at API Ninjas.

Set your API key as an environment variable.

### Windows

```cmd
set API_NINJAS_KEY=your_api_key
```

### Linux / macOS

```bash
export API_NINJAS_KEY=your_api_key
```

## Usage

Run the program:

```bash
python main.py
```

Example output:

```text
=== Random Joke Generator ===

Joke 1:
Why did the scarecrow win an award? -> Because he was outstanding in his field.

Joke 2:
I told my wife she was drawing her eyebrows too high. She looked surprised.

Joke 3:
Chuck Norris can divide by zero.
```

## Concepts Practiced

- Python OOP
- Abstract Classes
- Inheritance
- Polymorphism
- API Integration
- Error Handling

## Author

Younes