import docx2txt

# --- Step 1: Define your input and output file paths ---
docs = ['DeliFoods Subdocument']
for doc in docs:
    docx_file_path = f'{doc}.docx'
    txt_file_path = f'{doc}.txt'

    try:
        # --- Step 2: Extract the text from the .docx file ---
        # The extract_text function handles all the complex parsing for you.
        text = docx2txt.process(docx_file_path)

        # --- Step 3: Write the extracted text to a new .txt file ---
        with open(txt_file_path, "w") as txt_file:
            txt_file.write(text)

        print(f"Successfully converted '{docx_file_path}' to '{txt_file_path}'.")

    except FileNotFoundError:
        print(f"Error: The file '{docx_file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")