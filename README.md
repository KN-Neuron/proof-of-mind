# Proof of Mind

## Requirements
[![Python](https://img.shields.io/badge/Python-3.8-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/module-name.html)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-blue.svg?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Flask-Login](https://img.shields.io/badge/Flask_Login-0.6.3-blue.svg?style=for-the-badge&logo=flask&logoColor=white)](https://flask-login.readthedocs.io/en/latest/)
[![Flask-SQLAlchemy](https://img.shields.io/badge/Flask_SQLAlchemy-3.1.1-blue.svg?style=for-the-badge&logo=flask&logoColor=white)](https://flask-sqlalchemy.palletsprojects.com/)
[![Pandas](https://img.shields.io/badge/Pandas-2.0.0-blue.svg?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Requests](https://img.shields.io/badge/Requests-2.31.0-blue.svg?style=for-the-badge&logo=requests&logoColor=white)](https://docs.python-requests.org/en/latest/)

[![PyTorch](https://img.shields.io/badge/PyTorch-v1.9.0-blue.svg)](https://pytorch.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-0.24.2-green.svg)](https://scikit-learn.org/stable/)
[![MATLAB](https://img.shields.io/badge/MATLAB-R2022a-orange.svg)](https://www.mathworks.com/products/matlab.html)


Welcome to the Proof of Mind project! This project aims to implement machine learning algorithms for fNIRS and EEG authorization, enabling secure access control based on brain activity.

## Overview

Proof of Mind leverages advanced signal processing techniques and machine learning algorithms to authenticate users based on their fNIRS and EEG patterns while recalling a specific memory captured through Nautilus device . By analyzing unique neurological responses, the system verifies user identities with a high level of accuracy, offering a novel approach to authentication and access control.

## Features

- **fNIRS and EEG Authentication**: Utilizes both fNIRS and EEG data for authentication, allowing for usage.
- **Machine Learning Algorithms**: Implements state-of-the-art machine learning algorithms to recognize patterns in fNIRS and EEG data and authenticate users.
- **Secure Access Control**: Provides a secure method of access control based on real-time neurological responses, offering a robust authentication mechanism.
- **User-Friendly Interface**: Offers a user-friendly interface for easy interaction with the system, making it accessible to a wide range of users.

## Usage

To use the Proof of Mind system, follow these steps:

1. **Setup**: Connect your fNIRS and/or EEG device to the system and ensure proper calibration.
2. **Authentication**: Start the authentication process by providing the required input (e.g., user identification).
3. **Data Capture**: Capture fNIRS and/or EEG data from the user during the authentication process.
4. **Analysis**: Analyze the collected data using the implemented machine learning algorithms to authenticate the user.
5. **Access Granted**: Upon successful authentication, grant access to the user based on the system's decision.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/proof-of-mind.git
   ```

2. start frontend with docker:
    ```bash
    cd website
    docker build -t myflaskapp .
    docker run -p <YOUR_PORT>:5000 myflaskapp
    ```

## Authors
- Paweł Dzikiewicz
- Izabela Paniczek
- Dominika Serafin
- Grzegorz Szczepanek
- Tomasz Koralewski
- Adam Pawłowski
