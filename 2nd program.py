# -*- coding: utf-8 -*-
"""
Created on Wed Dec 17 15:42:07 2025

@author: savin
"""
"""
Pseudo code
--start base code
1) filter for customer1 data
2) filter for customer1 and month 1 data
3) filter for customer1 and month 3 data
4) fetch 'data used (mb)' for month 1
5) fetch 'data used (mb)' for month 3
6) fetch 'revenue' for month 1
7) fetch 'revenue' for month 3
8) calculate the change in data used (delta_data_used)
9) calculate the change in revenue (delta_revenue)
-- end base code
10) convert the customer_id column values into list (customer_id_list)
11) create empty lists for delta_data_used and delta_revenue
12) iterate through each customer_id 
13) append values of delta_data_used and delta_revenue into the empty lists
14) create a data frame by zipping customer_id_list with delta value lists and give column names    

"""



import pandas as pd

data = pd.read_excel("C:/Users/savin/OneDrive/Desktop/spreadsheets for spyder/Vodafone_FactUsage_Dummy_Data.xlsx")



#converting the customer_id column values into list
customer_id_list = data["customer_id"].unique().tolist()

#creating empty lists
delta_data_used_l = []
delta_revenue_l = []


def delta_data_used_and_revenue(cust_id):
    
    #start of base code
    
    #filtering for customer1 data
    data_C1 = data[data["customer_id"]==cust_id]


    #filtering for customer1 and month 1 data
    data_C1_m1 = data_C1[data_C1["month"]==1]

    #filtering for customer1 and month 3 data
    data_C1_m3 = data_C1[data_C1["month"]==3]


    #fetching 'data used (mb)' for month 1
    data_used_m1 = data_C1_m1["data_used (mb)"].min()

    #fetching 'data used (mb)' for month 3
    data_used_m3 = data_C1_m3["data_used (mb)"].min()

    #fetching 'revenue' for month 1
    revenue_m1 = data_C1_m1["revenue"].min()

    #fetching 'revenue' for month 3
    revenue_m3 = data_C1_m3["revenue"].min()

    #calculating the change in data used
    delta_data_used = (data_used_m3 - data_used_m1)/data_used_m1

    #calculating the change in revenue
    delta_revenue = (revenue_m3 - revenue_m1)/revenue_m1
    
    return delta_data_used, delta_revenue

    # end of base code

#iterating through each customer_id
for i in customer_id_list:
    
    delta_data_used,delta_revenue = delta_data_used_and_revenue(i)
    
    #printing the change in data used and revenue
    print(f"delta data used is: {delta_data_used}")
    print(f"delta revenue is: {delta_revenue}")

    #appending delta values into the empty list that was created
    delta_data_used_l.append(delta_data_used)
    delta_revenue_l.append(delta_revenue)

#creating a data frame by zipping customer_id_list with delta value lists and giving column names    
output = pd.DataFrame(list(zip(customer_id_list,delta_data_used_l,delta_revenue_l)),columns=["customer_id","delta_data_used","delta_revenue"])





    

    
