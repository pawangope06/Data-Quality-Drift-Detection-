import pandas as pd

def load_data(train_path=r"C:\Users\ABC\Desktop\MLTasks\Task4\Dataset\train.csv", test_path=r"C:\Users\ABC\Desktop\MLTasks\Task4\Dataset\test.csv"):
    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)
    return train_df, test_df
print("Data loaded successfully.")