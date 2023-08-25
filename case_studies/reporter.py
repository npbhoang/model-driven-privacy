from datetime import datetime
import os.path, os

import pandas as pd
from pandas.api.types import is_numeric_dtype
import matplotlib.pyplot as plt
from tqdm import tqdm

plt.rcParams.update({'text.usetex': True,
                     'font.family': 'serif',
                     'font.serif': 'Times',
                     'font.size': 15,
                     'savefig.dpi': 300})

class Reporter:

    def __init__(self, title, data, dep_vars=None, indep_vars=None):
        self.title = title
        if type(data) is str:
            self.folder = data
            self.data = pd.read_csv(os.path.join(self.folder, "report.csv"), header=0)
            vars_ = list(self.data.columns)
            if type(dep_vars) is int:
                self.dep_vars = vars_[-dep_vars:]
                self.indep_vars = vars_[:-dep_vars]
            else:
                self.dep_vars = [v for v in vars_ if v[0] == "t"]
                self.indep_vars = [v for v in vars_ if v[0] != "t"]
        else:
            self.data = pd.DataFrame(data)
            self.dep_vars = dep_vars
            self.indep_vars = indep_vars
            self.folder = None

    def dep_var_name(self, v):
        if v == "t":
            return "Latency"

    def _folder(self, root_folder):
        if self.folder is None:
            folder = os.path.join(root_folder, self.title)
            if not os.path.exists(folder):
                os.mkdir(folder)
            self.folder = folder
            return folder
        else:
            return self.folder

    def save(self, root_folder):
        self.data.to_csv(os.path.join(self._folder(root_folder), "report.csv"), index=False)

    def build_graph(self, title, xlabel, ylabels, x, y, baseline_y):
        fig, ax = plt.subplots(figsize=(10,3))
        fig.suptitle(title)
        ax.set_xlabel(xlabel)
        ax.set_xscale('log')
        ax.set_ylabel('Time (s)')
        ax.stackplot(x, [y[col] for col in y.columns[::-1]], labels=map(self.dep_var_name, ylabels[::-1]))
        tot = None
        for col in y.columns[::-1]:
            if tot is None:
                tot = y[col]
            else:
                tot += y[col]
            ax.plot(x, tot, color='black', marker='o')
        if baseline_y is not None:
            ax.plot(x, baseline_y, color='black', linestyle='dashed',
                    marker='s', label='Latency (baseline)')
        return fig
    
    def generate(self, root_folder, create_folder=True, baseline_folder=None, **kwargs):
        self.folder = self._folder(root_folder)
        if baseline_folder:
            baseline_data = pd.read_csv(os.path.join(baseline_folder, "report.csv"), header=0)
        for indep_var in tqdm(self.indep_vars):
            other_indep_vars = [v for v in self.indep_vars if v != indep_var]
            for vals, gdf in self.data.groupby(other_indep_vars):
                vals_str = ", ".join([f"{a} = {b}" for (a, b) in list(zip(other_indep_vars, vals)) + list(kwargs.items())])
                gdf2 = gdf.groupby(indep_var)[self.dep_vars].mean().reset_index()
                if baseline_folder:
                    bs = baseline_data[(baseline_data[other_indep_vars] == vals).all(axis=1)]
                    bs = bs.groupby(indep_var)['t'].mean().reset_index()
                    bs = bs['t'].loc[gdf2.index]
                else:
                    bs = None
                if gdf2.shape[0] > 1 and is_numeric_dtype(gdf2[indep_var]):
                    fig = self.build_graph(vals_str, indep_var, self.dep_vars,
                                           list(gdf2[indep_var]), gdf2[self.dep_vars], bs)
                    plt.legend(loc='upper left')
                    fig.savefig(os.path.join(self.folder, vals_str + ".png"))
                    plt.close()

                    
            
                
