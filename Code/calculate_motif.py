
import pandas as pd
import numpy as np


def calculate_motif_prob(input_df):

    """
    Given a DataFrame with a 'Motif' column and a sequential structure, 
    returns a motif transition matrix counting transitions between motifs.

    Assumes that the DataFrame is ordered, and transitions are row-wise.
    Skips rows where 'End' == 'Yes'.

    """
    #Pull out the unique motifs 
    unique_motifs = input_df["Motif"].unique()

    # Empty matrix
    matrix_data = np.zeros((len(unique_motifs ), len(unique_motifs))) 

    # Create DataFrame with row and column names because we can index
    # this easier
    motif_df= pd.DataFrame(matrix_data, index=unique_motifs, columns=unique_motifs)  

    #Go row by row to figure out the transition from the current motif to the
    #next motif
    for m in range(len(input_df)-1):

        if (input_df.loc[m, "End"] == "Yes"):
            continue 
    
        current_motif = input_df.loc[m, "Motif"]
        next_motif = input_df.loc[m+1, "Motif"]
   
        #Add increment if there is a transition
        motif_df.loc[current_motif,next_motif] += 1

    total_number_motifs = motif_df.sum()

    adjusted_motif_df = motif_df.div(total_number_motifs, axis = 1).fillna(0)

    return(adjusted_motif_df)


