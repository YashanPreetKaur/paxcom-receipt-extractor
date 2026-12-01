# AI-Powered Receipt Extractor

An end-to-end receipt processing application that leverages **Optical Character Recognition (OCR)** and image processing techniques to extract structured expense information from receipt images and PDF documents.

Built using **Python, FastAPI, Streamlit, OpenCV, Tesseract OCR, and SQLite**, the application automates receipt data extraction, storage, and visualization through an intuitive dashboard and REST API.

---

## Features

- Receipt Upload:Upload receipts in PNG, JPG, JPEG, and PDF formats.
- OCR-Based Text Extraction:Extract text from receipts using Tesseract OCR.
- Image Preprocessing:Enhance image quality using OpenCV to improve OCR readability.
- Intelligent Data Parsing:Extract important expense information, including:
  - Merchant name
  - Transaction date
  - Purchased items
  - Item prices
  - Subtotal and total amount
  - Tax and tip (where available)
- PDF Processing: Extract receipt content from PDF documents using PyMuPDF.
- Database Integration: Store extracted receipt information in an SQLite database.
- Interactive Dashboard: View and manage previously processed receipts using Streamlit.
- REST API:Process receipts and retrieve stored records through FastAPI endpoints.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend and REST API development |
| Streamlit | Interactive frontend dashboard |
| Tesseract OCR | Text extraction from receipt images |
| Pytesseract | Python integration with Tesseract |
| OpenCV | Image preprocessing and enhancement |
| Pillow | Image handling and manipulation |
| PyMuPDF | PDF text and page processing |
| SQLite | Persistent receipt data storage |

---

## Project Structure

```text
paxcom-receipt-extractor/
│
├── backend/
│   ├── main.py                 # FastAPI application and API endpoints
│   └── database.py             # SQLite database operations
│
├── extraction/
│   ├── ocr_engine.py           # OCR text extraction
│   ├── image_processing.py     # Image preprocessing
│   └── parser.py               # Structured receipt data extraction
│
├── frontend/
│   └── app.py                  # Streamlit dashboard
│
├── uploads/                    # Uploaded receipt files
│
├── tests/                      # Application tests
│
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignored files
└── README.md                   # Project documentation
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
cd paxcom-receipt-extractor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Tesseract OCR

Tesseract OCR must be installed separately because Pytesseract acts as a Python wrapper.

- Download Tesseract OCR for Windows: [Tesseract OCR Installation](https://github.com/UB-Mannheim/tesseract/wiki)
- Install Tesseract on your system.
- Configure the executable path in `extraction/ocr_engine.py` if it is not automatically detected.

Example Windows configuration:

```python
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
```

---

## Running the Application

The application consists of two components: a FastAPI backend and a Streamlit frontend.

1. Start the FastAPI Backend

Open the first terminal and run:

```bash
python -m uvicorn backend.main:app --reload
```

The backend will be available at:

`http://127.0.0.1:8000`

2. Start the Streamlit Frontend

Open a second terminal, activate the virtual environment, and run:

```bash
python -m streamlit run frontend/app.py
```

The application dashboard will be available at:

`http://localhost:8501`

3. Explore API Documentation

FastAPI provides interactive API documentation through Swagger UI:

`http://127.0.0.1:8000/docs`

---

## API Endpoints

The application exposes the following REST API endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload and process a receipt |
| GET | `/receipts` | Retrieve previously stored receipt records |

Example API Workflow

1. Upload a receipt image or PDF using the `/upload` endpoint.
2. The backend processes the uploaded document.
3. OCR extracts the receipt text.
4. The parser converts the extracted text into structured data.
5. The extracted information is stored in SQLite.
6. Retrieve processed receipt records using `/receipts`.

---

## Database

The application uses **SQLite** for persistent storage of processed receipt information.

Each receipt record contains:

| Field | Description |
|---|---|
| ID | Unique receipt identifier |
| Filename | Uploaded receipt filename |
| Merchant Name | Name of the merchant |
| Date | Transaction date |
| Total Amount | Final receipt amount |
| Extracted JSON | Structured extracted receipt information |
| Created Timestamp | Record creation date and time |

---

Part 2: Multi-Agent Architecture Design

## Expense Dispatcher Agent System

As an extension of the receipt extraction application, a multi-agent architecture is proposed to automate expense report processing, validation, summarization, and email dispatch.

The system consists of four specialized agents, each responsible for a specific stage of the expense management workflow.

1. Expense Extraction Agent

Responsible for reading expense reports and extracting transaction information.

Responsibilities:
- Process expense reports and extract relevant details.
- Identify merchant names, transaction dates, amounts, and expense categories.
- Convert extracted information into structured JSON.
- Pass extracted records to the validation agent.

2. Expense Validation Agent

Ensures the accuracy and consistency of extracted expense information.

Responsibilities:
- Validate mandatory fields and expense amounts.
- Identify missing or inconsistent information.
- Detect potential duplicate transactions.
- Flag suspicious records for human review.

3. Summary Agent

Generates organized expense summaries based on validated records.

Responsibilities:
- Calculate total expenses.
- Generate category-wise expense breakdowns.
- Prepare concise expense reports.
- Format summaries for email delivery.

4. Dispatcher Agent

Responsible for mapping expense reports to recipients and managing email delivery.

Responsibilities:
- Read recipient information from Excel files.
- Map expense reports to the appropriate email addresses.
- Prepare personalized email summaries.
- Dispatch emails using Gmail API or SMTP.
- Maintain delivery logs and handle failures.

---

## Multi-Agent Workflow

```text
       Expense Reports
              |
              v
    Expense Extraction Agent
              |
              v
    Expense Validation Agent
              |
              v
         Summary Agent
              |
              v
       Dispatcher Agent
              |
              v
     Excel Recipient Mapping
              |
              v
       Human Approval
              |
              v
        Email Delivery
```

### Technologies for Multi-Agent Architecture

| Technology | Purpose |
|---|---|
| Python | Agent implementation |
| Pandas | Data processing and manipulation |
| OpenPyXL | Excel file reading and writing |
| LangChain / Custom Python | Agent orchestration |
| Gmail API / SMTP | Email communication |
| JSON | Structured data exchange |

### Error Handling and Safety

- Validate extracted information before processing.
- Flag incomplete or inconsistent expense records.
- Detect potential duplicate expenses.
- Maintain logs for processing and email delivery errors.
- Require human approval before sending emails.
- Avoid dispatching reports containing unresolved validation issues.

Note:The multi-agent architecture is a proposed extension and is separate from the currently implemented receipt extraction application.

---

## Future Improvements

- Improve OCR accuracy across different receipt layouts and image qualities.
- Support multiple currencies and international date formats.
- Introduce field-level OCR confidence scores.
- Implement automated expense categorization.
- Enhance duplicate transaction detection.
- Add user authentication and role-based access.
- Develop the proposed multi-agent expense dispatcher system.
- Integrate automated expense reporting and email notifications.

---

## Author

Yashanpreet Kaur

B.Tech | Computer Science Engineering

---

## License

This project is developed for learning, experimentation, and technical assessment purposes.