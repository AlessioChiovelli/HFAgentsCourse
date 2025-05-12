from datasets import load_dataset
from datasets.dataset_dict import DatasetDict
from typing import Literal
import pandas as pd

AVAILABLE_SETS = ['2023_all', '2023_level1', '2023_level2', '2023_level3']
SPLITS = ["test", "validation"]

class GAIA:
    def __init__(self, dset_string, split):
        self._dset_string = dset_string
        self._split = split
        self._dataset : pd.DataFrame = self.get_loader(self._dset_string, self._split).to_pandas()

    @property
    def dataset(self):
        return self._dataset

    @property
    def dset_string(self):
        return self._dset_string

    @dset_string.setter
    def dset_string(self, value: str):
        self._dset_string = value
        self._dataset = self.get_loader(self._dset_string, self._split).to_pandas()

    @property
    def split(self):
        return self._split

    @split.setter
    def split(self, value: str):
        self._split = value
        self._dataset = self.get_loader(self._dset_string, self._split).to_pandas()
    
    def __iter__(self) -> tuple[int, pd.Series]:
        for row_idx, row in self._dataset.iterrows():
            yield (row_idx, row)
    
    def num_rows(self) -> int:
        return self._dataset.shape[0]
    
    def num_cols(self) -> int:
        return self._dataset.shape[-1]
    
    def cols(self) -> list[str]:
        return self._dataset.columns.tolist()

    def get_loader(
            self, 
            dset : Literal['2023_all', '2023_level1', '2023_level2', '2023_level3'] = '2023_level1',
            split : Literal['test', 'validation'] = 'test'
        ):
        if dset not in AVAILABLE_SETS:
            raise ValueError(f"Dataset {dset} not available. Available datasets are: {AVAILABLE_SETS}")
        if split not in SPLITS:
            raise ValueError(f"Split {split} not available. Available splits are: {SPLITS}")
        dataset : DatasetDict = load_dataset("gaia-benchmark/GAIA", dset)
        return dataset[split]

def visualize_with_streamlit():
    import streamlit as st
    st.title("GAIA Dataset Viewer")
    st.write("This is a simple Streamlit app to visualize the GAIA dataset.")
    
    dset_string = st.selectbox("Select the dataset string", AVAILABLE_SETS)
    split       = st.selectbox("Select the dataset split", SPLITS)
    # Load the dataset
    gaia = GAIA(dset_string, split)
    
    # Select the columns to display
    columns = st.multiselect("Select the columns to display", gaia_columns := gaia.cols(), default = gaia_columns)
    
    # Display the dataset
    st.dataframe(gaia.dataset[columns])
    st.write(f"Number of rows: {gaia.num_rows()}")
    st.write(f"Number of columns: {gaia.num_cols()}")

    def get_random_row(columns : list[str]):
        row_idx = st.number_input("Select the row index", min_value=0, max_value=gaia.num_rows()-1, value=0)
        row = gaia.dataset.iloc[row_idx][columns]
        st.write(f"Row {row_idx}:")
        st.write(row)
    
    def row_iterator_trial(columns : list[str], limit = -1):
        for row_idx, row in gaia:
            if row_idx >= limit and limit > 0:
                break
            st.write(f"Row {row_idx}:")
            st.write(row[columns])
    
    if st.toggle('Try random row getter'):
        get_random_row(columns)
    

    show_iterator = st.toggle('Try row iterator')

    if show_iterator:
        limit_rows_for_iterator = st.number_input("Select the limit for the iterator", min_value=-1, max_value=gaia.num_rows(), value=10)
    if show_iterator:row_iterator_trial(columns, limit_rows_for_iterator)

if __name__ == "__main__":
    
    visualize_with_streamlit()    
