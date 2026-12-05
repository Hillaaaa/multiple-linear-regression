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

def fill_veneer(df, type_fill):
    """
    Fill blank veneer fields so MasVnrType and MasVnrArea agree.

    Rules:
        - Type and area both blank: type becomes "None" and area becomes 0.
        - Type blank but area above 0: type becomes type_fill.

    Houses with a blank type and an area of 0 are not touched, so run
    fill_absent on MasVnrType (with only_if_zero="MasVnrArea") first.

    Compute type_fill from the training set only, and pass the same value
    for every set so nothing leaks in from the test set.

    Args:
        df (pandas.DataFrame): Data with MasVnrType and MasVnrArea columns.
        type_fill (str): Veneer type to use where an area exists but the
            type is blank.

    Returns:
        pandas.DataFrame: A copy of df with those blanks filled.
    
        """
    df= df.copy()

    type_blank = df["MasVnrType"].isnull()
    both_blank = type_blank & df["MasVnrArea"].isnull()
    has_area = type_blank & (df["MasVnrArea"]>0)

    df.loc[has_area, "MasVnrType"] = type_fill
    df.loc[both_blank,["MasVnrType", "MasVnrArea"]] = ["None", 0]

    return df