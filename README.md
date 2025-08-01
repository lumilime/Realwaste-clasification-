# ML Web Application

This project is a web application built using Flask that utilizes a pre-trained ResNet50 model for image classification. The application allows users to upload images and receive predictions based on the trained model.

## Project Structure

```
ml-web-app
├── app
│   ├── __init__.py          # Initializes the Flask application
│   ├── main.py              # Entry point of the application
│   ├── routes.py            # Defines the routes for the web application
│   ├── static               # Contains static files (CSS, JS, images)
│   └── templates            # Contains HTML templates for rendering web pages
├── models
│   └── transfer_resnet50_model.h5  # Saved model file for predictions
├── requirements.txt         # Lists the dependencies required for the project
├── README.md                # Documentation for the project
└── test.ipynb              # Jupyter Notebook for training and evaluating the model
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd ml-web-app
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```
   python app/main.py
   ```

5. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:5000`.

## Usage

- Upload an image through the web interface.
- The application will process the image and return the predicted class based on the trained model.

## Notes

- Ensure that the model file `transfer_resnet50_model.h5` is present in the `models` directory.
- The application is designed for image classification tasks and can be modified to suit different datasets or models.

## Acknowledgments

This project utilizes the ResNet50 architecture for transfer learning, leveraging the power of deep learning for image classification tasks.