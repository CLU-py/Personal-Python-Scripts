#import required modules
import os
import sys
import re
import zipfile

manga_directory = 'C:/Users/mflyn/Documents/Mangas'
mangas = os.listdir(manga_directory)

print('Mangas in the folder:')
for manga in mangas:
    print(manga)
    
#%%prompt the user to pick the manga they want to compress
choice = None
manga_lookup = {name.lower(): name for name in mangas}

while choice not in mangas:
    choice = input('Enter manga to view: ')
    normalized = choice.lower()
    
    if normalized in manga_lookup:
        selected_manga = manga_lookup[normalized]
        choice = selected_manga
        
    else:
        print('No folder for this manga')
    
#%%    
selected_manga_directory = 'C:/Users/mflyn/Documents/Mangas/' + selected_manga

#remove 'Vol.{number}' part from chapter folder names
def vol_rm(name):
    return re.sub(r'Vol\.\d+\s*', '', name, flags=re.IGNORECASE).strip()

#sort chapter list by chapter number
def numeric_key(folder_name):
    cleaned_list = vol_rm(folder_name)
    match = re.search(r'(\d+)', cleaned_list)
    return int(match.group(1)) if match else float('inf')

#%%make new folder for compressed chapters
compressed_manga_directory = manga_directory + '/@Compressed Mangas'
compressed_chapter_directory = compressed_manga_directory + f'/{choice} Compressed'

if os.path.exists(compressed_chapter_directory):
    print(f'The compressed chapter folder already exists for {selected_manga}')
    sys.exit(1)
    
else:
    os.makedirs(compressed_chapter_directory)
    print(f'Compressed chapter folder created for {selected_manga}')

#%%get list of manga chapters and loop through them
manga_chapters = os.listdir(selected_manga_directory)
manga_chapters.sort(key = numeric_key)

print(f'\nChapters for {selected_manga}:')

for chapter in manga_chapters:
    if "@" in chapter:
        continue
    else:
        chapter_directory = selected_manga_directory + '/' + chapter
        print(chapter)
        
        #remove any 'Vol.X' pattern from the chapter name
        clean_chapter_name = re.sub(r'Vol\.\d+(?:\.\d+)?\s*', '', chapter)
        
        zip_name = compressed_chapter_directory + '/' + clean_chapter_name + '.cbz'
        with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(chapter_directory):
                for page in files:
                    file_path = root + '/' + page
                    relative_path = os.path.relpath(file_path, chapter_directory)
                    zipf.write(file_path, relative_path)
        
        #print(f'Created {zip_name}')
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        