import argparse
import PyPDF2

def decrypt(file_path):
    with open(file_path,'rb') as file:
        reader = PyPDF2.PdfReader(file)

        metadata=reader.metadata
        for key in metadata:
            print(f"{key} : {metadata[key]}")

def encrypt(file_path,metadata_key_name,message,output_file_path):
    with open(file_path,'rb') as file:
        reader = PyPDF2.PdfReader(file)
        writer=PyPDF2.PdfWriter()

        writer.append_pages_from_reader(reader)

        metadata=reader.metadata
        metadata.update({metadata_key_name:message})
        writer.add_metadata(metadata)

        with open(output_file_path,'wb') as output_file:
            writer.write(output_file)

        print("Message hidden successfully")


def main():
    parser=argparse.ArgumentParser(description="Program that appends user defined metadata or reads a PDFs metadata.")
    
    parser.add_argument('-d',action='store_true',help="Option decrypt")
    parser.add_argument("-e",action="store_true",help='Option encrypt')
    parser.add_argument("-f",required=True,type=str,help="File path")
    parser.add_argument('-o',required=False,type=str,help="Output file path")
    parser.add_argument('-mk',required=False,type=str,help="Metadata key value")
    parser.add_argument("-m",required=False,type=str,help="The hidden message u want to store in the file's metadata")

    args=parser.parse_args()
    if not (args.d or args.e):
        parser.error("The script requires either decryption or encryption!!!")
    if args.d:
        decrypt(args.f)
    elif args.e:
        if args.o and args.mk and args.m:
            encrypt(args.f,args.mk,args.m,args.o)
        else:
            parser.error("The script requires output file path , metadata key & message flags to run encryption function")

if __name__=="__main__" :
   main() 
