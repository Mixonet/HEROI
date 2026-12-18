import pandas as pd
import pytest

def test_grades_average():
  
    df = pd.read_csv('grades.csv', skipinitialspace=True)
    
   
    df.columns = df.columns.str.replace('"', '').str.strip()
    

    cols = ['Test1', 'Test2', 'Test3', 'Test4']
    
    
    for col in cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    
    calculated = df[cols].mean(axis=1)
    
  
    for i in range(len(df)):
       
        assert calculated[i] >= 0, f"Ошибка в строке {i}: отрицательное среднее!"

if __name__ == "__main__":
    pytest.main(['-v', 'test_grades.py'])