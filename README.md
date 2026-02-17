# Mini Resume Management API

## Python Version
Python 3.12.10

--------------------------------------------------

## Installation Steps

1. Clone the repository.

2. Create virtual environment:
   python -m venv venv

3. Activate environment (Windows):
   venv\Scripts\activate

4. Install required packages:
   pip install -r requirements.txt

--------------------------------------------------

## Run Application

Start the server using:

uvicorn main:app --reload

If everything is correct, this message will appear in the terminal:

Uvicorn running on http://127.0.0.1:8000

This means the server is running successfully.

--------------------------------------------------

## STEP 7 – TEST API

Open browser and go to:

http://127.0.0.1:8000/docs

Swagger UI page will open.

From there test:

- GET /health
- POST /candidates
- GET /candidates
- GET /candidates/{id}
- DELETE /candidates/{id}

--------------------------------------------------

## API Endpoints

1. GET /health  
   → Check if server is running

2. POST /candidates  
   → Upload candidate details and resume file

3. GET /candidates  
   → View all candidates  
   → Can filter by skill, experience, graduation_year

4. GET /candidates/{id}  
   → Get candidate details using ID

5. DELETE /candidates/{id}  
   → Delete candidate using ID

--------------------------------------------------

## Example (POST /candidates)

Use Swagger UI.

Click:
POST /candidates → Try it out

Fill the fields:
- full_name
- dob (YYYY-MM-DD format)
- contact_number
- contact_address
- education_qualification
- graduation_year
- years_of_experience
- skill_set (Example: Python,FastAPI)
- resume (Upload PDF/DOC/DOCX file)

Click Execute.


