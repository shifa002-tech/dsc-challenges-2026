"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FE25BCS399"  # e.g., "01FE25BCS122"



def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:

    # Calculate initial memory usage in bytes
    initial_memory = df.memory_usage(deep=True).sum()

    # Create a copy to avoid modifying the original DataFrame
    df = df.copy()

    # Convert float64 to float32
    df['temperature'] = df['temperature'].astype('float32')
    df['voltage'] = df['voltage'].astype('float32')

    # Convert int64 to int16
    df['error_code'] = df['error_code'].astype('int16')

    # Convert object columns to category
    df['status'] = df['status'].astype('category')
    df['operating_mode'] = df['operating_mode'].astype('category')

    # Calculate optimized memory usage
    optimized_memory = df.memory_usage(deep=True).sum()

    # Calculate percentage memory reduction
    percentage_reduction = (
        (initial_memory - optimized_memory) / initial_memory
    ) * 100

    return df, percentage_reduction


def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:

    
    df = df.copy()

    # 1. Parse timestamp into datetime
    df['timestamp'] = pd.to_datetime(
        df['timestamp'],
        format='mixed'
    )

    
    df['status'] = df['status'].astype('string').str.upper()

    
    df = df.drop_duplicates().copy()

    
    overall_temperature_median = df['temperature'].median()

    df['temperature'] = (
        df.groupby('device_id')['temperature']
        .transform(
            lambda group: group.ffill().fillna(
                overall_temperature_median
            )
        )
    )


    device_voltage_median = (
        df.groupby('device_id')['voltage']
        .transform('median')
    )

    df['voltage'] = df['voltage'].fillna(device_voltage_median)

    # Fallback if an entire device has missing voltage
    overall_voltage_median = df['voltage'].median()
    df['voltage'] = df['voltage'].fillna(overall_voltage_median)

    return df

def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:

    pivot = pd.pivot_table(
        df,
        index='operating_mode',
        columns='status',
        values='temperature',
        aggfunc='mean',
        fill_value=0.0
    )
    pivot = pivot.round(2)
    return pivot
