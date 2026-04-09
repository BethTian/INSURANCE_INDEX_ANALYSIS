import pandas as pd
COUNTY_PATH= "/Users/bethtian/vscode_projects/Insurance_index_analysis/Data/raw_data/FIPS_county_code_name/State,_County_and_City_FIPS_Reference_Table_20260123.csv"
def NameComparison(input_path, sheet_name= None):
    df_county_lst = pd.read_csv(COUNTY_PATH)
    df_nc_county_name_standard = df_county_lst[df_county_lst['State Name']== "NORTH CAROLINA"]["County Name"].drop_duplicates()
    if sheet_name:
        df = pd.read_csv(input_path, sheet_name=sheet_name)
    else:
        df = pd.read_csv(input_path)
    
    print(len(df_nc_county_name_standard))
    df_data_county_name = df["COUNTY"].drop_duplicates()
    print(len(df_data_county_name))
    diff_lst = set(df_data_county_name) - set(df_nc_county_name_standard)

    print(diff_lst)
    return None
