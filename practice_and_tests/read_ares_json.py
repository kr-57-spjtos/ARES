import pandas as pd
from glom import glom
from glom import assign
import os
from pathlib import Path
import numpy as np
#Get json

#def get_campaign_filepath(folder_path: str, campaign_name: str, date: str, time: str): ->

def get_experiment_json(filepath: str,  exp_count: int) -> pd.DataFrame:
    """
    Takes a listed campaign filepath and extracts the json from each experiment
    Args:
        filepath (str): filepath to the campaign file
        exp_count (int): number of experiments in the campaign

    Returns: dataframe of relevant data
    """
    df = pd.DataFrame()
    for exp in range(exp_count):
        for file in [f for f in os.listdir(f"{filepath}/Experiment_{exp}") if f.endswith(".json")]:
            df.concat(pd.read_json(f"{filepath}/Experiment_{exp}/{file}"))

    return df

print(len(get_experiment_json("~/Library/Application Support/ARESLauncher/Data/CampaignResults/Hello World__2026-05-10_13-16-32", 3)))
# Currently the directory is wrong, but the code exists. A start has been made. 