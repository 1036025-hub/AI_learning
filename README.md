CIFAR-10 Image Classification with CNNs

A Convolutional Neural Network (CNN) built with TensorFlow/Keras to classify images from the CIFAR-10 dataset into 10 categories.

Overview

This project trains a CNN from scratch to classify 32x32 colour images across 10 classes, then evaluates it with accuracy, a classification report, and a confusion matrix.

Classes: Airplane, Automobile, Bird, Cat, Deer, Dog, Frog, Horse, Ship, Truck

Dataset

CIFAR-10 — 60,000 32x32 RGB images (50,000 train / 10,000 test), loaded directly via tensorflow.keras.datasets.cifar10.

Requirements

tensorflow
scikit-learn
numpy
matplotlib
seaborn

Install with:

bashpip install tensorflow scikit-learn numpy matplotlib seaborn

Project Workflow


Import libraries
Load the CIFAR-10 dataset
Explore the dataset (shapes, sample images, class balance)
Preprocess: normalize pixel values (0-1), split off a 20% validation set
Build the CNN architecture
Compile and train the model
Evaluate on the test set
Visualize sample predictions
Save the trained model


Model Architecture

Layer (type)Output ShapeParam #Conv2D(30, 30, 32)896MaxPooling2D(15, 15, 32)0Conv2D(13, 13, 64)18,496MaxPooling2D(6, 6, 64)0Conv2D(4, 4, 64)36,928Flatten(1024,)0Dense(64,)65,600Dense (softmax)(10,)650

Total params: 122,570


Optimizer: Adam
Loss: Sparse Categorical Crossentropy
Epochs: 20
Batch size: 64


Results

MetricValueTest Accuracy70.94%Test Loss1.047

The model performs strongly on Automobile, Frog, and Truck, and weakest on Cat (F1 0.45), which is most often confused with Dog. Full per-class precision/recall/F1 and the confusion matrix are in the notebook.

Usage

bashjupyter notebook Assignment_2_Project_1.ipynb

Run all cells top to bottom. The trained model is saved as cnn_cifar10_model.keras.

To reload it later:

pythonfrom tensorflow.keras.models import load_model
model = load_model("cnn_cifar10_model.keras")

Future Improvements


Add Batch Normalization and Dropout layers
Apply data augmentation
Try transfer learning (ResNet, VGG16, MobileNet)
Train longer with early stopping
Hyperparameter tuning


License

For educational use as part of SAE Institute Australia coursework.
