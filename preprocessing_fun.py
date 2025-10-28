import pandas as pd 
from sklearn.model_selection import train_test_split
import numpy as np 

class cleanest_df:
    def __init__(self,df,drop_column=None):
        self.drop_column=drop_column
        self.df=df

    def preprocessing(self):
            import pandas as pd 
            import numpy as np

             #display information about data
            d=self.df.duplicated().sum()
            n_null=self.df.isnull().sum()
            d_null=pd.DataFrame({'Null':n_null})
            print('*'*40)
            print(f'duplicated is : {d}')
            print('*'*40)
            print(f'information to data is {self.df.info()}')
            print('*'*40)
            print(f'the number of null is {d_null}')
            print('*'*40)

             #clear duplicated
            if d>0:
                self.df.drop_duplicates(inplace=True)
                print(f'duplicate after remove equal {d}')

            #remove null
            
            if n_null.sum()> 0:
                for col in self.df.columns:
                    if self.df[col].dtype=='object':
                            mode_value=self.df[col].mode()[0]
                            self.df[col].fillna(mode_value,inplace=True)
                    else:
                            mean_value=self.df[col].mean()      
                            self.df[col].fillna(mean_value,inplace=True)
                            
                n_null=self.df.isnull().sum()
                d_null=pd.DataFrame({'Null':n_null}) 
                print('*'*40)
                print(f'the number of null is {d_null}')
                print('*'*40)
                
            if self.drop_column:
                  self.df=self.df.drop(self.drop_column,axis=1)
                  print('Column has been removed ✅')
            else:
                 print('*'*40)
                 print("it's clear that all columns are important 🔧")
                 print('*'*40)
            
            #change datatype
            question1=input('do you went to change datatype(yes or no)').lower()
            if question1=='yes':
                for col in self.df.columns:
                    print('*'*40)
                    print(f'current column is : {col} and datatype is: {self.df[col].dtype}')
                    new_type=input(f'enter new data type for column {col}')
                    print('*'*40)
                    try:
                        self.df[col]=self.df[col].astype(new_type)
                        print(f' datatypr for column {col} has been changed to {new_type} ✅')
                    except Exception as e:
                        print(f'could not convert column {col} to {new_type}: error:{e}')
            else:
                print('######### (no problem) ############')
                
            #check outliers 
            question2=input('do you have check outliers(yes or no)').lower()
            if question2=='yes':
                num_col=[]
                for col in self.df.columns:
                        if self.df[col].dtype not in ['object','category']:
                              num_col.append(col)
                
                if num_col:
                  print('--------->',num_col)
                  import matplotlib.pyplot as plt 
                  import seaborn as sns 
                  import math
                  colss=len(num_col)
                  rows=math.ceil(len(num_col) /colss)
                  plt.figure(figsize=(colss *2 , rows*2))
                  for i , cll in enumerate(num_col,1):
                      plt.subplot(rows,colss,i)
                      sns.boxplot(x=self.df[cll])
                      plt.title(cll,fontsize=12)
                  plt.tight_layout()
                  plt.show()
                else:
                    print('No numerical columns to check for outliers.')
                    
            else:
                  print('######### (no problem) ############')
            
            return self.df
data=pd.read_csv('dirty_cafe_sales.csv')     
drop_cls=['Payment Method']   
o1=cleanest_df(data,drop_cls)
da=o1.preprocessing()  
print(da.head())             