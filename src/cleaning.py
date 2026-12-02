def fill_absent(df, columns, label="None", only_if_zero=None):
    """
    Returns a new dataFrame with missing blank values in given columns filled
    
    Args:
        df(pandas.DataFrame): dataFrame with our entire data
        columns(list[str]): a list with the  column name with the blank values
        label(str, default value is None): the string used to fill the blank values
        only_if_zero: an optional column used as an anchor to fill blank spaces only when the corresponding value in it is zero

    Returns:
         a dataFrame with our blank values filled with the label           
        
    """
    clean_df = df.copy()
    if only_if_zero is None:
        clean_df[columns]= clean_df[columns].fillna(label)
    else:
        for col in columns:
            mask = (df[col].isnull()) & (df[only_if_zero]==0)
            clean_df.loc[mask, col] = label

    return clean_df

def compute_fill_values(train_df, median_cols, mode_cols):
    """
    Returns a dictionary with the fill values for selected columns with blanks
    
    Args:
        train_df(pandas.DataFrame): the data used to calculate or get our fill values
        median_cols(list[str]): columns  whose blanks are to be filled with the median of the column
        mode_cols(list[str]): columns whose blanks are to be filled with the mode of the columns
        
    Returns:
        fill_values(Dictionary): a dictionary of the column name as key as its fill value as the value
        
        """
    fill_values ={col: float(train_df[col].median()) for col in median_cols}

    for col in mode_cols:
        modes = train_df[col].mode()
        if modes.empty:
            raise ValueError(f"No values to take a mode in column :{col}")
        fill_values[col] = modes.iloc[0]

    return fill_values