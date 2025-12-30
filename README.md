# **Code-Craft: Automatic HTML Code Generation from Images ✅**

**Code-Craft** uses **TensorFlow Object Detection** to detect UI elements (labels, textboxes, buttons, checkboxes, radio buttons, images, etc.) in a screenshot or image and automatically generate HTML code reproducing the detected UI layout.

---

## 🔍 Features

- Detects UI elements in images using a **TensorFlow object detection model**
- Generates a **simple HTML file** from detected elements
- Preprocesses images (resize, edge detection) for better detection accuracy
- Designed for **both developers and beginners** to generate HTML from screenshots

---

## ⚙️ Prerequisites

- **Python 3.6–3.8** (recommended for TensorFlow 1.x compatibility)
- **TensorFlow 1.x** (e.g., `tensorflow==1.15`) – uses `tf.GraphDef`, `tf.Session`, `tf.gfile`
- TensorFlow Models repository (for object_detection API)
- Packages listed in `requirements.txt` (`pip install -r requirements.txt`)
- Windows environment recommended (current scripts use Windows paths by default)

> **Note:** If using Linux/Mac, update absolute paths in scripts to relative paths.

---

## 🔧 Setup Instructions

1. **Clone the repository**:

```bash
git clone <repo-url>
cd Code-Craft
````

2. **Install Python dependencies**:

```bash
pip install -r requirements.txt
pip install tensorflow==1.15
```

3. **Setup TensorFlow Object Detection API**:

* Clone the TensorFlow models repo: `git clone https://github.com/tensorflow/models.git`
* Compile protobuf files and add the `object_detection` package to `PYTHONPATH`
* Ensure `object_detection` can be imported in Python

4. **Replace `visualization_utils.py`**:

* Copy the modified `visualization_utils.py` from `downloads/` into `models/research/object_detection/utils/`
* This includes the `return_coordinates()` function required by this project

5. **Provide model files**:

* Add your own model files to `model_files/`:

  * `frozen_inference_graph_816.pb`
  * `labels.pbtxt`
* **Do not commit large model files directly**. Git LFS will handle large files if added.

6. **Prepare input images**:

* Place screenshots in `input_images/`
* Ensure `temporary/` directory exists (for temp files)

7. **Update paths if needed**:

* `PATH_TO_FROZEN_GRAPH`
* `PATH_TO_LABELS`
* Temporary / generated file paths in `main.py`

---

## ▶️ Running the Demo

```bash
python main.py
```

The program will:

1. Preprocess the input image (`preprocess.py`)
2. Run the object detection model to identify UI elements
3. Generate a temporary descriptor file (`temp.txt`)
4. Call `script_gen.generate_html()` to create an HTML file
5. Output the generated HTML file and open it in the browser

> **Note:** `script_gen.generate_html()` defaults to writing `generated2.html`, while `main.py` opens `generated_code.html`. Update either to match filenames.

---

## ⚠️ Important Notes

* **TensorFlow version**: Code uses TF1.x APIs. For TF2, use compatibility mode or install TF1.
* **File paths**: Scripts use Windows absolute paths; adjust for your OS or use relative paths.
* **Ignored files**: `.gitignore` ensures temporary files, datasets, input images, and generated HTML are not pushed.
* **Model files**: Must be provided by the user. Git LFS handles large files via `.gitattributes`.

---

## 📦 Git LFS Configuration

The following file types and directories are configured to use Git LFS:

```
*.pb
*.pbtxt
*.tfrecord
*.record
*.ckpt
*.h5
model_files/**
record_files/**
preprocessed_dataset/**
image_dataset/**
```

> Keeps the repository lightweight while allowing large model/dataset files.

---
