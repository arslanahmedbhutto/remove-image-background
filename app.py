import streamlit as st
from rembg import remove
from PIL import Image
import io


import utils.transport
import utils.session
st.title("Remove Background")
st.write("Upload an image and remove its background instantly.")

upload_file = st.file_uploader("Choose an image",type=["png","jpg","jpeg"])


if upload_file is not None:
    input_image = Image.open(upload_file)
    st.subheader("Original Image")
    st.image(input_image)

    if st.button("Remove background"):
        output_image = remove(input_image)
        st.subheader("background Removed")
        st.image(output_image)
    
        buf = io.BytesIO()
        output_image.save(buf,format="PNG")
        byte_data = buf.getvalue()

        st.download_button(
            label="Download Image",
            data = byte_data,
            file_name="no_background.png",
            mime="image/png"
            )



