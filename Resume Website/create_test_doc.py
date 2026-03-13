from docx import Document

doc = Document()
doc.add_heading('John Doe Resume', 0)
p = doc.add_paragraph('I am a highly motivated Software Engineer with 5 years of experience in building scalable backend systems.')
doc.add_heading('Skills', level=1)
doc.add_paragraph('Python, Java, Git, Docker, Kubernetes, SQL, Agile, Microservices, C++')
doc.add_heading('Experience', level=1)
doc.add_paragraph('Developed restful APIs using Flask and Django. Deployed to AWS and managed CI/CD pipelines.')

doc.save('test_resume.docx')
print("Test document created successfully.")
