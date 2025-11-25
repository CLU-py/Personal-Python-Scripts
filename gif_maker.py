#import required modules
from PIL import Image
import os

#%%set directory containing images
image_dir = 'C:/Users/mflyn/OneDrive - The Pennsylvania State University/@GraduateSchool/Research/Substorm Events/20140326 (good)/convection_maps'

#set GIF name and directory to save GIF to
name = 'map_gif.gif'
gif_dir = os.path.join(image_dir, name)

#sort image filenames
files = sorted([
    f for f in os.listdir(image_dir)
    if f.lower().endswith(('.png', '.jpg', '.jpeg'))
])

#load images
images = [Image.open(os.path.join(image_dir, f )) for f in files]

#save as GIF
images[0].save(
    gif_dir,
    save_all = True,
    append_images = images[1:],
    duration = 250,
    loop = 0
)

print('GIF created and saved')