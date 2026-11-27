import numpy as np

from pathlib import Path
from scipy.spatial.transform import Rotation


class SensorData:


    def __init__(self,
                 path : str | Path):

        self.path = Path(path)

        with self.path.open("r", encoding = "utf-8") as file:
            self.columns = tuple(file.readline().strip().split(","))

        self.data = np.loadtxt(self.path,
                               delimiter = ",",
                               skiprows  = 1,
                               ndmin     = 2)

        self._index = {name: index for index, name in enumerate(self.columns)}


    def __len__(self) -> int:
        return len(self.data)


    def column(self, name : str) -> np.ndarray:
        return self.data[:, self._index[name]]


    def columns_of(self, *names : str) -> np.ndarray:
        return self.data[:, [self._index[name] for name in names]]


    def vector(self, prefix : str) -> np.ndarray:
        return self.columns_of(f"{prefix}.x",
                               f"{prefix}.y",
                               f"{prefix}.z")


    def quaternion(self, prefix : str) -> Rotation:
        quaternion = self.columns_of(f"{prefix}.x",
                                     f"{prefix}.y",
                                     f"{prefix}.z",
                                     f"{prefix}.w")

        return Rotation.from_quat(quaternion)


    def indexed(self, prefix : str) -> np.ndarray:

        columns = []

        for name, index in self._index.items():

            if not name.startswith(prefix):
                continue

            suffix = name[len(prefix):]

            if suffix.isdigit():
                columns.append((int(suffix), index))

        columns.sort()

        if not columns:
            raise KeyError(prefix)

        return self.data[:, [index for _, index in columns]]


    @property
    def time(self) -> np.ndarray:
        time = self.column("%time")
        return (time - time[0])*1e-9