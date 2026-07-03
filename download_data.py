import urllib.request
import os

def download_dataset():
    url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
    filename = "Telco-Customer-Churn.csv"
    
    print(f"Downloading dataset from {url}...")
    try:
        urllib.request.urlretrieve(url, filename)
        print(f"Dataset downloaded successfully to {os.path.abspath(filename)}")
    except Exception as e:
        print(f"Failed to download dataset: {e}")

if __name__ == "__main__":
    download_dataset()
