import requests
from PIL import Image
from io import BytesIO
from config import apikey

def generating_inpainting_image(prompt, image_path, mask_path):
    url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2-inpainting"
    headers = {"Authorization": f"Bearer {apikey}"}

    # Load and preprocess the image
    with open(image_path, "rb") as img_file:
        image_data = img_file.read()
    # Load and preprocess the mask
    with open(mask_path, "rb") as mask_file:
        mask_data = mask_file.read()

    # Prepare the payload
    payload = {"inputs": prompt}
    files = {
        "image": ("image.png", image_data, "image/png"),
        "mask_image": ("mask.png", mask_data, "image/png")
    }

    response = requests.post(url, headers=headers, files=files)
    if response.status_code == 200:
        inpainted_image = Image.open(BytesIO(response.content))
        return inpainted_image
    else:
        raise Exception(f"Error: {response.status_code}, {response.text}")
    
def main():
    print("welcome to the Inpainting and restoration thingy I made")
    print("this will allow you to restore or transform parts of an existing image")
    print("provide a base image, a mask indicating the area to change, and a prompt")
    print("type 'exit' to exit, if you exit my project i will be very angry")

    while True:
        prompt = input("Enter your prompt (or 'exit' to quit): ")
        if prompt.lower() == "exit":
            print("WHY OPEN THE PROJECT IF YOU'RE JUST GOING TO LEAVE!")
            break
        image_path = input("enter the path to your image: ")
        if image_path.lower() == "exit":
            print("HOW DARE YOU LEAVE AFTER THE FIRST PROMPT!")
            break
        mask_path = input("enter the path to your mask: ")
        if mask_path.lower() == "exit":
            print("THIS IS LITERRALY THE LAST PROMPT WHY LEAVE NOW?!")
            break

        try:
            print("\nPROCESSING INPAINTING")
            result_image = generating_inpainting_image(prompt, image_path, mask_path)
            result_image.show()
            save_option = input("Do you want to save the inpainted image? (yes/no): ")
            if save_option == 'yes':
                file_name = input("Enter the file name to save the image (with extension): ").strip()
                result_image.save(file_name)
            print("-" * 80 + "\n")
        except Exception as e:
            print(f"Error occurred: {e}\n")

if __name__ == "__main__":
    main()
