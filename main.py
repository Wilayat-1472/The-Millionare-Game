from pypdf import PdfWriter

merger = PdfWriter()
pdfs = []
n= int(input("Enter the number of pdfs you want to merge?\n"))
for i in range(0, n):
    pdf = input(f"Enter the name of the PDF file {i + 1}:")
    pdfs.append(pdf)

for pdf in pdfs:
    merger.append(pdf)
merger.write("out-basic.pdf")
merger.close()