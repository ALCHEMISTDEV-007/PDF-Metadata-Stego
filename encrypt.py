import PyPDF2

pdf_path='Boring_Data.pdf'
with open(pdf_path,'rb') as file:
    reader=PyPDF2.PdfReader(file)
    writer=PyPDF2.PdfWriter()

    writer.append_pages_from_reader(reader)

    key ="/Key"
    message="Alchemist was here"

    metadata=reader.metadata
    metadata.update({key:message})
    writer.add_metadata(metadata)

    with open('hidden.pdf','wb') as output_file:
        writer.write(output_file)

    print("Message hidden successfully")